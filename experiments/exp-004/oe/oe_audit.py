#!/usr/bin/env python3
"""EXP-004 OE audit: links, pinned commits/SHAs/hashes, cross-references and version statements.
Usage: python3 oe_audit.py <snapshot_dir> <git_repo_dir>
Reads frozen snapshot (repo @835b2f0 + live website files). Network: GET requests only."""
import os, re, sys, json, hashlib, subprocess, urllib.request, urllib.error, concurrent.futures as cf

SNAP, REPO = sys.argv[1], sys.argv[2]
UA = "Mozilla/5.0 (X11; Linux x86_64) EXP-004-audit"
findings = []
def find(check, src, ref, problem, evidence):
    findings.append(dict(check=check, source=src, ref=ref, problem=problem, evidence=evidence))

def http(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        return e.code, url, b""
    except Exception as e:
        return "ERR:" + type(e).__name__, url, b""

def classify(code):
    if isinstance(code, int) and 200 <= code < 400: return "OK"
    if code in (404, 410): return "FAIL"
    return "INDETERMINATE"

def git(*a):
    return subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True).stdout.strip()
def git_bytes(*a):
    return subprocess.run(["git", "-C", REPO, *a], capture_output=True).stdout

SITE_FILES = ("agent.headers", "oe.headers", "oe.html", "app.js", "agent.txt")
repo_files = []
for root, dirs, files in os.walk(SNAP):
    for f in files:
        p = os.path.relpath(os.path.join(root, f), SNAP)
        if p in SITE_FILES: continue
        repo_files.append(p)
repo_files.sort()
def rd(p): return open(os.path.join(SNAP, p), encoding="utf-8", errors="replace").read()
texts = {p: rd(p) for p in repo_files}
texts["[site]/agent.txt"] = rd("agent.txt")
site_html = rd("oe.html"); site_js = rd("app.js")

URL_RE = re.compile(r"https?://[^\s)\]>\"'`\\\\]+")
def clean(u): return u.rstrip(".,;:")

urls = {}
for p, t in texts.items():
    for i, line in enumerate(t.splitlines(), 1):
        for u in URL_RE.findall(line):
            urls.setdefault(clean(u), []).append(f"{p}:{i}")
site_urls = {}
for i, line in enumerate(site_html.splitlines(), 1):
    if "<!--" in line: continue
    for m in re.findall(r'(?:href|src)="([^"]+)"', line):
        u = m if m.startswith("http") else "https://tokunboelegbe.com" + m
        site_urls.setdefault(u, []).append(f"[site]/oe.html:{i}")
for m in re.findall(r'href:"(/[^"]*)"', site_js):
    site_urls.setdefault("https://tokunboelegbe.com" + m, []).append("[site]/app.js")
for m in URL_RE.findall(site_js):
    u = clean(m)
    if "${" in u or "schema.org" in u or "w3.org" in u: continue
    if re.search(r"github\.com/tokunboelegbe|tokunboelegbe|twitter|x\.com|linkedin|instagram|facebook|medium|supabase|lovable", u):
        site_urls.setdefault(u, []).append("[site]/app.js")

allurls = dict(urls)
for u, s in site_urls.items(): allurls.setdefault(u, []).extend(s)
results = {}
with cf.ThreadPoolExecutor(8) as ex:
    futs = {u: ex.submit(http, u) for u in allurls}
    for u, f in futs.items(): results[u] = f.result()
print(f"== C1/C8 external + website links: {len(allurls)} unique URLs")
for u in sorted(allurls):
    code, final, body = results[u]
    st = classify(code)
    print(f"{st:13} {code} {u}  <- {', '.join(sorted(set(allurls[u])))}" + (f"  (final {final})" if final != u else ""))
    if st != "OK":
        chk = "C8" if all(s.startswith("[site]") for s in allurls[u]) else "C1"
        find(chk, ", ".join(sorted(set(allurls[u]))), u, f"link not OK ({st})", f"HTTP {code}")

