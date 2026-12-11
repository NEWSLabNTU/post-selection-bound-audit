# CL807 seed 07 release r2: run log (append-only; times from stat, date or the ssh142 log)

- 12:16:48 plan ACCEPTANCE_PLAN_CL807_S07_PRODUCTION_PREP_r2.md 764e9702d147ccb0a8be9e881fdc48efe5b14f35ed7eb1880a59b87ef6022b11 recorded (PLAN_DIGEST_RECORD_S07_PREP_r2.txt); claims 19/19.
- 12:16:58-12:16:59 Q1 #2273 r1 query 26cb76be -> CL807_S07_MTR_IDENTITY_R2_RAW.txt (reading at 12:17:00, rc 0).
- 12:17:09 B1 build PASS (BUILD_S07_PREP_R2_OUTPUT.txt): MTR same as r1 binding, no end record; release r2 5569ad7d1aa4566a3ee9523fdeface2364fd87c609158d4c559e462e3e174308; PREP_SHA256 6ec5c4fd.
- 12:17:18 B1 rerun refused: STOP r2 folder exists (rc 1).
- 12:17:18 A1 AST PASS 10/10.
- 12:17:32 T1 template PASS 8/8.
- 12:18:19 S1 stub test 8/9: T1 FAIL on the test's own condition (admission ratio None because no timing rows followed the baseline; receipt interval rows 0; r1 semantics). Own test defect: r2b `s07_prep_tools_r2/test_s07_mtr_end_r2b.py` 438c7d4ac4fb61ac0b4543aa9f2216a5e84e3447822e255571bab55a2b565a77 adds a 1 s wait in T1 only, before its first run.
- 12:19:45 S1 r2b stub test PASS 9/9 (TEST_S07_MTR_END_R2B_OUTPUT.txt).
- 12:20:11 D1 diff written (DIFF_S07_PREP_R1_R2.txt 67178f184d5dac78b805f7e1cceb5c82d8a370b732478c58ee5457ab2e855743).
- 12:20:28 df on 142 by sftp: /tmp3 Avail 2569290228 KiB (CL807_S07_PREP_R2_PREUPLOAD_DF_RAW.txt; its ls -ld line is unsupported by sftp, rc 1 after df).
- 12:20:39-12:20:41 U1 upload rc 0 (CL807_S07_PREP_R2_UPLOAD_RAW.txt), mkdir of the new r2 folder succeeded.
- 12:20:53-12:21:20 P1 plan check #2275 rc 0: 12 digests OK, NON_FORWARD_PLAN_PASS (6 read paths, as r1), writes inside env [], nothing changed in cl807 outside s08_gates_r1 and plan_check_env; nas_reads equal r1's.
- 12:24:28 plan-check comparison with r1 (shell cmp of four result lines) -> CMP_S07_PLAN_CHECK_R1_R2.txt 2595c301e658fe290d1736aaa6dbd5982bf87238ec4016653dd08054f20b742a: read trace, plan event, writes-inside-env and plan-pass lines identical to r1's.
- 12:32:36 report draft 1 REPORT_CL807_S07_RELEASE_R2_MTR_END_20261207.md refused by the v6 gate (one flag: SUPERSEDED-OK line, 'only' before the semicolon untagged); filled draft kept as records/REPORT_S07_RELEASE_R2_DRAFT01_GATE_REFUSED.md d3f171929f854cbec5c07bd3403055877cfc385952c39d0b1f33787a1896e5e4, receipt CLAIMS_REPORT_CL807_S07_RELEASE_R2_MTR_END_20261207.txt. 12:33:51 corrected report PASS, sha after fill 4f78d4236349ea755379952b9a6e8eb79c5aa074b01a9496d341fe170bba6790, receipt CLAIMS_REPORT_CL807_S07_RELEASE_R2_MTR_END_20261207_2.txt. Nothing sent to 142.
