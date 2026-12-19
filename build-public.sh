#!/usr/bin/env bash
# Build dist/ with ONLY the public site. Never publish the engine, backups, docs or secrets.
# Allowlist: lowercase page .html, front-end fc*.js, sitemap/robots, _redirects. Everything else stays private.
set -euo pipefail
cd "$(dirname "$0")"
rm -rf dist && mkdir dist
shopt -s nullglob
for f in [a-z0-9]*.html; do cp "$f" dist/; done
for f in fc*.js; do cp "$f" dist/; done
for f in sitemap.xml robots.txt favicon.ico *.png *.jpg *.jpeg *.svg *.webp *.gif *.webmanifest; do [ -f "$f" ] && cp "$f" dist/; done
cp _redirects dist/
# Defence in depth: never ship these even if a rule above changes.
rm -f dist/worker.js dist/fieldcheck-worker.js dist/*.md dist/*.py dist/*.sh dist/*.log dist/*.json dist/*.txt.bak 2>/dev/null || true
# Internal pages: never public (round 2)
INTERNAL="amazed_audit fc-batch-test-report-v2 fc17-s4-api-spec fc_reveal fc_reveal_anim_skinner_v3 fc_reveal_v7 fc_reveal_v8 fc_v022_32_q_battery_report fieldcheck-friday-battlecard fieldcheck-roadmap sprint_b1_v5_audit_preview shorts_reels_prototype_v1 fieldcheck-photo-quality source-dashboard fieldcheck-home-final index.legacy-2026-12 moat gp-deal-x8k3m1 d-m-3c8f61"
for p in $INTERNAL; do rm -f "dist/$p.html"; done
for p in $INTERNAL; do [ -e "dist/$p.html" ] && { echo "ABORT: internal page $p in dist"; exit 1; }; done
for bad in worker.js fieldcheck-worker.js wrangler.toml .dev.vars .env; do [ -e "dist/$bad" ] && { echo "ABORT: $bad in dist"; exit 1; }; done
[ -d dist/freezes ] || [ -d dist/_private ] || [ -d dist/frontend ] && { echo "ABORT: private folder in dist"; exit 1; } || true
echo "dist/ built: $(ls dist | wc -l | tr -d ' ') files (public only)"
