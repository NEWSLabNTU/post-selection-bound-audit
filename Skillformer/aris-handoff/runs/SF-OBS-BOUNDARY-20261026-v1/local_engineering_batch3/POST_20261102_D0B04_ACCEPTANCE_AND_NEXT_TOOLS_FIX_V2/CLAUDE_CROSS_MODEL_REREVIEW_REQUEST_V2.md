# Claude cross-model 复审请求：d0b04 后续工具最小修复 v2

合同：`SF-OBS-BOUNDARY-20261026-v1`  
请求者/实现者：Codex  
期望审查者：Claude（请记录具体模型、Anthropic/Claude 家族、相对 Codex 为 cross-family，以及会话是否 fresh）

## 1. 前置结论

上一轮 Claude 工具复审判定 BLOCK，回复 SHA-256：
`d6fb8b2f805777d63c6dde4695b599bc6d5d7249eab2ca8e49e05351358140f6`。

d0b04 验收另行 PASS，回复 SHA-256：
`2f30467f905c143da8f0a969e2e88a659659ddf554917d320eeb26e3da31b609`。

用户只批准一轮最小修复；本轮复审若仍有 blocking，工作必须停止并回问用户，不得自动进入下一轮。

## 2. 复审输入

- 实现与测试报告：`LOCAL_IMPLEMENTATION_AND_TEST_REPORT_V2.md`  
  SHA-256：`14869d33cce534ff1f15f396b3a51ada68346a6c29ee8c54e27f8ee3c8ced98a`
- 输入 manifest：`REVIEW_INPUT_MANIFEST_V2.json`  
  SHA-256：`0d387214e77761bbcbfdfa95852ead083c6c58dd2e3fed866dfcab8a53f704f3`
- 版本 diff：manifest 中 `DIFFS/` 下的七份完整 diff。

请先逐项核对 manifest 中所有相关文件的 SHA，再审代码和证据。旧版本与历史失败尝试均须保留，不应因失败尝试存在而判定当前版本失败。

## 3. 必审 blocking 修复

### B1：preparer 上限

确认新版 preparer 确实把继承的上传脚本上限提高到 1 MiB，且只改该上限；用账本 revision 48 的真实下一批 14 个父日志，测试是否真实经过 preparer → gate v9 → runner v4 → SSH `Popen` 边界；确认超过 1 MiB 的负例拒绝。

### B2：bundle 核对器

逐项确认上一回复表格中的每个漏检项已关闭：

- request：hard load、disk reserve、额外字段、stat/map SHA、deadline；
- plan：hard load、disk reserve；
- 固定远端 worker request 路径；
- control policy 的额外授权；
- extraction request 的额外字段；
- 空 upload list；
- 固定账本必须是当前最新 revision；
- 时钟有效期必须按当前真实时间判断；
- upload list、manifest、脚本内嵌字节、大小及确定性 builder 重建结果一致。

请特别核对报告已更正旧版第 5 节的不实表述；不要把“本地可复现检查”扩大解释为已执行服务器文件身份、DB 或地图检查。

### B3：A 验收器

确认回执工具仅接受固定 v3/v4 SHA，且等于 worker request 实际绑定；timeline 仅接受四个固定 SHA；账本、control-upload、plan/clock、runtime/handshake、门禁、资源、inputs-only、无 targets、网格等式和既定时间戳披露形成完整证据链。

请核对假工具、timeline 不匹配、账本转换缺失、worker 结果/回执不一致四类负例，并只读复现 calib08 完整链。不得打开 `.npy` 或其他数值数组。

## 4. 同轮改动复审

- 历史首个 D0 元数据回执的四项门槛是否保持不变，只改成最长 1,800 秒等待/重采样；始终超限时是否在首次写入和工具主体前有界失败。
- 时钟 instance 是否把后缀限制为 1–9 字符、最终 entry 最长 34 字符；9 字符正例和 10 字符负例是否成立。
- 报告对旧版第 5、7 节的更正是否与代码一致。

## 5. 审查边界

只做本地只读复审和本地合成测试：

- 不连接服务器，不打开网络；
- 不读取 DB、地图、mini、数值数组或另一主线文件；
- 不使用 GPU；
- 不修改真实 `execution_policy.json`；
- 不初始化任何新真实 policy 条目；
- 不执行下一批、时钟重测、A 批次或首个 D0 元数据动作。

若需要运行测试，请把临时文件放在唯一临时目录并保留/说明实际命令、解释器、写入范围和清理情况。不得用替身 preparer、gate、runner 或 driver 冒充被测链；SSH `Popen` 边界可以替换，且必须明确披露。

## 6. 回复格式

请给出唯一总判定 `VERDICT: PASS` 或 `VERDICT: BLOCK`，列出 blocking 与 non-blocking，逐项回答 B1/B2/B3 和第 4 节；记录审查者身份、家族、会话 freshness、实际运行内容、读取/写入范围及证据边界。

这个复审只判断本地工具工程状态，不是服务器授权，不是科学结论，也不解锁下一批、A、K、A4 或训练。
