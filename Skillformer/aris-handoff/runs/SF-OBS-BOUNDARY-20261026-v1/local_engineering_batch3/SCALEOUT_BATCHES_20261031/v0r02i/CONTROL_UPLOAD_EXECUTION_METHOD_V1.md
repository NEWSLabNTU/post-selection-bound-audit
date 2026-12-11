# V0R02I control-upload execution method

- exact runner command: `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02i control-upload`
- only this runner command may receive `sandbox_permissions=require_escalated` for the server action
- local policy init/open/close/record-result are not elevated
- VPN is checked separately before open using no-argument `rasdial`; no SSH or port 22 is used for that check
- occupancy window: `v0r02g-clock-hold`
- no retry, cleanup, automatic reconnect, threshold relaxation, or hold release
- exact command arguments were recorded before execution
