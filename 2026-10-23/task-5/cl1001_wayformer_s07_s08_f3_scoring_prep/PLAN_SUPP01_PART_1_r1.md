# CL1001 supplement 01: plan, part 1 (P7 port test, and the window-number rule), r1

Written 2026-12-07 by the CL1001 executor, before the first run of the script named here. The digest and clock reading are in `records/PLAN_SUPP01_PART_1_DIGEST.txt`.

- Supplement: `SUPPLEMENT_01_CL1001_POST_SCORING_PLACEBO_DONOR_RATIO.md` b5cf327f…. Step 0: the CLAIMS receipt beside it ends in `RESULT: PASS` and records the same digest.
- Owner's instructions for this supplement:
  - report all four aggregations;
  - the main reading in the text is the arithmetic mean of the per-seed ratios;
  - do not open the cl240 folder;
  - now only the port comparison, the synthetic rehearsal and the unsigned document;
  - the three development truth reads come after the Δ_WF lock and the owner's signature.
- Part 2 (P8 driver and rows) and the P9 document follow; each part is recorded before its own first run.

## Fixed definitions (written before any run)

- **Window number:** the 0-based position of the window in its seed's formal ledger `INDEX.json` `windows` list. Every window keeps its number, NA windows included. Stream: `SeedSequence([20261117, 31, seed integer, window number])` (core `stream`).
- **Seed number:** the seed integer, 20261006 / 20261007 / 20261008.
- **Window population of one seed:** the scorable windows (all 30 scoring frames valid, registered `read_label`), in ledger order. Donor pools are formed inside this population (core `donor_pools`).
- **Speed at t0:** `hypot(obj_trajs[0, 20, 35:37])` of the cached window's S0 input when `obj_trajs_mask[0, 20]`, else NaN. This is the producer's own expression: `wayformer_posttraining_ports/run_ports.py` line 101, through `wfledger.history.load_window`. A NaN speed falls into the core's top tier (`speed_tier`: both comparisons false); the count is reported.
- **Vehicle-day:** the ledger's own `vehicle_day` field per window (written by `wfledger/ledger.py` from the cache).

## Row

| Row | Property | Check (script, SHA-256) | Passing case | Single-field refused cases |
|---|---|---|---|---|
| P7 | Same window-level construction as AutoBot: J, D(a), H, Hdel (only when L_w ≥ 1), donor pool (same tier, other vehicle-day, J0 > 0, 20 nearest by (J0, window_id)), 20 draws from the stream, donor scaling to J0, H′ / Hdel′ as the mean over draws, empty pool gives no H′ | `exec/test_wf_placebo_port.py` (digest in the digest file) running `cl240_core.py` 00ddbf73… itself and `exec/wf_placebo.py` on 160 constructed windows. The windows cover tiers 0/1/2, a tier-2 vehicle-day with empty pools, a J0 = 0 window, full pools of 20, and 0–3 occupied slots × 0–4 candidates. Bitwise (`float.hex`) equality of J0, H, Hdel, H′, Hdel′, identity check and donor-scale deviation; pools equal | the module as written | same-vehicle-day donor admitted; scaling left out; pool of 19 — each must make the same comparison report a difference |

Differences from the core's constants that the module states (the registered Wayformer scoring governs):

- **Top-1:** the ledger's stored `top1`, not the core's argmax of probabilities. The rehearsal counts actions where the two differ.
- **J summation:** the core's numpy sum is kept; the registered loss uses `math.fsum`. The P9 anchor bounds the difference at a relative 1e-9.
- **Frames and coordinates:** identical (30 frames, x/y).
- **Computed quantities:** only the quantities asked for. The core's sign and rotation placebos, PT-1 and PT-3 are omitted; none of them uses the donor stream before the 20 draws.

The port test runs on the PC and again on 241, in the new root `/home/thsxw/cl1001_placebo_rehearsal_01`, with the same bytes.
