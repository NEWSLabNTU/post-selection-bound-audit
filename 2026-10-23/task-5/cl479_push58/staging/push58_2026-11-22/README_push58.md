# Push 58 (2026-11-22, UTC+08:00)

What this push fixes in time:

1. **The third WOMD seed in the CL308 noise controls (plan A) and its documented deviation.** This push precedes any positive (noise-injected) prediction for seed 20261008. All wave-1 predictions for seeds 20261006 and 20261007 are complete and sealed, and the wave-1 final report is included. No WOMD evaluation truth has been read.
   - Rulings of 2026-11-21 16:12 (`cl462_.../RULINGS_2026-11-21_1612_...`): wave 2 only appends seed 20261008 to the seed tables, and the predictions of the first two seeds are kept. This is a deviation from the CL308 specification line that requires a new producer version to redo all partitions. It is disclosed here and will be disclosed in the paper.
   - Supplement 05 of the reader (`cl472_.../PROMPT_CL436_SUPPLEMENT_05.md`) widened the allowed difference between the two waves to three files: `cl308_common.py`, `cl308_config.json` and `sandbox.sh`, each changed only by appending seed 20261008.
   - The wave-2 run plan (`wave2_plan/WAVE2_RUN_PLAN.md`) and the diffs of the three files.
   - Rulings of 2026-11-22 01:00 (`cl477_.../RULINGS_2026-11-22_0100_cl308_wave2.md`):
     - the pin `config` field is compared per wave against that wave's own file;
     - `stage.sh` may only be one of two known versions, which differ in process priority only;
     - seed 20261008 binds the wave-2 ROSTER receipt, so its ledger checks enter the bound chain.
   - The wave-2 deviation record (`DEVIATION_WAVE2.md`), deployment manifest and wave-1 archive record.
   - Gate records and dispatches for the reader supplements 05–07.

   The noise streams depend on (root seed, experiment, amplitude, window) only, not on the model seed. Numerics, rules and gate criteria are unchanged.
2. **Freeze record of the blind full-development final fit, code v5** (`cl468_.../GATE_CL449_V5_CODE_FREEZE.md`). This precedes any real launch of the fit.
3. **Wayformer training settings** (rulings of 2026-11-21 17:38 and 20:26):
   - fp32;
   - three seeds trained on the A100 host;
   - restart from step 0 on interruption.

   This precedes any finished Wayformer checkpoint.
4. **The reduced scope of CL286 revision 07** (one final rehearsal run), before its final report.
5. **CL474, a post-hoc descriptive analysis on the nuPlan development set**: projection versus gain under deletion actions and six-mode minimum error. Included are its dispatch with the readings written in advance and supplements 01–03, all before any of its statistics have been computed. It is a development-set description and does not enter the main results.

Nothing in this push contains data, predictions, labels or truth. All files are text records.
