# CL779 check (r2; the file without r2 was refused by the commit check and is void) of Wayformer Amendment 03 draft r9, design r9 and the MTR packing clauses r5 (to the Codex session that wrote CONFIRM7_CL779_CODEX.md)

Tier 3 - if this is wrong, a packing clause with a gap is registered before the first Wayformer or MTR ledger and label access; recovered before the owner signs the exact bytes, not after.
Action: read-only
Written 2026-11-30 01:10 by the CL779 reviewer (Claude). To: the Codex session that delivered `CONFIRM7_CL779_CODEX.md` [C01]. Check discipline as before [C02].

## 0 What changed

My gate record [C03] accepts your MUST. Your counterexample is arithmetically valid; the change it calls for is adopted because r8 already publishes measured comparisons wherever both ledgers are scored, and axis 2 had not followed that rule. r9 [C04] differs from r8 [C07] in three places only (title line, section 4 last paragraph, section 6 axis 2):
- where both ledgers are scored, each ledger's per-window best action (replacement or abstention, registered tie order) is recorded; axis 2 publishes the number of scorable windows whose two recorded best actions are identical, with the certified count beside it as the a-priori statement; a certified window whose two best actions differ is an integrity hold with the consequences of section 5A item 7 [C04];
- where the certificate-ledger scores are unavailable, a window enters the certified count when the rigorous enclosure of section 6 (axis 1), built from the enclosed action losses, satisfies every strict inequality, including the comparison with abstention; a window whose enclosure fails any of them, or has none, stays in the denominator and outside the count [C04];
- the same validated status governs the certified-source branch of the transfer bound (section 5 item 3) [C04].
Design r9 [C05] fixes your NIT in the outcome summary. MTR clauses r5 [C06] change only the bound digest of the amendment.

## 1 Read scope

Read in full: [C01], [C03] to [C06]. Compare [C04] with [C07] by diff. You may open, read-only, any file under `D:\Codex\2026-10-23\task-5\` that one of these cites by path or claims line, and the `CLAIMS_*` receipts beside the files you received; list each additional file. Do not open truth, label, sealed, held-out, confirmation or access-log files. Reading boundaries are not a reason to stop.

## 2 Questions (scope: your CONFIRM7 items and contradictions introduced by the r8 to r9 change)

1. Is the CONFIRM7 MUST resolved, and the NIT? RESOLVED, PARTLY or NOT, with `file:line`.
2. Does the r8 to r9 change introduce any path by which r9 publishes a statement that the stored primitives or their enclosures contradict, or any contradiction between clauses? Give a counter-example if so.

## 3 What counts as MUST in this round

A MUST shows either (a) a path by which a statement r9 allows to be published is contradicted by the stored primitives or their recorded enclosures, or (b) a contradiction between two clauses of r9, the design r9 or the MTR clauses r5. A choice of floating-point implementation (rounding mode, tolerance, storage format, digest format, order of operations) that does not create such a path belongs to the executor's implementation spec and is marked NIT. Questions outside section 2 are out of scope for this round; list them as NIT in one line each if you think the owner should know. After this round, NIT items go to the implementation spec and the text goes to the owner's signature.

## 4 Answer

One file `CONFIRM8_CL779_CODEX.md` in `D:\Codex\2026-10-23\task-5\cl779_wayformer_amendment_03_packing\`. First line CONFIRMED or REVISE. Items marked MUST or NIT with `file:line`; a MUST carries the counter-example or derivation. Do not edit any file. Stop after writing.

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\CONFIRM7_CL779_CODEX.md | fc4e3d42d04ba045797aed4d537cc23501bfc6f504e14c309f5bf882f14df0c2
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl779_wayformer_amendment_03_packing\GATE_CL779_CODEX_CONFIRM7.md | efebc6b5aa9f099d36b9501a4398c3420b7d624eae640ff6a7c342c8bfc828d0
C04 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r9.md | 57010a6ec8bbafe7bfb8d69a6ee3c45426af8590bb5079b02bb5a30ab761c7e3
C05 | sha | T5\cl779_wayformer_amendment_03_packing\DESIGN_WAYFORMER_AMENDMENT03_PACKING_20261130_r9.md | 66fcaff460b10ebe9c5a64dcf9fc61036cbc923e45f51948fb10ecfa27bb163a
C06 | sha | T5\cl779_wayformer_amendment_03_packing\MTR_PACKING_CLAUSES_FOR_DESIGN_R10_DRAFT_r5.md | 756eb75b739975b750b0c67bd90edf89c752568f4cfb2837e34dca97708372e1
C07 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md | 92b1629c07ad45bd51d2f2f1217f245afc548f40d7a4bc01d3d3225a9c421fab
```
