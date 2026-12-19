#!/bin/bash
# FCBase122 dev test (Tenets 54, 60, 65): DEV WORKER ONLY. Never touches prod.
# 1) freeze  2) deploy current engine (without the change) to dev -> baseline battery
# 3) deploy the change to dev -> candidate battery  4) gate + per-athlete before/after
set -e
trap 'git checkout -q worker.js 2>/dev/null' EXIT
cd "$(dirname "$0")"
BR=engine/shooting-v1
git fetch -q origin && git checkout -q $BR && git pull -q --ff-only origin $BR
mkdir -p freezes && tar -czf freezes/FCBase122_pre_$(date +%Y%m%d_%H%M).tar.gz worker.js wrangler.toml && echo "freeze ok"
DEV=https://fieldcheck-proxy-dev.sridhar-nallani.workers.dev
export FC_ROSTER=roster_shooting.json FC_PARALLEL=3
cp worker.js /tmp/worker.FCBase122.js
git show HEAD~1:worker.js > worker.js                       # engine without the change
wrangler deploy --env dev >/dev/null && echo "dev worker = baseline (no change)"
python3 fc-run-FCBase89-battery.py $DEV shooting_baseline.json | tail -2
cp /tmp/worker.FCBase122.js worker.js                         # engine with the change
wrangler deploy --env dev >/dev/null && echo "dev worker = FCBase122 (shooting rule)"
python3 fc-run-FCBase89-battery.py $DEV shooting_candidate.json | tail -2
git checkout -q worker.js
python3 - <<'PY'
import json
def load(p):
    d=json.load(open(p)); items=d if isinstance(d,list) else d.get('results') or d.get('athletes') or []
    return {(i.get('name') or i.get('athlete')):i.get('composite') for i in items if isinstance(i,dict)}
a,b=load('shooting_baseline.json'),load('shooting_candidate.json')
print("\n%-22s %8s %8s %6s"%("athlete","before","after","move"))
for n in a:
    x,y=a.get(n),b.get(n)
    try: mv="%+.1f"%(float(y)-float(x))
    except: mv="?"
    print("%-22s %8s %8s %6s"%(n,x,y,mv))
PY
python3 fc-gate-FCBase89.py shooting_baseline.json shooting_candidate.json | tail -8
echo "DEV ONLY. Prod worker untouched. Send this output to Claude."
