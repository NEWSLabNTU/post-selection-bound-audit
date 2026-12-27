# Acceptance plan, batch 2 item 4 part A, revision 2 (research 11, 2026-12-26)

Supersedes ACCEPTANCE_PLAN_B2_ITEM4A_20261226.md (a000b2f4..., kept) for the program version below; every row of that plan stays, with the changes listed here.
Tier 1 - if wrong we lose post-hoc description tables; recovered by a new version of the program and a rerun on the same stored records.
Action: run b2_item4_02.py (sha256 cb578362ca467d5b056bac3de50d4fb0a7c9fe320eb9c01e623fde949aa6f6b2) on 241 into the new folder /home/thsxw/cl1329_b2_01/item4run02, read-only on stored records.

Why a version 02: run #12636 of b2_item4_01.py stopped with rc 1 (KeyError) at the DenseTNT rows, which carry no N6_abstain key (key-name run #12653, readback #12657; NDPNet rows carry it on all 5,858 rows of seed 20261006). Before that stop it had loaded AutoBot, Wayformer and NDPNet; it wrote no table. The coordinator's message of 10:47 fixed the rule for the strongest direct correction (note cd49a828..., section 3 item 2, condition 2).

Local test: test_b2_item4_02.py (a781a1680a802f74e4abb3bf4e3c80181d75d2633445f9c04cd6c581e623da3f), run01 24/24 PASS.

| Property | Check (where) | Must pass | Must fail |
|---|---|---|---|
| N6 acting where the rows carry no flag: nonzero N6 increment, marked as such | `t1_cell`: nact = N6 - C_eval != 0 when no row has N6_abstain; nact_kind=increment_nonzero; note N6_abstain_not_in_rows | local test: rows without the key give acting [1, 0, 0] and the marks | N6_abstain on some rows only stops |
| Strongest direct correction by condition 2 | `pick_by_util`: candidates C(F0), CG(F0), N1-N6(F0) with a stored inner utility; first maximum in that order; tie count printed | selftest: all tied picks C(F0), tie count 8; N6-1se with a higher utility is not picked | version 01's order picks N1(F0) on the same tie |
| Wayformer selection fields shown by name | `wf_cell` prints all key names of REDUCED.stats | names printed, no value | n/a |

Not in this run: NDPNet and DenseTNT per-fold chosen parameters and inner utilities: not stored in their first-read records (no record named F_statistics; no selection key in seed.json, components.npz or the rows; run #12653), so condition 2 is applied to AutoBot and the other cells are written "没存".
