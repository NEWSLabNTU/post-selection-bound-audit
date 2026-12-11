# Claude cross-family limited review request：d0b08 本地 bundle、VPN 门禁文本与执行前绑定

请以只读方式复审本地 d0b08 40-parent D0 bundle、执行请求、完全上锁的 init 草案，以及用户补全的 VPN 检查规则。

- 输入清单：`D0B08_REVIEW_INPUT_MANIFEST_V1.json`
- 输入清单 SHA-256：`fddbc2ed14028c4c772a4ffacd8a30cf304c8f5aafdde31613d775af469dc757`

请先逐项核对 manifest 中 29 个原件的 SHA，再给出 `PASS` 或 `BLOCK`，并把 blocking 与 non-blocking 分开。请记录 reviewer 身份、模型家族及会话是否 fresh。

## 审查范围

1. 40 个父日志是否精确来自 D0 revision 184 的 `NOT_STARTED`，排除 `2021.05.14.00.01.18_veh-30` 后按字典序取前 40 个、无重复；城市是否为 Pittsburgh 15 / Singapore 25，且与 d0b07 的选择相同。
2. `control_upload.sh` 是否为 801,455 B、小于 runner v4 的 1 MiB 上限；request spec、canonical spec、plan、120 个上传文件、manifest 和控制脚本是否一致绑定。
3. t8c1102b 时钟记录是否固定为 `58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4`；时间计算是否正确：start 12:30、next-mainline 14:30、local basis、cutoff 12:25、expiry 13:20；最后实际启动的 worker 在 3,000 秒本机上限内严格早于 13:15 返回；时钟记录在整批上界内未满 24 小时。
4. verifier v2 与 static checker 是否支持：最新 revision、字典序、全部 `NOT_STARTED`、历史父日志缺席、worker request/extraction argv/公式/工具 SHA、`CUDA_VISIBLE_DEVICES=` 恰好一次且为空、最长证据路径 232<240、固定 batch_sources 和 expiry 余量。
5. 两次 canonical serialization 拒绝是否被如实保留；最终通过版本是否只改变序列化格式而没有改变父日志、工具、时间、门槛或权限。
6. 执行请求与 init draft 是否精确绑定 gate v10、runner v4、driver v13、ledger v2、plan、manifest 和请求 SHA；init schema 是否足以在未来由 gate v10 建立全锁条目；当前真实 policy 尚未出现 d0b08 条目且未被修改是否得到明确披露。
7. T8 已结束时，未来 approval 是否正确要求 `other_mainline_server_action_running_user_confirmed=false` 且五个共存字段全部为 null；请求是否仍要求届时由用户重新确认另一主线、hold、安静窗口、VPN 与本机唤醒事实。
8. 用户 VPN 原文及请求实现是否一致且 fail-closed：
   - control-upload 和 batch-extract 各自在 open 前，对精确的无参数命令 `rasdial` 单独请求 `require_escalated` 并写方法记录；
   - 只有命令成功且输出含 `NEWSLAB442` 才允许 open；
   - 不含该名称或报错时不得 open/启动 runner，须报告用户，并在用户手动连接且明确说“继续”后才重新检查一次；
   - 禁止自动执行 `rasdial NEWSLAB442`、输入凭据或用 SSH/22 端口检查；
   - VPN PASS 后，runner 命令使用另一次独立提权；本地 gate 操作不提权；
   - 运行中断线则保留 hold，不续跑、不补跑、不重跑。
9. 规划量、估算和固定硬上限是否区分清楚；cutoff 留下 `NOT_STARTED`、`FAILED_PRESERVED`、部分完成、验收和 record-result 规则是否保持原合同及既有流程，没有放宽门槛或暗示自动重试。

## 边界

- 这是生成物、VPN 流程和执行前绑定的有限核对，不要求重审已经通过的 gate、runner、driver、worker 全部代码；若生成物会令真实入口拒绝，或 VPN 流程不足以 fail-closed，仍应 `BLOCK`。
- 允许只读本地原件和重跑两个本地校验器；不得连接服务器、执行 `rasdial`、读取 DB/地图/mini/数值数组/排除文件/另一主线文件、使用 GPU 或修改真实 `execution_policy.json`。
- 当前没有 `scaleout_batch_d0b08` 真实 policy 条目；control-upload、batch-extract、真实数据、K、A4 和训练均未授权。
- 若判 PASS，请明确结论只覆盖 local bundle / VPN procedure / pre-execution binding，不是 policy 初始化、服务器动作、数据验收或科学结论。
