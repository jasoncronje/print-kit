---
name: fit-test
description: Fit-test pieces and clearance ladders, printer calibration, recording fit results in data/fits.csv and failed prints in data/prints.csv. Use when a fit is critical (snaps, pockets, plugs, keys, bezels), when the user reports how a test print fit, wants to calibrate to their printer or says the calibration piece is printed, or when a print came out wrong.
---

# Fit testing

Sizes of the object itself: `measure` skill. The user's numbers live in the workspace data folder (`data/` unless the profile says otherwise).

## Calibrating the printer

The ready-made calibration gauge gives the user's own snug and free gaps for round and shaped
fits, with no calipers. Offering it, the questions to ask after the print and how to record the
answers: `calibration.md` in this folder.

## Fit-test pieces

Offer one before the full part whenever a fit is critical (profile rule `fit_test_first`). The user
may skip it: that's their call.

- **Skip it when the geometry is already proven.** Reusing a pocket copied number-for-number from a
  part the user has printed and likes (crush ribs, mouth chamfer, cord slot) needs no new test unless
  the print orientation of that feature changed; say what changed and what the small risk is, don't
  push a test the user sees as pointless.
- **It tests something calipers can't**: a clearance, a snap, a proud height, a seat. If calipers would
  answer it, don't print it.
- **Cut from the real part**: `intersection(){ real_part(); box; }`, so it carries the real geometry,
  including every feature it's meant to check (a sensor jig without the sensor holes tests nothing).
- **Small and fast**: trim to the minimum height; 10–30 min is the target. Fill bays and ceilings solid
  and re-cut only what's tested, so it prints without overhangs.
- **Flat on the plate**, with the face being tested on the bed. Never standing on edge.
- **A ladder brackets the answer**: 3–4 steps, including one tighter than you expect to win. Engrave
  dots or numbers to tell steps apart and mark the current value.
- **Same nozzle and material as the real part.** Fits don't carry across nozzles.
- **Show a render of what to check** on it, and say which pieces are throwaway and which are reusable.
- After a full print fails, isolate the hardest fit in a jig and iterate the jig, not the whole part
  (six 30-minute jig versions beat reprinting a whole dock).
- Offer jigs that check compatibility with parts the user already owns before committing to a design.

## When the user reports a fit

1. **Take their words as data.** "Nice and tight" / "snug" = choose it. "A little loose" = reject.
   "Had to force it" = too tight.
2. **Check the direction** before changing anything: which feature, which end, tighter or looser.
3. **Tight at one end, loose at the other?** Suspect a number on the wrong end first, from swapped
   values or swapped names.
4. **Add one row per variant** to `data/fits.csv` (losers too), with `chosen = yes` on the winner.
   Basis per side unless it's a bore (`diametral`) or a height (`proud`). Nozzle and material on every row.
5. **Update the model**: the value, and a comment with the date and result
   (`round_clearance = 0.5; // fit test 2026-10-22: best of 0.5/0.75/1.0`).
6. **Say exactly what changed**: which dimension, which direction, by how much.

## When a print comes out wrong

Add a row to `data/prints.csv`: what failed, and the rule it taught. If the rule is general, also add
it to the profile's `notes` so every session sees it.
