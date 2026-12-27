# Acceptance plan, CL1076 S0 pre-check on 118 (written before the first run)

Governing text: GATE_CL1076_DENSE_R4_AND_S0_PRECHECK_118_r2.md (23e5f5bf), sections 3 and 4. Values are measurements; only
keys, identity, digests and the negative controls are pass/fail.

| # | Property | Check (script) | Expected, and where it comes from | Must pass | One violation that must fail |
|---|---|---|---|---|---|
| 1 | Code, entry helpers, sources, window table and weights are the bound bytes; the three weights carry their own seed and order | code/dryrun118.py | digests of the files here; 12-11 deploy list (133 manifest); completion receipts | all items PASS | weight 08 offered as seed 07 is refused |
| 2 | r4 on 118 gives the 12-11 S0 rows (two smoke windows) | code/compare_smoke.py | bitwise equal expected; a difference is reported, not a stop (CL1076 section 3 item 3) | 2 of 2 | one bit changed |
| 3 | KEYS: 5,858 windows, one S0 row each, same ids in table, ledger and run | tools/compare_s0.py | 5,858 (window table 7ebad77d) | three seeds | one ledger row removed |
| 4 | IDENTITY: model, seed, weight digest, sdc_id, anchor, roster | tools/compare_s0.py | completion receipts; window table | three seeds | rows of another seed; two windows swapped |
| 5 | VALUES: first 30 steps, six modes not reordered, first choice, scores | tools/compare_s0.py | none (measurement) | stand-in case with planted differences counted exactly | one coordinate moved by 2e-3 m raises the count by one |
| 6 | SELF: two processes of seed 06 on 118 | tools/compare_s0.py | none (measurement) | - | one bit changed |
| 7 | P, T, U, K, D hold for r4 on real scenes | code/checks_job.sh | PASS line of each tool; a failure is reported, not a stop (CL1076 section 3 item 6) | four windows, 15 arms | the tools' own negative controls |

Extra rows: the seed 06 second process runs on GPU0 and the first on GPU1, so equality covers both the process and the card.
If the rows differ, the two causes are not separated by this plan and the report says so.
