#!/usr/bin/env bash
# PROD deploy of the public-only build. Run only when Sridhar says so (Tenet 65).
set -euo pipefail
cd "$(dirname "$0")"
SITE="03408b50-33ef-4e80-b08f-a648c42eb2b4"; PROD="https://fieldcheck-app.netlify.app"
read -r -p "Deploy branch $(git rev-parse --abbrev-ref HEAD) to PROD? Type PROD to continue: " ok; [ "$ok" = "PROD" ] || { echo "Cancelled."; exit 1; }
bash build-public.sh
netlify deploy --prod --dir dist --functions netlify/functions --site "$SITE"
FAIL=0
for p in /worker.js /fieldcheck-worker.js /freezes/ /_private/strategist.html /CLAUDE_TENETS.md /LOVB_KEVIN_PARTNERSHIP.md; do
  C=$(curl -s -o /dev/null -w "%{http_code}" "$PROD$p"); [ "$C" = "200" ] && { echo "FAIL exposed $p"; FAIL=1; } || echo "ok   private $p ($C)"; done
for r in / /verdict /players /coaches /franchises /methodology /lovb /nba-draft /leaderboard; do
  C=$(curl -s -o /dev/null -w "%{http_code}" "$PROD$r"); [ "$C" = "200" ] && echo "ok   $r" || { echo "FAIL $r ($C)"; FAIL=1; }; done
[ $FAIL -eq 0 ] && echo "PROD GATE PASSED" || { echo "PROD GATE FAILED"; exit 1; }
