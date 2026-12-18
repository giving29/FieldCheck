#!/usr/bin/env bash
# Deploy branch refresh/all-sports-2026-12 to the DEV site only (Tenet 65). Never --prod.
# Run from ~/Desktop/fieldcheck-proxy:   bash deploy-site-dev.sh
set -euo pipefail
BRANCH="refresh/all-sports-2026-12"
SITE="03408b50-33ef-4e80-b08f-a648c42eb2b4"
DEV="https://fieldcheck-dev--fieldcheck-app.netlify.app"

git fetch origin "$BRANCH"
git checkout "$BRANCH"
git pull --ff-only origin "$BRANCH"

echo "== Deploying to DEV ($DEV), not prod =="
netlify deploy --dir . --alias fieldcheck-dev --site "$SITE"

echo "== Gate: every nav route must resolve to its own page, not the home title =="
HOME_T=$(curl -s "$DEV/" | grep -o '<title>[^<]*' | head -1)
FAIL=0
for r in /verdict /players /coaches /franchises /methodology /login /lovb /lovb-vs-mlv /leaderboard \
         /nba-draft /about /fit /loop /feed /gems /video-iq /more /coverage /discovery /accuracy /calibration /diverge; do
  T=$(curl -s "$DEV$r" | grep -o '<title>[^<]*' | head -1)
  if [ "$T" = "$HOME_T" ] || [ -z "$T" ]; then echo "FAIL $r"; FAIL=1; else echo "ok   $r  ${T#<title>}"; fi
done
grep -q "crew of AI agents" <(curl -s "$DEV/") && echo "ok   home has the Agents section" || { echo "FAIL home missing Agents"; FAIL=1; }
curl -s "$DEV/home-legacy" | grep -q "<title>" && echo "ok   /home-legacy (old home, one URL away)"
[ $FAIL -eq 0 ] && echo "GATE PASSED. Review $DEV, then promote to prod only when you say so." || { echo "GATE FAILED. Do not promote."; exit 1; }
