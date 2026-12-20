#!/usr/bin/env bash
# EXP-004 BASELINE: naive "check the links" pass. Extracts markdown links ](...) from repo .md files and curls them.
cd "$(dirname "$0")/../snapshot"
echo "Baseline run: $(date '+%F %T %Z')"
grep -rnoE '\]\([^)]+\)' --include='*.md' . | sed -E 's/^\.\///' | while IFS= read -r line; do
  src="${line%%:*}"; rest="${line#*:}"; ln="${rest%%:*}"; tgt="${rest#*:}"; tgt="${tgt#](}"; tgt="${tgt%)}"
  if [[ "$tgt" == http* ]]; then
    code=$(curl -s -o /dev/null -L -m 20 -w '%{http_code}' "$tgt")
    echo "URL   $src:$ln $tgt -> $code"
  else
    dir=$(dirname "$src"); p="$dir/$tgt"
    if [ -e "$p" ]; then echo "REL   $src:$ln $tgt -> exists"; else echo "REL   $src:$ln $tgt -> MISSING"; fi
  fi
done
