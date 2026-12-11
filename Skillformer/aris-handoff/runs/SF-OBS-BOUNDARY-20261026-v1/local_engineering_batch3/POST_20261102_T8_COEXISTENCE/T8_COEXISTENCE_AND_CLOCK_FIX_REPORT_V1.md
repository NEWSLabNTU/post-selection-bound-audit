# T8 共存证据与时钟链 blocking 修复报告 v1

状态：`LOCAL_FIX_COMPLETE / CLAUDE_REREVIEW_PENDING / NO_SERVER / REAL_POLICY_UNCHANGED`。

## 1. Claude review182

回复 SHA-256 已核对为
`1e8f391a8a4ae061c1e16c840ad8c62e5f658607524fde8463fbdecbaa24e08b`。
审查者 Claude Opus 5.5（Anthropic、cross-family），会话不是 fresh；总体 BLOCK，但分链为：

- batch gate v10：PASS；
- 首个 D0 metadata gate v3 / runner v4：PASS；
- clock gate v5 / runner v6 / preparer v3：仅因真实记录路径过长且根目录不存在而 BLOCK。

回复已归档为 trace182。按用户规则，本轮只修时钟链；batch v10 与 metadata v3/v4 字节未改。

## 2. T8 固定证据

只读取了用户指定的另一主线回复文件，没有读取该主线其他文件。目标副本与源文件逐字节
SHA 一致：

- `REPLY_SKILLFORMER_DURING_T8.md`：
  `4dc50e13b6bb3fca2ec121140a76d041a921e1fa1525dc8a7b56efda4321697f`；
- `USER_T8_COEXISTENCE_DECISION.md`：
  `cc26f2b66d0a7343d34a85b10e7d63d5b9ff1f0a4886b90b22477850848c4269`；
- `T8_COEXISTENCE_DECISION_V1.json`：
  `7d2a41b15444397e08a16d88d9bda30cb6cb1ac23eae54bf29536de260e51f67`。

JSON schema 为 `skillformer_cross_mainline_coexistence_decision_v1`，作业名 `T8`，用户原文
与 MD 去掉唯一结尾 LF 后逐字一致，回复 SHA 与副本一致。

## 3. 只修时钟链的新版本

旧 v5/v6/v3 原样保留。新版本：

- `generic_coexistence_evidence_v2.py`：
  `e1b6eb6358cef6c454729be5ad428a4aefb761a000aac4df870ba8ed48e0d215`；
- clock gate v6：
  `4ce42d5132412ef33199a8abf58b622ca69b06d1f62d7ad97a5e4803cd0828eb`；
- clock runner v7：
  `6040f3c119a2f187b6b41ab50823053892c21ec0bf9978106a9e5427a1d6202b`；
- clock preparer v4：
  `38a1415992a4fa4dd28c451a7f45b5d3495df77bb3eb3c0177247d5fb866369c`；
- T8 时钟请求 v2 草案：
  `d61a3dfcc4de67790d8a939f7fe2d603291a089e064060cadf5807e6eea4e245`。

记录根改为已创建的短目录
`aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/CLOCK_GENERIC_V1/`。
gate 在打开前、runner 在 SSH 前均核对 `T8`、用户原文文件 SHA、另一主线回复 SHA，并
重新哈希两个固定文件。running=false 时三项必须全为 null。远端 `date` 动作、超时、
一次性状态、原占用门槛和无重试规则均继承旧链。

真实路径测试 PASS：四项负例均被拒绝，正例到达最终 SSH Popen；最长预计路径 187<240。
测试实例已移至 test-evidence，真实记录根为空。完整记录见
`CLOCK_T8_SHORT_ROOT_TEST_EXECUTION_RECORD_V1.md`。

已 PASS 且未修改的文件重新核对：batch gate v10
`be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b`；metadata gate v3
`487d99f68c9b0f348d88319f71ca7fef5044c4fc9cfeec66179d01d4b09384c5`；metadata runner v4
`48525288dc93d1197ee82c91fb4d88087f280e4bf1c240d3f7b988f4b6409714`。

## 4. 其他本地准备

此前按用户指定的 v2 preparer 已生成 `scaleout_clock_remeasure_20261102a` init，SHA
`34aa90b76065424d8533c394c89df737b3d5ec7f477d2238472901d6341a4c11`；没有初始化真实条目。

D0 当前最新 ledger 仍为 revision104，SHA
`b2f829357c4efc040696f5bc66340317a47fc872fa024a83c99cfb348739a2e7`。排除历史首个 D0 后
取前40个：Boston17、Pittsburgh11、Singapore12、Las Vegas0；258个DB分片、
`9,460,576,256 B`。read/rchar/output硬上限合计分别为
`105,544,679,424 / 281,426,264,064 / 3,191,865,344 B`。清单 JSON/报告 SHA 为
`dc6d1f26…38db6` / `538b6b0a…fcca`。新时钟测出前未生成 bundle。

## 5. 边界

- 真实 policy 始终为 `e6c2f256…a1f3`，没有初始化条目；
- 没有连接服务器、读取真实数据/mini/数组、访问另一主线其他文件或使用 GPU；
- 没有执行服务器动作；新时钟链须 Claude 重审 PASS 后，才能由用户决定后续初始化/执行；
- 若本轮重审仍 BLOCK，按用户止损要求停止并询问用户。