print("== soft-404 / content check on 200 pages")
for u in sorted(allurls):
    code, final, body = results[u]
    if code == 200 and isinstance(body, bytes):
        t = body.decode("utf-8", "replace")
        title = re.search(r"<title[^>]*>(.*?)</title>", t, re.S)
        title = title.group(1).strip()[:90] if title else ""
        flag = ""
        if re.search(r"doesn.t exist|page not found|404", title, re.I):
            flag = "SUSPECT"
        if "twitter.com" in u or "x.com" in u:
            flag = (flag + " NEEDS-RENDER-CHECK").strip()
        if flag: print(f"{flag} {u} title={title!r}")

print("== C2 repo-relative markdown links")
n = 0
for p, t in texts.items():
    if p.startswith("[site]") or not p.endswith(".md"): continue
    for i, line in enumerate(t.splitlines(), 1):
        for tgt in re.findall(r"\]\(([^)\s]+)\)", line):
            if tgt.startswith("http") or tgt.startswith("#"): continue
            n += 1
            path = tgt.split("#")[0]
            full = os.path.normpath(os.path.join(os.path.dirname(p), path))
            ok = full in repo_files
            print(f"{'OK' if ok else 'FAIL'} {p}:{i} -> {tgt}")
            if not ok: find("C2", f"{p}:{i}", tgt, "relative link target missing", full)
print(f"relative links checked: {n}")

def slugs(t):
    out = set()
    for line in t.splitlines():
        m = re.match(r"^(#+)\s+(.*)", line)
        if m:
            s = m.group(2).strip().lower()
            s = re.sub(r"[^\w\- ]", "", s).replace(" ", "-")
            out.add(s)
    return out
print("== C3 anchors")
na = 0
for p, t in texts.items():
    if not p.endswith(".md"): continue
    for i, line in enumerate(t.splitlines(), 1):
        for tgt in re.findall(r"\]\(([^)\s]*#[^)\s]+)\)", line):
            if tgt.startswith("http"): continue
            na += 1
            path, frag = tgt.split("#", 1)
            tp = p if not path else os.path.normpath(os.path.join(os.path.dirname(p), path))
            ok = tp in texts and frag in slugs(texts[tp])
            print(f"{'OK' if ok else 'FAIL'} {p}:{i} -> {tgt}")
            if not ok: find("C3", f"{p}:{i}", tgt, "anchor missing", "")
print(f"anchors checked: {na}")

print("== C4 commit / object ids")
HEX = re.compile(r"\b[0-9a-f]{7,40}\b")
for p, t in texts.items():
    for i, line in enumerate(t.splitlines(), 1):
        ids = [h for h in HEX.findall(line) if re.search(r"[a-f]", h)]
        for h in ids:
            typ = git("cat-file", "-t", h)
            ctx = line.strip()[:170]
            if typ == "commit":
                ver = git("show", f"{h}:VERSION") or "(no VERSION file)"
                skill = git("show", f"{h}:skills/outcome-engineering/SKILL.md")
                m = re.search(r'version:\s*"([^"]+)"', skill)
                sv = m.group(1) if m else "?"
                print(f"COMMIT {p}:{i} {h} -> exists; VERSION={ver}; SKILL version={sv}; ctx: {ctx}")
                if len(ids) == 1:
                    labels = re.findall(r"v?0\.1\.\d+(?:-rc\.\d+)?", line)
                    for lab in labels:
                        if lab.lstrip("v") not in (sv, ver):
                            find("C4", f"{p}:{i}", h, f"label {lab} on line but commit has version {sv}/{ver}", ctx)
            elif typ == "blob":
                print(f"BLOB   {p}:{i} {h} -> exists (blob); ctx: {ctx}")
            elif typ:
                print(f"{typ.upper()} {p}:{i} {h}")
            elif len(h) == 64:
                print(f"SHA256 {p}:{i} {h} (checked in C7)")
            else:
                print(f"FAIL   {p}:{i} {h} -> not found in repo; ctx: {ctx}")
                find("C4", f"{p}:{i}", h, "object id not found in repository", ctx)

print("== C5 tags and releases")
print(git("ls-remote", "--tags", "origin"))
code, _, body = http("https://api.github.com/repos/tokunboelegbe/outcome-engineering/releases")
rels = json.loads(body) if code == 200 else []
for r in rels: print(f"RELEASE {r['tag_name']} prerelease={r['prerelease']} published={r['published_at']} {r['html_url']}")

