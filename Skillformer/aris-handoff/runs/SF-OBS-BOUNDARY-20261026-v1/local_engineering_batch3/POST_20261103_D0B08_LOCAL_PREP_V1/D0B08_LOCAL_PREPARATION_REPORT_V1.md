# d0b08 本地准备最终报告 v1

日期：2026-11-03（Asia/Shanghai）  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
结论：`LOCAL_BUNDLE_VALIDATED / VPN_RULE_BOUND / PENDING_CLAUDE_LIMITED_REVIEW / NOT_INITIALIZED / NOT_AUTHORIZED`。

## 1. 完成范围

- d0b08 继续使用 D0 ledger revision 184，SHA-256 `58395a29f5adff25804565e476dbe252d8b5c503f566a65732f95b6220bb9f64`。
- 从 `NOT_STARTED` 中排除历史首个 D0 `2021.05.14.00.01.18_veh-30` 后，按字典序取前 40 个；与 d0b07 的集合和顺序完全相同，Pittsburgh 15、Singapore 25。
- 工具固定为 preparer v5、gate v10、runner v4、driver v13、worker v13；时钟固定为 t8c1102b 记录 `58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4`。
- 新增执行请求和完全上锁的 init 草案；二者当前都只是本地待审文件，没有写入真实 `execution_policy.json`。
- 用户补全的 VPN 规则已另存 V2 原文。旧 V1 和截断说明均保留，未覆盖或删除。

## 2. 固定 bundle 与规划量

- request spec / canonical spec SHA-256：`84991e63e58a7b2149e2775d224c6268bf2d9fadeb39368409fdda5476ea8f07` / `d371979077b8459d1af09c0170db82a72dadb9793b5c35b37e20ba8bae05739d`。
- plan SHA-256：`5b86fc9f973696bea284cb95a1fc0504cfcd7c4b63e0f21d1b125d4cf8732393`。
- control script / manifest SHA-256：`7ba17cd4ad1eea2bb06d72ed14f35f36f67294b3a85c580aee40599301cbee3a` / `4eccacad7ca616d4dd3570736891700859ddd8c084520d72be8acb75209174be`。
- control script 为 `801,455 B < 1 MiB`，40 个父日志全部保留。
- upload list SHA-256：`a0e8231656d770e4fa54fa70dbad5f02f7993a2f862d97ea88f310cf75c0b2cf`。
- planning metrics SHA-256：`786e936d9a392bb01bd9fe9e83511dd16c9a5cd5cdf047332d4ad2caf9c9777f`。
- 总量：grid/provisional=`16,578/13,406`，284 个 DB 分片；物理读粗估 `26,243,622,819 B`；read/rchar/output 上限为 `105,258,934,272 / 318,170,431,488 / 3,836,739,584 B`。
- 无额外门禁等待时约 `7,366 s`；cutoff 可留下 `NOT_STARTED`，不保证 40 个全部完成。

## 3. 时间和本地校验

- plan 固定 `start=2026-11-03T12:30:00+08:00`、`next-mainline=2026-11-03T14:30:00+08:00`、local basis、`expiry=2026-11-03T13:20:00+08:00`。
- driver cutoff 为 `12:25+08:00`；最后一个实际启动的 worker 在 3,000 秒本机上限下严格早于 13:15 返回，早于 13:20 expiry 和 14:30 下一主线时刻。
- `validate_scaleout_bundle_v2` exit 0，结果 SHA-256 `68276b02b7c22f90ed32d8d52cba62cc3d898b9a4ffd3972fa07a721f76258da`。
- `validate_scaleout_batch_static_v1` exit 0，结果 SHA-256 `07fb83ccda7d469d98c2f3df9008951ed43d0b42868c4ff9e52c0586fc37638f`。
- 40 条 worker 链、120 个上传文件、ledger 状态、历史父日志排除、固定工具/公式、`CUDA_VISIBLE_DEVICES=` 空值和最长路径 `232<240` 均通过。
- 两次 canonical serialization 拒绝证据保留；后续只修正 JSON 格式，语义和边界不变。

## 4. VPN 规则绑定

- 用户补全原文：`D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md`，SHA-256 `def3f8bafa3a742e638dd828045c9726f19bfee16f1d06f89d62b7f268e2d6b0`。
- control-upload 和 batch-extract 各自 open 前，必须对无参数 `rasdial` 单独申请 `require_escalated` 并写方法记录。
- 仅完整输出含 `NEWSLAB442` 才通过；否则不 open、不启动 runner，并等待用户手动连接后明确说“继续”才重新检查一次。
- 禁止运行 `rasdial NEWSLAB442`、输入凭据或用 SSH/22 端口检查 VPN。
- VPN 通过后，固定 runner 命令仍须另行申请 `require_escalated`。运行中断线一律 fail-closed，hold 保留，不续跑、不补跑、不重跑。

## 5. 生成物与授权边界

- 执行请求 SHA-256：`165e210caf022eb99052d09ff5b160c4350e639d1a16dc57d65870f4c50d80f7`。
- 全锁 init 草案绑定上述请求、plan、manifest、gate v10、runner v4、driver v13 和 ledger v2；它尚未运行。
- 核对时真实 `execution_policy.json` SHA-256 为 `5c5a6f3fbebe794b1b53e61695ced80748a9b7c8817bfa0dc14a5523e2f01abe`，本轮未修改。
- T8 已结束；未来 approval 必须走 `other_mainline_server_action_running_user_confirmed=false`，五个共存字段全部为 null。届时另一主线、hold、安静窗口、VPN 和本机唤醒事实仍须用户明确确认。
- 本轮没有初始化 d0b08、打开任何 gate、执行 VPN 检查、连接服务器、读取真实数据或使用 GPU。

本报告是本地工程准备记录，不是执行授权、数据验收或科学结论。Claude 有限核对 PASS 后，真实 init 和每个服务器动作仍须用户单独明确批准。
