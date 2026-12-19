#!/usr/bin/env bash
# Deploy branch refresh/all-sports-2026-12 to the DEV site only (Tenet 65). Never --prod.
# Run from ~/Desktop/fieldcheck-proxy:   bash deploy-site-dev.sh
set -euo pipefail
BRANCH="${BRANCH:-nav/three-menus}"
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
set +eo pipefail  # checks below must run to the end and report, never die midway
HOME_T=$(curl -s "$DEV/" | grep -o '<title>[^<]*' | head -1)
FAIL=0
for r in /verdict /players /coaches /franchises /methodology /login /lovb /lovb-vs-mlv /leaderboard \
         /nba-draft /about /fit /loop /feed /video-iq /more /coverage /discovery /sealed-calls /scale /agents /fc-iq-api /about /players /coverage /discovery /sports /sports/football /sports/basketball /sports/soccer /pricing /demo; do
  T=$(curl -s "$DEV$r" | grep -o '<title>[^<]*' | head -1)
  if [ "$T" = "$HOME_T" ] || [ -z "$T" ]; then echo "FAIL $r"; FAIL=1; else echo "ok   $r  ${T#<title>}"; fi
done
HOME_T=$(curl -s "$DEV/" | grep -o '<title>[^<]*' | head -1)
for p in /worker.js /fieldcheck-worker.js /freezes/ /_private/strategist.html /CLAUDE_TENETS.md /LOVB_KEVIN_PARTNERSHIP.md /.dev.vars /source-dashboard.html /gp-deal-x8k3m1.html /moat.html /fieldcheck-friday-battlecard.html /fieldcheck-roadmap.html; do
  B=$(curl -s "$DEV$p" | head -c 4000 || true); T=$(printf "%s" "$B" | grep -o '<title>[^<]*' | head -1)
  C=$(curl -s -o /dev/null -w "%{http_code}" "${DEV:-$PROD}$p")
  if [ -z "$B" ] || [ "$T" = "$HOME_T" ] || [ "${C:0:1}" = "3" ] || [ "$C" = "404" ]; then echo "ok   private $p (not served)"; else echo "FAIL exposed $p"; FAIL=1; fi; done
grep -q "crew of agents" <(curl -s "$DEV/") && echo "ok   home mentions the agents" || { echo "FAIL home missing agents line"; FAIL=1; }
HOMEB=$(curl -s "$DEV/")
printf "%s" "$HOMEB" | grep -q 'class="fctn"' && echo "ok   home has the three-menu bar" || { echo "FAIL home missing three-menu bar"; FAIL=1; }
printf "%s" "$HOMEB" | grep -q 'Run a verdict</a></div>' && { echo "FAIL old Run a verdict link still in the top bar"; FAIL=1; } || echo "ok   Run a verdict out of the top bar"
curl -s -o /dev/null -w "%{http_code}" "$DEV/accuracy" | grep -q 301 && echo "ok   /accuracy -> /sealed-calls" || { echo "FAIL /accuracy not redirecting"; FAIL=1; }
for r in /calibration /gems /diverge; do curl -s -o /dev/null -w "%{http_code}" "$DEV$r" | grep -q 301 && echo "ok   $r retired (301)" || { echo "FAIL $r not redirecting"; FAIL=1; }; done
curl -s "$DEV/fc-topnav.js" | grep -q 'fctn-inner' && echo "ok   shared bar script served" || { echo "FAIL fc-topnav.js not served"; FAIL=1; }
curl -s -o /dev/null -w "%{http_code}" "$DEV/moat" | grep -q 301 && echo "ok   /moat -> /loop" || { echo "FAIL /moat not redirecting"; FAIL=1; }
[ $FAIL -eq 0 ] && echo "GATE PASSED. Review $DEV, then promote to prod only when you say so." || { echo "GATE FAILED. Do not promote."; exit 1; }
