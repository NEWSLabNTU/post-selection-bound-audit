# Read2 upload retry2 policy init command (not authorized)

Fixed request SHA: `f94d5974ce45a1b41a0cc9385d937bdd3641e1783b39d7b5a6b97061663be15e`.

Only after an explicit final approval of this exact retry request may the following local policy command be used once:

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261103_K_READ2_EXEC_PREP_V1\k_read2_gate_v1.py' init --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --before-sha256 55e6644a4fe5bda18a18478b3fb87f7739ec38189ca0335c24500b36e8f52058 --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261105_READ2_UPLOAD_RETRY_PREP_V6\READ2_FULL_BUNDLE_RETRY2\upload_plan.json' --plan-sha256 420585afe839d31d891f7cc8dc9bb7a9caa74a77a68c45d23ae45e90c337ef68 --audit 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261105_READ2_UPLOAD_RETRY_PREP_V6\UPLOAD_RETRY_EXECUTION_ATTEMPT1\UPLOAD_RETRY_INIT_AUDIT_V1.json' --request 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261105_READ2_UPLOAD_RETRY_PREP_V6\READ2_UPLOAD_RETRY_EXECUTION_REQUEST_V1.md' --request-sha256 f94d5974ce45a1b41a0cc9385d937bdd3641e1783b39d7b5a6b97061663be15e
```

Any policy/request/plan mismatch or pre-existing audit path must stop without changing the command or retrying.
