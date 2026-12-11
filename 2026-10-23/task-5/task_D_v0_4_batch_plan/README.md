# Task D v0.4 — machine plan and isolated-test gate

This package is deliberately non-production. It binds the frozen 2-second Task A manifest, resolves real cities, fixes the recording-level dispatch order, proves identity-set closure, and prepares two tiny isolated test cohorts.

It does **not** authorize or start the first production batch, a full conversion, H5 production, or training. It does not touch the production ledger, the retained 765,952-byte failed-smoke residual, or the running production scheduler.

The two real isolated tests remain fail-closed until new Task C and Task E HANDOFF files publish the required batch-entry and real `load_data` checker interfaces. The current status is recorded in `outputs/REAL_TINY_TEST_STATUS.json`.

Reproduction commands from this package root:

```powershell
python code/build_batch_plan.py --config config/plan_config.json --output-dir outputs
python code/run_comparator_negative_tests.py --manifest "D:/Codex/NewsLab RTX5090/数据集/research_execution_2026-10-23/task_A/outputs/full_v1_0_2_final/train_anchors_stride_02s_cap500.csv.gz" --output-dir tests
```

The comparator exits nonzero for a mismatch. `tests/comparator_negative_test.json` is PASS only when the intentionally missing-one and duplicate-one fixtures are both detected as failures.
