# Plan amendment 02, CL1014 phase A: rehearsal population r2x (471 scenes)

Amends `ACCEPTANCE_PLAN_P5A.md` (44723cb6...) after amendment 01 (9bc7b87c...). Builder, checks and violation cases are unchanged.

## What happened (rehearsal r2, 241 call #6838, 20:41:44-20:42:16)

- R1 (472 scenes) refused at scene 115, `d4bb633f88acba2e`: `native preprocessing raised ... IndexError index 0 is out of bounds for axis 0 with size 0`. Its partial output holds 114 records. P3_R1 therefore refused (key set 114 vs 472), as planned for an incomplete build.
- Diagnostic #6839 (`scripts/diag_scene_241.sh` 01e5e1d7...): the native transform raises the same IndexError in three forms: future cleared with only_train_on_ego true; uncleared with only_train_on_ego true; uncleared in the training branch. The error is at `get_map_data` → `find_true_segments` (common_utils.py line 197). Clearing and the evaluation branch do not cause it.
- The training writer wraps preprocess, process and postprocess in `try/except` and skips a raising scene (base_dataset.py lines 124-134). The 142 DONE.json of training-00008 records `preprocess_skipped 1`.

## Change

The rehearsal population r2x is the 472-row list without `d4bb633f88acba2e` (471 rows, 7fd85186...), built by the unchanged r2 builder into `cases_r2/R1x/out`, followed by P3 readback and the same-host determinism comparison against R1s. The builder still refuses a raising scene. For phase B, whether an evaluation window that the native transform cannot process may leave the set is a P1 question for the coordinator; this amendment does not answer it.
