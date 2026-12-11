# V0R02B control-upload execution method

Exact approved command:

`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02b control-upload`

- Only this runner command receives host network permission.
- Gate init/open/close/record-result are local and receive no host network permission.
- Invocation limit: once.
- No retry, cleanup, automatic reconnect, or threshold relaxation.
- Runner return or permission denial is followed by gate close before evidence inspection.
- Actual invocation: exactly once.
- Local interval: `2026-11-04T15:24:28.335220+08:00` to `2026-11-04T15:54:29.402716+08:00`.
- Return code: 1 after the fixed 1,800-second resource-gate wait; no retry was performed.
- The gate was closed successfully before evidence was read.
