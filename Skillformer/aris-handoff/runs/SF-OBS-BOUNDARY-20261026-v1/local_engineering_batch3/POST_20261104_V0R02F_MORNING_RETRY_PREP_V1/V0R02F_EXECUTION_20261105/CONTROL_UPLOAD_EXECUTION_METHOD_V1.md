# v0r02f control-upload execution method

- Prepared at: `2026-11-05T08:25:26.8595707+08:00`
- Executable: `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`
- Argument 1: `-I`
- Argument 2: `-B`
- Script: `D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py`
- Script SHA-256: `d505de405fc16f45222d9913ce4f8169848ac03a0713a303c5cacb45db9e7c58`
- Argument after script: `v0r02f`
- Final argument: `control-upload`
- Shell command: `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02f control-upload`
- Escalation: request `require_escalated` only for this exact runner command.
- Attempt limit: one; no retry, cleanup, threshold relaxation, or automatic reconnection.
- Close rule: as soon as the runner returns or escalation is denied, close the policy gate before reading run evidence.
- Host escalation result: approved; runner started once.
- Local start: `2026-11-05T08:25:49.193920+08:00`.
- Local finish: `2026-11-05T08:25:50.178426+08:00`.
- Runner return code: `1`.
- Evidence outcome return code: `255`; stderr was `Connection closed by 10.4.42.243 port 22`.
- Close completed before evidence inspection; resulting policy SHA-256: `d4f976a9bceada3777b4a14e7c1bf16999a2db993b60485e5d8008cabfc7e3ec`.
