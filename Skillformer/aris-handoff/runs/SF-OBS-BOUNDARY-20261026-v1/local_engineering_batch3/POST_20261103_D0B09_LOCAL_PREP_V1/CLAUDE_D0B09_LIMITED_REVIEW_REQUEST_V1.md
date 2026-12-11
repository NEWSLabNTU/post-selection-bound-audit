# Claude cross-family limited review request：d0b09 剩余 D0 bundle 与 d0b08 non-blocking 落地

请以只读方式复审本地 d0b09 41-parent D0 bundle、执行请求和完全上锁的 init 草案。

- 输入清单：`D0B09_REVIEW_INPUT_MANIFEST_V1.json`
- 输入清单 SHA-256：`fe33638760f649169d6673bcc7b81921be8f278cc6ee93b0f0f4b21d812cc480`

请先逐项核对 manifest 中 28 个原件的 SHA，再给出 `PASS` 或 `BLOCK`，并把 blocking 与 non-blocking 分开。请记录 reviewer 身份、模型家族及会话是否 fresh。

## 审查范围

1. 父日志是否精确来自最新 D0 ledger revision 264 的全部 42 个 `NOT_STARTED`，排除历史首个 D0 `2021.05.14.00.01.18_veh-30` 后保留其余 41 个，按字典序、无重复；城市是否 Boston 15 / Pittsburgh 13 / Singapore 13。
2. `control_upload.sh` 是否为 `807,188 B < 1 MiB`，因此 41 个全部容纳；request spec、canonical spec、plan、123 个上传文件、manifest 和控制脚本是否一致绑定。
3. t8c1102b 时钟是否固定为 `58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4`；时间是否正确：start 14:00、next-mainline 18:50、local basis、cutoff 13:55、expiry 14:50；最后实际启动的 worker 在 3,000 秒本机上限内严格早于 14:45 返回，且整批窗口在时钟 24 小时有效期内。
4. verifier v2 与 static checker 的结果是否支持：最新 revision、字典序、全部 `NOT_STARTED`、历史父日志缺席、worker request/extraction argv/公式/工具 SHA、`CUDA_VISIBLE_DEVICES=` 恰好一次且为空、最长证据路径 232<240、固定 batch_sources 和 expiry 余量。
5. 规划量、估算和固定硬上限是否区分清楚；41-parent grid/provisional、城市分布、脚本大小、读盘粗估和时间算术是否与原件一致。
6. 执行请求与 init draft 是否精确绑定 gate v10、runner v4、driver v13、ledger v2、plan、manifest 和请求 SHA；init schema 是否足以在未来由 gate v10 建立全锁条目；当前未初始化 d0b09、未修改真实 policy 是否明确。
7. d0b08 证据核对的两条 non-blocking 是否在 d0b09 中正确实现而没有放宽门槛：
   - 验收 preparer 的 deferred 列表直接从固定 pre-run ledger revision 264 投影，不从旧基准 plan 继承；
   - 成功收尾顺序固定为验收 PASS → record-result → 确认全锁 → release，登记失败时 hold 不释放。
8. `running=false` 路径是否正确要求五项共存字段全部为 null，且仍要求未来用户确认另一主线、hold、VPN、本机唤醒和安静窗口事实。
9. VPN 方式是否与 d0b08 完全一致且 fail-closed：每个动作 open 前对无参数 `rasdial` 单独提权；仅输出含 `NEWSLAB442` 才继续；失败则等待用户手动连接并明确“继续”；禁止自动重连、凭据、SSH/22 检查；runner 使用独立提权；中途断线不续跑、不补跑、不重试。
10. cutoff 留下 `NOT_STARTED`、`FAILED_PRESERVED`、部分完成、验收和 record-result 规则是否保持既有流程，没有自动重试、清理或门槛放宽。

## 边界

- 这是生成物、non-blocking 落地和执行前绑定的有限核对，不要求重审已通过的 gate、runner、driver、worker 全部代码；若生成物会令真实入口拒绝，仍应 `BLOCK`。
- 允许只读本地原件和重跑两个本地校验器；不得连接服务器、执行 `rasdial`、读取 DB/地图/mini/数值数组/排除文件/另一主线文件、使用 GPU 或修改真实 `execution_policy.json`。
- 当前没有 `scaleout_batch_d0b09` 真实 policy 条目；control-upload、batch-extract、真实数据、K、A4 和训练均未授权。
- 若判 PASS，请明确结论只覆盖 local bundle / pre-execution binding，不是 policy 初始化、服务器动作、数据验收或科学结论。
