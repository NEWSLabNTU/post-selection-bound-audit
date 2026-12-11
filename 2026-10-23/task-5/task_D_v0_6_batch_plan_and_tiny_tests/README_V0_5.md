# Task D v0.5 — 3,500-anchor batch plan and isolated-test gate

This non-production package preserves the fixed recording order, groups ordinary work at complete-recording boundaries around 3,500 anchors, and proves exact identity closure. Production approval remains false.

The two authorized isolated tests remain fail-closed because E v0.8 binds four different one-target anchors instead of D's fixed 42/36-target cohorts. See `outputs/e_v0_8_tiny_mismatch.json`.

Reproduction:

```powershell
python code/build_batch_plan.py --config config/plan_config.json --output-dir outputs
python code/run_comparator_negative_tests.py --manifest "D:/Codex/NewsLab RTX5090/数据集/research_execution_2026-10-23/task_A/outputs/full_v1_0_2_final/train_anchors_stride_02s_cap500.csv.gz" --output-dir tests
```
