# 读取二动作二 policy init 命令（未授权）

固定执行请求 SHA-256：`3fbd84111ab674c015f19cb3ee161c71bc942151c8e846c0de01ba19d80fcfc1`。

只有用户明确批准该请求、重新确认请求第4节全部运行事实后，才允许执行一次下面的本地policy命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261103_K_READ2_EXEC_PREP_V1\k_read2_gate_v1.py' init --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --before-sha256 9817539362d9d2713c7d98196f68910bd75df19ea76f14756e045ce681269a64 --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261105_READ2_UPLOAD_RETRY_PREP_V6\READ2_FULL_BUNDLE_RETRY2\read_plan.json' --plan-sha256 87287a8177431394988ec85d727d2169b6fe966b879be214f36d8e0cc68bd68b --audit 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261105_READ2_UPLOAD_RETRY_PREP_V6\READ_EXECUTION_ATTEMPT1\READ_INIT_AUDIT_V1.json' --request 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261105_READ2_UPLOAD_RETRY_PREP_V6\READ2_READ_EXECUTION_REQUEST_V1.md' --request-sha256 3fbd84111ab674c015f19cb3ee161c71bc942151c8e846c0de01ba19d80fcfc1
```

任一policy/request/plan SHA不符、audit路径已存在或upload条目未正式PASS，必须停止；不得改命令绕过、重试或清理。
