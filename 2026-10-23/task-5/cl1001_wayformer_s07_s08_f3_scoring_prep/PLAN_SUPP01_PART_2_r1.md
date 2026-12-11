# CL1001 supplement 01: plan, part 2 (P8 synthetic rehearsal), r1

Written 2026-12-07 by the CL1001 executor, before the first run of the scripts named here. The digest and clock reading are in `records/PLAN_SUPP01_PART_2_DIGEST.txt`.

- Part 1 (`PLAN_SUPP01_PART_1_r1.md` 5d3400f9…, 13:55:26) is unchanged. Its P7 port test passed on the PC (`records/P7_PORT_TEST_PC_01_OUTPUT.txt`).
- 241 root `/home/thsxw/cl1001_placebo_rehearsal_01` was created at 13:57 (#6256), after df. The supplement's scripts and a byte copy of `cl240_core.py` (00ddbf73…) are in `exec/`.
- That setup script ended rc 1 on its last display-only grep (the base.json key format). The digests it needed had already printed.

Scripts (SHA-256 before first run):

- `exec/placebo_rehearsal.py` ec5f814bede4799278bfa63ba5b5e8eb430b0b65a1b5f9c1f0c894730d9545bd
- `exec/placebo_combine.py` be8416f075d6e98cbb2510e0511e14c07a7de27d1f2c4af13152a10fe2491c65
- `exec/wf_placebo.py` 2547f784…
- `exec/test_wf_placebo_port.py` 2cb5c565…
- driver `records/run_p8_a_241.sh` 9739321af9a516e142642701bf121b0ee32bcc81d515a7f970b32c68d8253a3a: port test on 241 → refused case → seed 06, nice 15 / ionice -c2 -n7, CPU only.

Configurations:

- `records/P8_CONFIG_s06_r1.json` 0b48c712…
  - Formal ledger: 06 rehearsal formal 0010142d….
  - Targets: `dec05_pair_01/run/synthetic.h5` cab9885b….
  - Group map: 9fad0f67….
  - Cache: 7f5ba0c4….
  - Anchor source: the 06 full-pair rehearsal's formal scoring receipt 509b277b….
  - Aggregator: ego_scorer 2c422b83….
- `records/P8_REFUSE_CONFIG_r1.json` 6e4ac9d3… is the same file with one field changed: the H5 path names the development H5 under `/mnt/evo/.../dev_cl447_wayformer/real/h5`.
- The 07 and 08 configurations are written after their P4 roots exist. They follow the same form, with each seed's `pair_01/run` and its own formal ledger (part 2 addendum when written).

Read paths outside the supplement's own access rows, used under dispatch CL1001's access block:

- the cache `/home/thsxw/cl788/full01_20261130_s05/full/cache`, for speed at t0;
- the group map `/home/thsxw/cl812_s06_production_01/groups.json`;
- `/home/thsxw/cl131/cl149_gate/ego_scorer.py`, the registered day-equal aggregator.

The `wfledger` package is imported from `/home/thsxw/cl812_s07_rehearsal_01/candidate_01`; its files are byte-equal across the three bundles (P1 diff).

| Row | Property (supplement P8 / P9 items 2–4) | Check | Passing case | Single-field refused case |
|---|---|---|---|---|
| P7-241 | port test as part 1, on 241's numpy | `test_wf_placebo_port.py` → `RESULT port PASS` | as on the PC | the three variants of part 1 |
| P8-guard | the module refuses the development H5 root before opening anything | string test on the configured path, before any filesystem call or import; then the resolved path; then the digest | the 06 configuration proceeds | `P8_REFUSE_CONFIG_r1.json`: rc ≠ 0, "STOP REFUSED: the development H5 root is not a rehearsal target", no output directory |
| P8-anchor | right after the truth read, before any placebo quantity: J(S0) against the registered S0 Top-1 ADE of the same targets, relative difference ≤ 1e-9 (absolute when the registered value is 0), NA positions equal; a miss stops | inside `placebo_rehearsal.py` | 06 rehearsal | (a miss stops the run with "ANCHOR:"; not constructed separately) |
| P8-out | per seed: window count, pool-size quantiles, empty-pool count, largest relative donor-scale deviation, largest identity deviation (e′ = e), count of stored-Top-1 ≠ argmax, NaN speeds, tier counts; swaps and deletions: H̄ (all scorable), H̄ and H̄′ on the ratio windows (non-empty pool), simple and day-equal, ρ and H̄ − H̄′ | `SUMMARY.json` in the seed's output directory; per-window rows (`WINDOWS_PLACEBO.jsonl`, no truth, no e) stay on 241; only SUMMARY comes to the PC | all fields present, identity deviation 0.0 | — |
| P8-combine | across seeds, both aggregations, swaps and deletions: ratio of the three-seed means and mean of the per-seed ratios (main reading: mean of the per-seed ratios, owner 2026-12-07) | `placebo_combine.py` on the three SUMMARY files | seed set exactly 06/07/08 | a missing or repeated seed stops (assert) |

Every output file carries the mark "EXPLORATORY".
