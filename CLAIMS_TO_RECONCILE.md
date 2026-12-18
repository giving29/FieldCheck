# Claims log (branch refresh/all-sports-2026-12)

Sridhar's decisions of Dec 18, 2026, applied on this branch.

## Resolved

1. **Accuracy.** Removed every "23 of 24 / 96% divergence accuracy" claim, and the coupled "88% overall accuracy" stat, from:
   accuracy.html, fc-calibration.html, fc-methodology.html, fieldcheck-about.html, fieldcheck-diverge.html,
   fieldcheck-home-final.html, fieldcheck-methodology.html, fieldcheck-nba-draft.html, fieldcheck-share.html,
   d-vc-8e2f11.html (and the same strings in their frontend/ copies).
   Replaced with the sealed ledger `h1_draft2026.SEALED.20260611_0548.json` (sealed 2026-06-11 05:48 UTC, before the
   June 23-24 draft), resolved 6 of 6: Dybantsa #1 (called 1-5), Peterson #2 (1-10), Boozer #3 (1-7), Wilson #4 (R1),
   Brown Jr. #6 (R1), Ament #13 (R1). Stated as tier-level range calls; intra-tier ordering is the next test.
   Historical divergence cases (Curry, Jokić...) are now described as calibration references read in hindsight, not an accuracy score.
2. **NBA Draft page.** "Check back / Come back June 24" replaced with the outcome (Wizards took Dybantsa #1, Jazz took
   Peterson #2), a sealed-ledger resolution table, and "the long-term Peterson read is measured over their careers".
   Countdown hidden. Methodology's "No accuracy claim yet" now reads "First sealed ledger resolved: 6 of 6 (June 2026).
   Every call is sealed before the outcome."
3. **Scale numbers.** leaderboard.html keeps 2,418,944 / 184,207 with the label "Modeled scale at full rollout, not
   athletes graded to date. Graded so far: 64 curated athletes." The fake live increment was removed (static now).
   "4 athletes scored" became "64 curated athletes graded so far" (count of CURATED_PLAYER_REGISTRY in worker.js:
   15 football, 15 men's basketball, 14 women's volleyball, 10 baseball, 10 women's basketball).
4. **Credibility claims removed.** "25 PhDs reviewing" and "120+ programs piloting" proof tiles (for-players,
   for-coaches, for-franchises), "25-PhD framework" bylines and metas, "24/25 PhD consensus" (polygon.html),
   "25 PhDs reviewing" (fieldcheck-features.html), the PhD tile in fc17-trust-strip.js, and "25-PhD panel" in
   fc17-s2*-data.js (now "FieldCheck IQ engine").

## Still open (Sridhar to decide)

- **NBA page grades vs the sealed ledger.** fieldcheck-nba-draft.html still shows Peterson 9.1 ICON+ / Dybantsa 9.0
  (logged May 15), while the sealed ledger has all six at 7.4 STAR and Tenet 57 caps non-HOF athletes at 9.0.
  The new home uses only the sealed ledger.
- **Internal docs that still describe a 25-PhD panel**, publicly reachable by URL but not linked from the site:
  METHODOLOGY_V17_V1.html, FC16_S13_HANDOFF.html, fieldcheck-roadmap.html, _private/*, and many legacy copies under
  frontend/ (faq, glossary, methodology, predictions, data-policy, pathway, etc.). Nothing on the site links into
  frontend/. Recommend removing frontend/ and _private/ from the deploy, or a forced `/frontend/* / 301!` rule.
- **"120+ calibration cases / case anchors"** (fieldcheck-methodology.html, fieldcheck-home-final.html, d-vc-8e2f11.html)
  kept as a corpus size, not an accuracy claim. Confirm the count.
