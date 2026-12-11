# CL1001 executor progress note (not a delivery), 2026-12-07 10:50

- Step 0.1: CLAIMS beside the dispatch ends RESULT: PASS and records 9149c921… = digest of the received file.
- Step 1 on 142 (#2260, 10:35-10:37, records/STEP1_142_RAW.txt): all 16 + 16 DELIVERY artefacts OK for 07 and 08; ledger bytes 07 formal 19,400,234,596 / certificate 19,454,556,295; 08 formal 19,400,234,599 / certificate 19,454,572,682; 5,833 files each. 07 production_RANK 571de258…, production_B10 afee3d23… exist (05:48 / 05:33); 08 receipts absent (08 GPU chain started 10:23).
- Step 1 on 241: not reachable. #6227 (10:35) and #6228 (10:47) timed out; every 241 call since #6216 (04:26) failed, last success #6215 (03:51). Ping to 241 and 243 fails; route stops after 140.112.28.133. 142 fine. No VPN action taken (no authorization for NEWSLAB442).
- P1: bundle sources located on the PC, 34/34 digests equal the 06 manifest + score_mask_01 (records/LOCATE_BUNDLE_SOURCES_OUTPUT.txt); two generated members rebuilt byte-equal (log entry number 46). Bundles built (build_seed_bundle_r2.py; r1 failed on my own member-count assertion, 32 not 33): 07 changes 7 files, 08 6 files. P1-static check PASS for both, FAIL-1/FAIL-2 caught.
- P6: delta_wf_lock.py + test PASS, 8/8 must-fail variants caught (records/P6_TEST_01_OUTPUT.txt).
- Plan part A 3dd46740… recorded 10:47:08 before the first P1/P6 check run.
- Prepared, not run: relay_seed.py, p4_fixture.py.
- Open judgements to report: S03_INPUTS.json formal_sha256 field (06) kept, consumed by no module; run_cl807.py (06 runner) kept unchanged; 06 four-window paired fixture files kept; verify_pair wrong-seed value 20261007→20261006 in the 07 bundle; relay by direct ssh tar pipe as in dec05_relay.py (supplement 09), not relay_ledgers.py through the wrappers.
