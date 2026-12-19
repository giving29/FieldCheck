#!/usr/bin/env bash
# Deploy branch refresh/all-sports-2026-12 to the DEV site only (Tenet 65). Never --prod.
# Run from ~/Desktop/fieldcheck-proxy:   bash deploy-site-dev.sh
set -euo pipefail
BRANCH="${BRANCH:-cleanup/site-audit}"
SITE="03408b50-33ef-4e80-b08f-a648c42eb2b4"
DEV="https://fieldcheck-dev--fieldcheck-app.netlify.app"

if [ "${GATE_ONLY:-0}" != "1" ]; then
git fetch origin "$BRANCH"
git checkout "$BRANCH"
git pull --ff-only origin "$BRANCH"

echo "== Deploying to DEV ($DEV), not prod =="
bash build-public.sh
netlify deploy --dir dist --functions netlify/functions --alias fieldcheck-dev --site "$SITE"
fi

echo "== Gate: every nav route must resolve to its own page, not the home title =="
HOME_T=$(curl -s "$DEV/" | grep -o '<title>[^<]*' | head -1)
FAIL=0
for r in /verdict /players /coaches /franchises /methodology /login /lovb /lovb-vs-mlv /leaderboard \
         /nba-draft /about /fit /loop /feed /gems /video-iq /more /coverage /discovery /accuracy /calibration /diverge; do
  T=$(curl -s "$DEV$r" | grep -o '<title>[^<]*' | head -1)
  if [ "$T" = "$HOME_T" ] || [ -z "$T" ]; then echo "FAIL $r"; FAIL=1; else echo "ok   $r  ${T#<title>}"; fi
done
HOME_T=$(curl -s "$DEV/" | grep -o '<title>[^<]*' | head -1)
for p in /worker.js /fieldcheck-worker.js /freezes/ /_private/strategist.html /CLAUDE_TENETS.md /LOVB_KEVIN_PARTNERSHIP.md /.dev.vars; do
  B=$(curl -s "$DEV$p" | head -c 4000 || true); T=$(printf "%s" "$B" | grep -o '<title>[^<]*' | head -1)
  if [ -z "$B" ] || [ "$T" = "$HOME_T" ]; then echo "ok   private $p (not served)"; else echo "FAIL exposed $p"; FAIL=1; fi; done
grep -q "crew of agents" <(curl -s "$DEV/") && echo "ok   home mentions the agents" || { echo "FAIL home missing agents line"; FAIL=1; }
curl -s "$DEV/home-legacy" | grep -q "<title>" && echo "ok   /home-legacy (old home, one URL away)"
[ $FAIL -eq 0 ] && echo "GATE PASSED. Review $DEV, then promote to prod only when you say so." || { echo "GATE FAILED. Do not promote."; exit 1; }
