# Read2 upload policy init command（未批准、不得执行）

固定request SHA：`88e66f719caad6476a522fa350698b56781019501316f50d397414c3de7e5566`。

只有用户单独批准upload服务器动作后，才可在再次核对真实policy before SHA后执行：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261103_K_READ2_EXEC_PREP_V1\k_read2_gate_v1.py' init --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --before-sha256 a80cdc00fc8bde2d087c764640d7a2aef8c87830b1fdc3b75bb1ae9c2721cebf --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261105_READ2_CATALOG_FINAL_V3\READ2_FULL_BUNDLE_CANDIDATE_V3_ATTEMPT2\upload_plan.json' --plan-sha256 aa317124077f87ca9d4ac9d1277ba557ee0783170e8b067ea50dd945c7729ecb --audit 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261105_READ2_FINAL_EXECUTION_PREP_V5\UPLOAD_EXECUTION_ATTEMPT1\UPLOAD_INIT_AUDIT_V1.json' --request 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261105_READ2_FINAL_EXECUTION_PREP_V5\K_READ2_FINAL_EXECUTION_REQUEST_V3.md' --request-sha256 88e66f719caad6476a522fa350698b56781019501316f50d397414c3de7e5566
```

如果真实policy SHA已变化、audit路径已存在、plan/request任一SHA不符，必须停止，不得修改命令绕过。

read条目不得预先init；必须等upload正式登记PASS后，用当时新的policy SHA另行生成和批准。
