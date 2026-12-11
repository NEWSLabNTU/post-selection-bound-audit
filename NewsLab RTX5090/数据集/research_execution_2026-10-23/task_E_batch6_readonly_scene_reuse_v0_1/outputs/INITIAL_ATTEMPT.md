# Initial synthetic attempt (retained, not final evidence)

Command: `python -u -B tests/test_readonly_scene_reuse.py` before the fixture-path shortening. Exit code 1. No server/H5/SDK/RPC.

The original synthetic PROJECT was `<package>/outputs/readonly_cases/synthetic_project`. The positive `native_inputs` call failed with `FileNotFoundError: [WinError 3]` on the lexical path containing `isolation/readonly_registered_positive/scenes/index/../../../../runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0006/scenes/recordings/000000`. This was the Windows lexical path-length limit. Production no_link_realpath was not changed. The short-path rerun uses a disclosed workspace PROJECT and compact case directory names.

Later, while creating the hardlink fixture (before native_inputs), the process stopped with the following original exception:

```text
PermissionError: [WinError 5] 拒绝访问。: 'D:\\Codex\\2026-10-23\\task-6\\task_E_batch6_readonly_scene_reuse_v0_1\\outputs\\readonly_cases\\synthetic_project\\runtime\\task_D_train_s02_continuation_v0_27\\train-s02-batch-0006\\scenes\\synthetic_hardlink\\link_origin' -> 'D:\\Codex\\2026-10-23\\task-6\\task_E_batch6_readonly_scene_reuse_v0_1\\outputs\\readonly_cases\\synthetic_project\\runtime\\task_D_train_s02_continuation_v0_27\\train-s02-batch-0006\\scenes\\synthetic_hardlink\\sd_nuplan_v1.1_0000000000000000.pkl'
```

No retry of os.link and no elevation to bypass the denial. Earlier test fixture files remain at the original workspace path. The interrupted attempt did not produce its final JSON; its incomplete cases are not claimed as final coverage. The rerun records the unavailable filesystem hardlink case separately and adds explicitly labelled stat.nlink=2 fault injection through actual native_inputs; that is not an actual hardlink test.
