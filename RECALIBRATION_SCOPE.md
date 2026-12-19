# FieldCheck Engine Recalibration — Scope for the Uncapped UTR Scale (LAB)
_The parked #3. This is a dedicated lab session, done fresh — NOT an end-of-session quick edit._
_Grounding: FIELDCHECK_SCALE_MODEL_V2.md (uncapped model) + DECISIONS.md (settled numbers)._

## THE GOAL
Recalibrate the grading engine (worker.js on `lab`) from the OLD bounded model
(10 = unreachable, GOAT ≈ 9.3 ceiling) to the NEW uncapped UTR model
(no ceiling; GOATs land where they naturally land; tough grading preserved).

## WHY IT'S BLOCKED / HARD
- Current engine runs HOT and BOUNDED: curated Hentz came back 9.3 (tied Larson) — wrong.
- The absolute scale is unusable; only relative ordering has signal today.
- Uncapping without recalibrating would just push everyone toward a fake-high ceiling.
- This is real algorithm work on a 3MB worker — needs focus, not a rushed pass.

## THE WORK (in order, next lab session)
1. **Define the uncapped anchor set.** Pick ~10 cross-sport GOATs and where they SHOULD land
   on the uncapped scale (Jordan, Larson, Messi, etc.) — the calibration targets. Decide the
   density: how tight is the top band (UTR keeps top-100 near 16), how much headroom above the GOAT.
2. **Rewrite the composite/scaling logic** in worker.js so the number is open-ended, not clamped at 10.
   Preserve the tough grading (every point earned; most athletes low; 8+ rare).
3. **Re-grade the anchor set on dev-worker**, confirm GOATs land at their targets and the
   spread is honest (a libero ≠ tied with a 4x Olympian OH).
4. **Re-grade the curated marquees** (LOVB + MLV + the 12 MLV profiles) → get fair uncapped absolutes.
5. **Update the case study + any scale-showing pages** with the new absolutes (currently anchored/illustrative).
6. **Promote lab → prod worker** only after the anchor set + curated set validate.
7. Then /verdict deep-links show uncapped numbers for everyone, and the MLV profiles work on prod.

## VALIDATION GATES (don't promote until all pass)
- GOAT anchor set lands at targets (±0.2)
- No position inversion (libero not tied with elite OH; setter not above GOAT)
- Tough grading intact (median amateur stays low; 8+ stays rare)
- LOVB still stacks above MLV (the case study thesis must survive recalibration)
- curated_lookup_succeeded across all marquees on dev-worker

## FILES / COMMANDS (from prior lab sessions)
- Engine: worker.js on `lab` branch. Deploy dev: `wrangler deploy --env dev`
- Dev worker: fieldcheck-proxy-dev.sridhar-nallani.workers.dev
- Grade: POST /verdict/player {name, sport, skipCache:true} → encyclopedia.eval_grid.composite
- MLV profiles + aliases already injected on lab (commit 36e463b)
- Batch graders exist: grade_all_mlv.sh, regrade_missing.sh (in the script archive)

## NOTE
This is the single highest-leverage remaining FieldCheck work — it's what makes the
uncapped model REAL (not just canon + copy). But it's a focused lab session. Do it fresh.

---

## UPDATE · Dec 18 2026 — the re-grade, scoped (STATUS: PARKED, stay put; nothing below is running)

### Decision 0 (Sridhar, before any re-grade): which scale is canon?
Our own docs disagree, and the site and the engine follow different ones:
- FIELDCHECK_SCALE_MODEL_V2.md (Jul 2026, marked CANON): uncapped, UTR-style, no 10 ceiling.
- DECISIONS.md ladder (Jun 13) and the live site (/methodology, /scale, since Aug): 0-10, the GOATs at 9, 10 stays open,
  best HS about 4, 5-6 real college track, 7+ Hall of Fame trajectory.
- The engine prompt anchors: Jordan 1996 9.9, Duncan 9.6-9.7, Curry 9.0-9.3, D1 All-American cap 7.4, HS #1 5.3.
Pick one. Everything below re-derives from it. (Site copy today = the Jun 13 ladder.)

### What we found (Dec 18, engine run locally on all 64 curated marquees, verdict-instant)
- 56 of 64 return exactly 7.4: every curated football, baseball and women's-basketball player and nearly all
  men's basketball. The D1 cap is doing all the work; the curated data pins everyone to it.
  Caden Durham (LSU RB) reads the same as Jeremiah Smith. Doctrine bands say D1 starter 5.8-6.2, conference POY 6.6-7.0,
  All-American 7.0-7.4.
- Above 9 for non-GOATs (Tenet 57): Cooper Flagg 9.3, Jordan Larson 9.3, Kelsey Robinson-Cook 9.2, Jordan Thompson 9.2.
- Facets above 9 on college players (e.g. Jeremiah Smith physical 9.5, production 9.3) while the composite is 7.4.
- Stale identity data: Dybantsa "BYU freshman", Smith "sophomore", Flagg "NBA-bound".
- The site board and the verdict page's embedded corpus were rescaled to the Jun 13 ladder (GOAT per sport = 9.0) on
  Dec 18 so the site is internally consistent. Search results (engine) are not yet.

### Rookie-year learning (2026 draft class, ~quarter season; sealed calls unchanged)
- Held: production depth (Boozer leads rookies in advanced metrics), two-way impact (Peterson).
- Missed: coverage (Acuff, pick 7, and Lendeborg, pick 11, lead the class; never read) -> Tenet 66.
- Missed: shooting under-weighted for guards/wings (Dybantsa 28% 3P / 72% FT; Peterson ~36% 3P)
  -> FCBase122 on branch engine/shooting-v1: basketball guards/wings TALENT weighs FT%, 3P% + volume, TS%.
  Verified: all 64 curated composites unchanged by it. Live A/B: engine-shooting-dev-test.sh (dev worker only).
- Next scored checkpoint: April 2027 (end of rookie season). Publish hits and misses together.

### The re-grade, in order (dev worker only; Tenets 54, 60, 65)
1. Settle Decision 0. Write the anchor set (about 10 cross-sport GOATs + where they land) into DECISIONS.md.
2. Align the engine prompt anchors to it (Jordan, Duncan, Curry, Flagg lines) and enforce Tenet 57 in code, not just prompt.
3. Re-grade the 64 curated college marquees from evidence into the doctrine bands (awards + production + role),
   instead of all sitting on the cap. Refresh stale identity data (draft picks, class year, current team).
4. Re-grade the legends/pros list the board uses, so the board is generated from the engine (one source of numbers).
5. Gates before any promote: anchor set within 0.2; spread test (target moves, others hold, HS capped and varied);
   no position inversions; 8+ stays rare; college median stays low; sealed calls untouched.
6. Regenerate the leaderboard, hero, verdict corpus and sport pages from the engine output (tools/pages/build_pages.py).
7. Promote dev -> prod worker only on Sridhar's say-so.
