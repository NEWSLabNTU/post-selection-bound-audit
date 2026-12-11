# 读取二动作一重启：工程验收报告 V1

## 结论

- 结论：`PASS`。
- 动作：`k_read2_fv2bu` / upload，仅执行一次；未重试、未清理、未自动重连。
- 远端结果：`UPLOAD_VERIFIED`。
- `356/356` 个计划文件均被回读核对；文件名集合和 SHA-256 与 `upload_plan.json` 完全一致，缺失、额外和哈希不符均为 `0`。
- `stderr.bin` 为 `0 B`；runner return code 为 `0`。
- gate 已执行 `record-result PASS`；真实 policy 已重新全锁。
- `read2-final-20261105-hold` 保持 `ACTIVE_NOT_RELEASED`；读取动作未 init、未 open、未运行。

## 固定绑定

- 执行请求 SHA-256：`f94d5974ce45a1b41a0cc9385d937bdd3641e1783b39d7b5a6b97061663be15e`
- upload plan SHA-256：`420585afe839d31d891f7cc8dc9bb7a9caa74a77a68c45d23ae45e90c337ef68`
- runner SHA-256：`588b7d05bab9fe7896a1c8df8fb732ab0ea75439836e5f2ea6dc2b351e3646d8`
- fresh Codex limited review SHA-256：`6fa503b276e685a480e7ab2331898a301495a34aebea685bb3238ccc1c055aa3`；身份为 OpenAI / Codex GPT-6 family / fresh / same-family provisional，结论 `PASS`、0 blocking。
- 底层精确 catalog/tool fresh Opus 5.5 cross-family review SHA-256：`b25833636f796878089eb7a94bc7b8540d8ab0cd85bb83170e81c80a661f07be`。
- 用户批准记录 SHA-256：`280bca1a19f3d39d99b9adf0f9bab2b463aacabee215f6c1347a4935219ff2eb`。

## 时间与门禁

- 本地 runner：`2026-11-05T22:40:28.248539+08:00` 至 `2026-11-05T22:41:00.212504+08:00`。
- 服务器脚本记录：`2026-11-05T22:37:51.142420+08:00` 至 `2026-11-05T22:38:21.334182+08:00`。
- 两次远端门禁样本均为 hard/conservative PASS：
  - load1 `6.11`，MemAvailable `49,680,120 KiB`，I/O PSI some/full avg60 `0.01/0.00`；
  - load1 `5.55`，MemAvailable `49,212,032 KiB`，I/O PSI some/full avg60 `0.06/0.06`。
- 此动作只上传本线控制/回执材料；没有运行读取二 reader、没有读取数值数组、没有使用 GPU。

## 证据

- runner summary SHA-256：`2e2538c9ffab24b30ff628e015cad0266372806f6f27ef84bd9ef70bc96e0d72`
- stdout：`40,454 B`，SHA-256 `87ba2f5cd6306d07977096899fc400ceded48f2b5f2f72534bdda9b531bd803d`
- stderr：`0 B`，SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- runner 自写 METHOD SHA-256：`ac5ac106728ed840d2fa56cb8e96786f8f55d7a7eee9d5255bef54484492f237`
- 外层执行方式记录 SHA-256：`4ab339df09d31819ee1669a911fbade4b8a6f44fc30998de7e8e12872cf59838`
- close audit SHA-256：`8db53c725569663cc23be7e0392b36f90be0b4b3a0089f57db7d86dd1529d4bd`
- record-result audit SHA-256：`0be468a38d9e70ed366c785077ec55068e029fc845b90180fff815d2698349ee`
- 最终真实 policy SHA-256：`9817539362d9d2713c7d98196f68910bd75df19ea76f14756e045ce681269a64`

## Policy 最终状态

- `k_read2_fv2bu.status = PASS`
- `attempts_started = 1`
- `execution_forbidden = true`
- `active_action = null`
- `active_approval = null`
- `server_connection_authorized = false`
- `server_write_authorized = false`
- `real_data_read_authorized = false`
- `numeric_array_read_authorized = false`
- `exclusion_file_read_authorized = false`
- `runner_action_execution_authorized = false`

本报告只支持动作一上传的工程结论，不是读取二结果、科学结论、K 冻结、A4 或训练授权。
