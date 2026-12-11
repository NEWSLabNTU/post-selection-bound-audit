# v0b06 control-upload execution method

- Exact runner argv: `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v5.py v0b06 control-upload`
- Host network permission is requested only for this exact runner command.
- After the runner returns or permission is refused, the gate is closed before any execution evidence is read.
- No retry, cleanup, automatic reconnect, or threshold relaxation is permitted.
