#!/usr/bin/env bash
# PROD deploy of the public-only build. Run only when Sridhar says so (Tenet 65).
set -euo pipefail
cd "$(dirname "$0")"
SITE="03408b50-33ef-4e80-b08f-a648c42eb2b4"; PROD="https://fieldcheck-app.netlify.app"
read -r -p "Deploy branch $(git rev-parse --abbrev-ref HEAD) to PROD? Type PROD to continue: " ok; [ "$ok" = "PROD" ] || { echo "Cancelled."; exit 1; }
bash build-public.sh
netlify deploy --prod --dir dist --functions netlify/functions --site "$SITE"
FAIL=0
set +eo pipefail  # checks below must run to the end and report, never die midway
HOME_T=$(curl -s "$PROD/" | grep -o '<title>[^<]*' | head -1)
for p in /worker.js /fieldcheck-worker.js /freezes/ /_private/strategist.html /CLAUDE_TENETS.md /LOVB_KEVIN_PARTNERSHIP.md /.dev.vars /source-dashboard.html /gp-deal-x8k3m1.html /moat.html /fieldcheck-friday-battlecard.html /fieldcheck-roadmap.html; do
  B=$(curl -s "$PROD$p" | head -c 4000 || true); T=$(printf "%s" "$B" | grep -o '<title>[^<]*' | head -1)
  C=$(curl -s -o /dev/null -w "%{http_code}" "${DEV:-$PROD}$p")
  if [ -z "$B" ] || [ "$T" = "$HOME_T" ] || [ "${C:0:1}" = "3" ] || [ "$C" = "404" ]; then echo "ok   private $p (not served)"; else echo "FAIL exposed $p"; FAIL=1; fi; done
for r in / /verdict /players /coaches /franchises /methodology /lovb /nba-draft /leaderboard /sealed-calls /agents /fc-iq-api /calibration /sports /sports/football /sports/basketball /pricing /demo; do
  C=$(curl -s -o /dev/null -w "%{http_code}" "$PROD$r"); [ "$C" = "200" ] && echo "ok   $r" || { echo "FAIL $r ($C)"; FAIL=1; }; done
[ $FAIL -eq 0 ] && echo "PROD GATE PASSED" || { echo "PROD GATE FAILED"; exit 1; }
