# d0b08 本地准备阶段报告 v1

日期：2026-11-03（Asia/Shanghai）  
合同：SF-OBS-BOUNDARY-20261026-v1  
状态：`LOCAL_BUNDLE_VALIDATED / EXECUTION_REQUEST_BLOCKED_BY_TRUNCATED_VPN_RULE / NOT_INITIALIZED / NOT_AUTHORIZED`

## 1. 父日志和固定输入

- role：D0。
- ledger：revision 184，SHA-256 `58395a29f5adff25804565e476dbe252d8b5c503f566a65732f95b6220bb9f64`。
- 从 `NOT_STARTED` 中排除历史首个 D0 `2021.05.14.00.01.18_veh-30` 后，按字典序取前 40 个；与 d0b07 完全相同。
- 城市分布：Pittsburgh 15，Singapore 25。
- 固定工具：preparer v5、gate v10、runner v4、driver v13。
- 时钟：t8c1102b，SHA-256 `58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4`。
- batch request spec SHA-256：`84991e63e58a7b2149e2775d224c6268bf2d9fadeb39368409fdda5476ea8f07`。
- canonical batch spec SHA-256：`d371979077b8459d1af09c0170db82a72dadb9793b5c35b37e20ba8bae05739d`。

## 2. Bundle 与规划量

- plan SHA-256：`5b86fc9f973696bea284cb95a1fc0504cfcd7c4b63e0f21d1b125d4cf8732393`。
- control script SHA-256：`7ba17cd4ad1eea2bb06d72ed14f35f36f67294b3a85c580aee40599301cbee3a`；大小 801,455 B，小于 1 MiB 上限。
- control manifest SHA-256：`4eccacad7ca616d4dd3570736891700859ddd8c084520d72be8acb75209174be`。
- upload list SHA-256：`a0e8231656d770e4fa54fa70dbad5f02f7993a2f862d97ea88f310cf75c0b2cf`。
- planning metrics SHA-256：`786e936d9a392bb01bd9fe9e83511dd16c9a5cd5cdf047332d4ad2caf9c9777f`。
- grid/provisional：16,578 / 13,406；284 个 DB 分片。
- 物理读粗估：26,243,622,819 B；read/rchar/output 上限合计分别为 105,258,934,272 / 318,170,431,488 / 3,836,739,584 B。
- 无额外门禁等待时规划耗时约 7,366 s；cutoff 可能留下 NOT_STARTED，不保证 40 个全部完成。

## 3. 时间证明

- true start deadline：`2026-11-03T12:30:00+08:00`。
- true next mainline action：`2026-11-03T14:30:00+08:00`。
- clock basis：local。
- driver cutoff：`min(12:30, 14:30 - 2880s) - 300s = 12:25+08:00`。
- policy expiry：`13:20+08:00`，即 cutoff 后 3,300 s，满足至少 3,000 s。
- 最后一个实际启动的 worker 必严格早于 12:25；单 worker 本机 SSH 上限 3,000 s，因此严格早于 13:15 返回，早于 13:20 expiry 和 14:30 下一动作。

## 4. 本地校验

- validation spec SHA-256：`63ac080b9dab657479e5d2f4170555fedbf02122a71bb24865f1470fabdaf814`。
- `validate_scaleout_bundle_v2` 最终 exit 0；结果 SHA-256 `68276b02b7c22f90ed32d8d52cba62cc3d898b9a4ffd3972fa07a721f76258da`，状态 `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`。
- `validate_scaleout_batch_static_v1` exit 0；结果 SHA-256 `07fb83ccda7d469d98c2f3df9008951ed43d0b42868c4ff9e52c0586fc37638f`，状态 `PASS_LOCAL_STATIC_CHECK_NOT_AUTHORIZED`。
- 两次纯序列化格式拒绝均已单独保留：第一次 validation spec 非 canonical，第二次 batch spec 非 canonical；语义未改，修正 canonical serialization 后通过。

## 5. 尚未完成的唯一文本依赖

用户第 3 点在“对 `rasdial`（不带参数，只列出当前连接）单独申请”处截断。该缺失内容会决定 execution request 中的本机 VPN 检查授权和失败规则，不能猜测。pending note SHA-256：`4d16a5e8b770efd6eb1a46ae1f7ab4212982fb69ad4cf43725f426157ddcf973`。

因此当前尚未：

- 定稿执行请求；
- 生成绑定执行请求 SHA 的全锁 init 草案；
- 生成 Claude 有限复审请求；
- 初始化真实 policy 或执行任何服务器动作。

本轮没有连接服务器、读取真实数据或使用 GPU。本报告不是执行授权或科学结论。
