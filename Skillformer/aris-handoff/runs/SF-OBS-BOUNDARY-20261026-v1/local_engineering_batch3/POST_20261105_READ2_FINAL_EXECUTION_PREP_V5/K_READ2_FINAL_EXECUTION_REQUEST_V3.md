# 读取二最终执行请求 V3（精确本地准备，服务器动作未批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`。

状态：`FRESH_CROSS_FAMILY_REVIEW_PASS / LOCAL_PREPARED / SERVER_NOT_AUTHORIZED`。

本文件不授权服务器连接、上传、真实数组/排除文件读取、policy 写入、K 冻结、A4、GPU 或训练。upload 和 read 必须分别取得用户批准；read 只有在 upload 工程验收并正式登记 PASS 后才能批准和打开。

## 1. 固定输入与复审

- 完整 catalog：`READ2_COMPLETE_CATALOG_V3.json`，SHA `4a3c9b2dc80f0509cb0e3ea9352681529502cd4644e6393d101b083e22029154`；D0/V0/A=`174/133/45`，共352父日志。
- upload plan：SHA `aa317124077f87ca9d4ac9d1277ba557ee0783170e8b067ea50dd945c7729ecb`，entry `k_read2_fv2u`。
- read plan：SHA `1e5830debb4c22eeecaaf8de37d3851b2ffa362ea3d8df0923808ae99e3f5082`，entry `k_read2_fv2r`。
- worker spec：SHA `d81c97e311d600d194ac31627a0c621e7168c6e177d43ac92a0f6e9ec2007620`。
- 预算：reader 1,800秒；payload上界1,623,434B，小于固定2MiB上限；未拆包、未放宽。
- 工具链：读取二V1固定工具；原代码复审 SHA `26b64bebc1ce230d83879e36e25487e38834faaeb3c18b48fab7920cbd983419`。
- 最终精确包 fresh cross-family复审：Anthropic `claude-opus-5-5`，fresh single-turn，PASS、scope complete、0 blocking；回复 SHA `b25833636f796878089eb7a94bc7b8540d8ab0cd85bb83170e81c80a661f07be`。
- 复审只关闭工程证据门禁，不授权本请求的任何服务器动作。

## 2. 执行前本地证据

- 真实policy当前固定SHA：`a80cdc00fc8bde2d087c764640d7a2aef8c87830b1fdc3b75bb1ae9c2721cebf`；读取二候选entry尚未初始化。
- 时钟记录：`CLOCK_GENERIC_V1/scaleout_clock_remeasure_v0r02g/CLOCK_MEASURE_ATTEMPT1/clock_measurement.json`，SHA `6318b7466361552f9e0533c354f2abc71bddf859e25ed5c4e2f0d89eede6dccf`；本地测量时刻 `2026-11-05T19:03:51+08:00`，offset `-159s`，RTT `0.891s`，到 `2026-11-06T19:03:51+08:00` 前满足24小时门禁。
- 352份回执的本地路径证书：`RECEIPT_OUTPUT_PATH_CERTIFICATE_V1.json`，SHA `2f290ba55d069cce01c13c4aad7a778778cca02956f2b763e977de4cd902eb38`；全部 `role_output_dir` 在本线 WORK 下，不进入 `runtime`/`data/h5`，后缀匹配 `formal_output/<role>`，没有打开数值数组。
- V3 catalog生成器存在已登记non-blocking：检查了错误键 `active_attempt_id`。本精确catalog不再重跑该生成器；最终三份账本实际均为 `active_attempt=null`，并已由compact certificate独立检查。若未来重新生成catalog，必须先出新版本修复并复审。

## 3. 建议运行窗口（须用户在最终批准中确认）

- occupancy window建议：`read2-final-20261105-hold`。
- local expiry建议：`2026-11-06T01:00:00+08:00`。
- 根据固定offset `-159s`，server expiry应为 `2026-11-06T00:57:21+08:00`。
- 建议用户确认另一主线至少180分钟内没有新的preflight/launch；gate的最低要求是60分钟，read runner的最坏授权窗口要求至少66分钟。
- 用户必须明确确认：VPN已连接、本机保持唤醒、hold由用户担保且未释放、D0含历史首个与全部V0已接受且当前45个A均已枚举、K主线mutex已释放。
- `running=false`时五项共存字段全部为null；若批准时事实改变，必须按真实情况重新填写并重新核对。

## 4. 动作一：upload（需单独批准）

精确runner命令，仅这一条命令申请 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261103_K_READ2_EXEC_PREP_V1\k_read2_runner_v1.py' --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261105_READ2_CATALOG_FINAL_V3\READ2_FULL_BUNDLE_CANDIDATE_V3_ATTEMPT2\upload_plan.json' --plan-sha256 aa317124077f87ca9d4ac9d1277ba557ee0783170e8b067ea50dd945c7729ecb
```

流程：全锁init `k_read2_fv2u` → VPN检查 → open → runner一次 → runner返回后先close → 工程验收 → `record-result PASS`。失败、超限、超时、断线或状态不明：停止、保留hold、不重试、不清理、不重连。

## 5. 动作二：read（upload PASS后另批）

精确runner命令，仅这一条命令申请 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261103_K_READ2_EXEC_PREP_V1\k_read2_runner_v1.py' --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261105_READ2_CATALOG_FINAL_V3\READ2_FULL_BUNDLE_CANDIDATE_V3_ATTEMPT2\read_plan.json' --plan-sha256 1e5830debb4c22eeecaaf8de37d3851b2ffa362ea3d8df0923808ae99e3f5082
```

read只按固定白名单读取D0/V0身份数组与排除文件、A排除文件，以及读取一已存固定D2 JSON；不重开DB，不读B、地图、feature/target/pose/agent数组、`data/h5`、`runtime`或另一主线路径，不用GPU。

流程：确认同root upload已正式PASS → 全锁init `k_read2_fv2r` → VPN检查 → open → runner一次 → runner返回后先close → 完整本地比较 → record-result。任一异常按失败关闭，不重试、不清理、不重连。

## 6. 终态

即使比较结果完全MATCH，终态也只能是 `COMPARISON_REQUIRES_USER`。用户解释和明确决定前，不冻结K、不启动A4或训练。
