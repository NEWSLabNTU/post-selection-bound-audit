# v0b01 control-upload execution method

- Fixed command: `python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py v0b01 control-upload`
- The exact runner command alone was launched once with `sandbox_permissions=require_escalated`.
- Runner SHA-256: `a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d`.
- Local start/end: `2026-11-03T14:13:34.228444+08:00` / `2026-11-03T14:16:36.196636+08:00`.
- Server-clock start/end estimated with the fixed measured offset `-242 s`: `2026-11-03T14:09:32.228444+08:00` / `2026-11-03T14:12:34.196636+08:00`. This is a local conversion, not an additional server read.
- Return code: `0`; retry/cleanup/reconnect: none.
- On return, the policy gate was closed before any run evidence was read. Close audit reports no true authorization switches.

