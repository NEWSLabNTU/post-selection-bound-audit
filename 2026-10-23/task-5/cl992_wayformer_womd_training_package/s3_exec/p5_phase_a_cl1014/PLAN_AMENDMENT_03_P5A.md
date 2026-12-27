# Plan amendment 03, CL1014 phase A: row Q2 (scan builder r3), per supplement CL1014-03

Amends `ACCEPTANCE_PLAN_P5A.md` (44723cb6...) after amendments 01 (9bc7b87c...) and 02 (e6f158b4...). Earlier rows unchanged.

Builder `scripts/p5code_r3/build_eval_wf_r3.py` = r2 plus a scan pass. The scan pass sends every window through clearing, the P2 check and the native transform, and stores nothing. It lists each window that raises (key, exception type, message, last frame and deepest frame inside the UniTraj copy) or that does not give its one ego centre with the bound capacities. If any window is listed, it prints `STOPPED`, exits 4 and does not create the target folder. Otherwise it creates the folder and builds as r2 does. Generator `scripts/make_builder_r3.py`.

| Row | Property (supplement CL1014-03 Q2) | Check script | Expected value and its origin | Must pass | Single-field violation, must fail |
|---|---|---|---|---|---|
| Q2 | Phase B goes through all windows, lists every raising key with type, message and location, writes no evaluation cache, stops | `p5code_r3/scan_check.py` on the run's console and target | on the 472-row r2 list: listed keys = {`d4bb633f88acba2e`} (raised in r2 #6838 and in all three forms in #6839), `STOPPED` line, target folder absent | S1: r3 on the 472-row list. S2: r3 on the 471-row list builds; P3 readback passes, and its digests equal R1x (471 records) | V8: copy of r3 with the stop after listing removed, on the 472-row list: the target exists, so `scan_check` refuses |

Observed values of the row: the listed keys and whether the target folder exists after S1 (supplement CL1014-03 section 3).
