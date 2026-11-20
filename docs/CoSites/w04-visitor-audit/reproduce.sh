#!/usr/bin/env bash
# Reproduce W04-J8 visitor audit. Needs: git, python3 + playwright, Chrome at /usr/bin/google-chrome, npm.
# Extracts each pinned commit into ./sites/<site> (untrusted data; served on 127.0.0.1 only; external requests blocked).
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d); cd "$W"
for r in CoCivium InSeed CoPolitic-site; do git clone -q "https://github.com/CoCivium/$r.git" "$r"; done
python3 -I - "$HERE/targets.json" <<'PY'
import json,subprocess,sys,os
for t in json.load(open(sys.argv[1])):
    repo=t["repo"].split("/")[1]; dst=os.path.join("sites",t["site"]); os.makedirs(dst,exist_ok=True)
    subprocess.run(f"git -C {repo} fetch -q origin {t['commit']} || true; git -C {repo} archive {t['commit']} | tar -x -C {dst}",shell=True,check=True)
PY
cp "$HERE/targets.json" . && npm i -s axe-core@4.14.1 >/dev/null
echo "axe sha256 (expect 29348999450cdf28...):"; sha256sum node_modules/axe-core/axe.min.js
python3 -I "$HERE/visitor_audit.py" targets.json node_modules/axe-core/axe.min.js out
mkdir -p sites/negctl && cp "$HERE/negative_control/index.html" sites/negctl/ && echo '[{"site":"negctl","repo":"local","commit":"n/a","root":"sites/negctl","pages":["index.html"]}]' > neg.json
python3 -I "$HERE/visitor_audit.py" neg.json node_modules/axe-core/axe.min.js negout   # must print visitor_ready_gate FAIL
echo "workdir: $W"
