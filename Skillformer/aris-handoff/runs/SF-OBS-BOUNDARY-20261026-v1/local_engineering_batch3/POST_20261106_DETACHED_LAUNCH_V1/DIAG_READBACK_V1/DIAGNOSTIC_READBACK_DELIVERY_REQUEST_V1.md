# 诊断 raw v2 只读回读草案 · Claude 复审请求 V1

本次只准备单次回读草案。真实启动登记为 `LAUNCHED`，终态待获批回读确认。依据为 v11 兼容复审 PASS（`CLAUDE_PIDFD_COMPAT_REVIEW_V1.md`，`54004391f30601603c2b153ad339a99c7f8ca421dbe4fe8ed19ec080eaf5b640`）和 R1 PASS（`CLAUDE_DETACHED_R1_AND_DRAFTS_REVIEW_V1.md`，`f0751b9804f1e2eac3f029c152a801f9ba3cc7f1083568834e2e04bf72147ce5`）。

| 文件 | SHA-256 |
|---|---|
| `DIAGNOSTIC_READBACK_PLAN_DRAFT_V1.json` | `45f433271ebc087c93c209ee22d7acce2bbd2e5f0d55e88bef71bd159367fc8e` |
| `DIAGNOSTIC_READBACK_APPROVAL_REQUEST_DRAFT_V1.md` | `bea34cb0e84cbe535a077284d1ffc34139ac1fd438a855474e6566b9ea7308c2` |
| `../DETACHED_PIDFD_EXECUTION_V1/LAUNCH/ACCEPTANCE_V1.json` | `4cb91fee703263afed776995c3fb454ae701fd3c36afb382b655c6a768de589e` |
| `../test-evidence/DR_1794017842642852200/SUMMARY.json` | `0479d11dc4fca686a7694187300a398b1b5daa1eece65035b0e509cda3444ef1` |

请核对新条目 `a4_raw_diag_readback_20261107_v1` 只绑定已锁定的 `a4_raw_diag_task_20261106_v2` ATTEMPT1。runner 从目标的 SHA 固定训练请求取 `diagnostic_observation=true`，因此无需在 plan 增加字段。目标 plan SHA 为 `dc1b9a452ecc807231360fb575d09facc6a0d8512330a10e2d86d9db3c505dc9`，已登记的 launch SHA 为 `44c4bc2cd5cd98f057289f7cfc972392f45aaecbf439aa6483a7bf582c4b5534`。请确认批准原文同时包含同账号 environ 范围和 R1 两文件范围。限额为 68 MiB 总回传，R1 原字节上限分别为 2 MiB 和 1 MiB，`last_validation_state.pt` 不在白名单。

`../test_a4_diag_readback_draft_v1.py` 将实际草案仅在测试副本切换 status，用真实 v11 gate/runner 到 SSH Popen。实际 policy 字节副本上的未决回执保留占用，错误 launch SHA 被拒绝。认证终态用另一份明确绑定合成 launch SHA 的副本测试，两个 R1 文件按原字节和 SHA 保存，目标占用仅在 record-result 后经 reconcile 释放。额外注入 `last_validation_state.pt` 的回执被拒绝。全程合成回执，没有服务器读取。真实 policy SHA 为 `780f6100b320ed62858ec05b5e793cb1984082490ec5962915c3d1cfd4d1ceb2`，测试前后相同。目标占用及 `read2-final-20261105-hold` 保持有效。

请记录 PASS 或 BLOCK、blocking 和 non-blocking、审查者身份、模型家族及会话是否 fresh。复审完成后，真实回读仍需用户独立批准。
