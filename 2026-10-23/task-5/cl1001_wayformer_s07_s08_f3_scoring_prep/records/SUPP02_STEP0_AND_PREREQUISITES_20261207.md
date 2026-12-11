# CL1001 supplement 02: step 0 and prerequisites (executor note, 2026-12-07 ~14:10)

- Supplement 02 `SUPPLEMENT_02_CL1001_PLACEBO_READS_UNDER_OWNER_RULE.md`: the received bytes hash to c25fe93a35244511f65d99f1b57be3561f9103618a7d2f565345c333a5496b81. The CLAIMS receipt beside it ends in `RESULT: PASS` (flags 0).
- Supplement 02 supersedes, in supplement 01: section 1 item 3, P8 as a delivery item, and P9 items 1 and 5. It also replaces the access block for the real run. The rest of supplement 01 stands.
- P7 is satisfied before any real read. The port test passed on the PC (`records/P7_PORT_TEST_PC_01_OUTPUT.txt`) and on 241 (#6258, `RUN_P8_A.log`, port rc 0).

## Start condition: not met

The real Δ_WF lock JSON does not exist. The lock run keeps the dispatch's process, and the dispatch does not let this executor run it (C09). The lock also needs the real 07 and 08 scoring outputs, which come after their own F3 and scoring documents. So nothing in this supplement runs on real data now.

## Points to settle before the first read (nothing done yet)

1. **Registration behind the unlock.**
   - The seed bundles' `access_io.unlocks` (dev branch) requires the registration digest to equal PLAN_SHA 405f50ad…, which is `/home/thsxw/cl812_s06_production_01/wayformer_plan_v1_0.md`. That path is not in supplement 02's READ rows.
   - It also requires each seed's signed F3 unlock and the bundle's own seed.
   - Supplement 02 asks only for check_split with a purpose of its own ("the registration file behind the unlock is yours to pick").
   - Planned form: a small reader in `/home/thsxw/cl1001_placebo_real_01` that calls `cl131.common.check_split('dev', 'placebo_donor_ratio', unlock)`, then reads center_gt_trajs / mask through the group map with the same link checks as `access_io.Reader`.
     - The unlock names a registration file kept in that root.
     - That file binds both supplement digests and the module and core digests.
   - This avoids loading a production registration that the access rows do not list. If the reviewer prefers the bundle access code with PLAN_SHA, that path needs a READ row.
2. **Log transaction.** The 241 run writes one reserved/closed pair into a dedicated copy of the shared log. After the run, the verified suffix is appended to `T5\cl149_seed2_usability_gate` (WRITE in supplement 02) against the unchanged PC base, one entry per seed. The entry names the purpose and both supplement digests. Before the first read, I read the log's current form (read only).
3. **Anchor sources.**
   - 06: `/home/thsxw/cl812_s06_production_01/real_score_06_01`, read only after the lock JSON exists.
   - 07 and 08: the real scoring roots their signed documents will name.