print("== C6 pinned raw file URLs")
raw = []
for p, t in texts.items():
    for i, line in enumerate(t.splitlines(), 1):
        for sha, path in re.findall(r"https://raw\.githubusercontent\.com/tokunboelegbe/outcome-engineering/([0-9a-f]{40})/(\S+)", line):
            raw.append((p, i, sha, clean(path)))
consts = dict(re.findall(r'(\w+)="([0-9a-f]{40})"', site_js))
print("bundle 40-hex constants:", consts)
for L in re.findall(r'\[((?:\["[^"]+","[^"]+"\],?)+)\]', site_js):
    pairs = re.findall(r'\["([^"]+)","([^"]+)"\]', L)
    if pairs and all(re.search(r"\.(md|txt)$", b) for _, b in pairs):
        print(f"bundle file list: {[b for _, b in pairs]}")
        for _, b in pairs:
            for sha in sorted(set(consts.values())):
                raw.append(("[site]/app.js", 0, sha, b))
for p, i, sha, path in raw:
    url = f"https://raw.githubusercontent.com/tokunboelegbe/outcome-engineering/{sha}/{path}"
    code, _, body = http(url)
    exists_at = subprocess.run(["git", "-C", REPO, "cat-file", "-e", f"{sha}:{path}"], capture_output=True).returncode == 0
    blob = git_bytes("show", f"{sha}:{path}") if exists_at else None
    if p == "[site]/app.js" and not exists_at:
        print(f"n/a    bundle list {path} not present at {sha[:7]} (other revision's list)")
        continue
    same = body == blob
    st = "OK" if code == 200 and same else "FAIL"
    print(f"{st} {p}:{i} {sha[:7]}/{path} HTTP {code} bytes_match_git={same}")
    if st == "FAIL": find("C6", f"{p}:{i}", url, "pinned raw URL not 200 or bytes differ from git", f"HTTP {code} match={same}")

print("== C7 BODY.txt hash and normalization")
body_txt = git_bytes("show", "835b2f04cdd0a4938164e5d97757c89d4fe52439:skills/outcome-engineering/BODY.txt")
skill = git_bytes("show", "835b2f04cdd0a4938164e5d97757c89d4fe52439:skills/outcome-engineering/SKILL.md").decode()
norm = skill.replace("\r\n", "\n").replace("\r", "\n")
norm = re.sub(r"\A---\n.*?\n---\n", "", norm, flags=re.S)
norm = norm.strip("\n") + "\n"
h = hashlib.sha256(body_txt).hexdigest()
mc = re.search(r"BODY\.txt SHA-256:\s*([0-9a-f]{64})", texts["[site]/agent.txt"])
claimed = mc.group(1) if mc else None
print(f"sha256(BODY.txt)={h}\nclaimed on agent.txt={claimed}\nBODY.txt == normalized SKILL.md: {norm.encode() == body_txt}")
if claimed != h: find("C7", "[site]/agent.txt:45", claimed, "published BODY.txt SHA-256 mismatch", h)
if norm.encode() != body_txt: find("C7", "skills/outcome-engineering/BODY.txt", "", "BODY.txt differs from normalized SKILL.md", "")

print("== C9 prose file references (repo docs at 835b2f0)")
missing = 0
for p, t in texts.items():
    if p.startswith("[site]"): continue
    for i, line in enumerate(t.splitlines(), 1):
        for ref in re.findall(r"(?<![\w/.-])((?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+\.(?:md|txt|json))\b", line):
            if re.search(r"https?://\S*" + re.escape(ref), line): continue
            ok = ref in repo_files or any(os.path.basename(f) == ref for f in repo_files)
            if not ok:
                missing += 1
                print(f"FAIL {p}:{i} mentions {ref} (not in repo)")
                find("C9", f"{p}:{i}", ref, "referenced file not in repo", "")
print(f"prose references scanned; missing: {missing}")

print("== C10 version/status statements")
for p, t in texts.items():
    for i, line in enumerate(t.splitlines(), 1):
        if re.search(r"not a released version|not a tagged|proposal, not|internal testing|official release|release tag|tagged release", line, re.I):
            print(f"{p}:{i}: {line.strip()[:260]}")

print("\n== FINDINGS (raw, before second-method confirmation)")
for f in findings: print(json.dumps(f))
print(f"total raw findings: {len(findings)}")
