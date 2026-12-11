# v0b01 本地准备报告 v1

日期：2026-11-03（Asia/Shanghai）  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
结论：`LOCAL_BUNDLE_VALIDATED / D0_V0_ROLE_EQUIVALENCE_PASS / PENDING_CLAUDE_LIMITED_REVIEW / NOT_INITIALIZED / NOT_AUTHORIZED`。

## 1. full read1 PASS 登记

Claude 工程证据核对回复完整 SHA-256 为 `25987b4963f06b30afdeaf22c4328e743dc63dd931c80ceac08707b1e452f60e`，已归档为 trace188。结论 PASS；审查者 Claude Opus 5.5、Anthropic、cross-family，会话不是 fresh。该结论只覆盖 full read1 工程证据，不是科学结论，也不授权读取二、K、A4 或训练。唯一 non-blocking 是低负载下约17分钟的速度不代表未来。

## 2. V0 角色链路核对与范围

- 这是首个未使用的 V0 批次号：`v0b01`。
- D0/V0 正式路径等价核对 PASS，报告 SHA-256 `5ef6ad2b276449c45a2f027f8fab2d79ee6a1b21b77eea2dde5c74014c773df0`；targets、control policy roles、per-record 预算、worker、receipt 和正式验收均采用同一路径。
- 最新 V0 ledger 为 revision6，SHA-256 `a19669b7cf0664a5e81902d205a4949118f2574683ce21a751314c0f86281821`；从130个 `NOT_STARTED` 中取字典序前40个，全部位于 Las Vegas。
- control script `996,004 B < 1 MiB`，40个全部容纳；120个上传文件。

## 3. 规划量

- 冻结 grid/provisional=`39,454/32,647`；`801` 分片。
- 分片总字节 `108,226,666,496 B`；逐父日志 shard+map 合计 `129,177,378,816 B`。
- 物理读粗估 `175,111,285,674 B`；read/rchar/output 固定上限合计 `215,076,724,736/1,059,695,722,496/8,974,761,984 B`。
- 无额外门禁等待约 `12,176 s`。这些都是规划值，不保证40个完成，也不替代真实门禁和逐父日志上限。

## 4. 时间与校验

- plan：start `17:30+08:00`、next-mainline `18:50+08:00`、local basis、expiry `18:20+08:00`。
- driver cutoff `17:25+08:00`；最后实际启动 worker 在3,000秒本机上限下严格早于18:15返回，早于18:20 expiry和18:50下一主线时刻。
- t8c1102b SHA-256 `58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4`，本批 expiry 前未满24小时。
- verifier v2 / static checker 均 exit0；结果 SHA-256 `a2146931ce3fcc54daa4d9eaba95d41e4b2d56ba2c38412b6669b340c8bbd6ee` / `7c28bf6409bc63907995ceb4e93c03376491892a6c55d918e4073407bd8089dc`。
- 40条 worker/CUDA空值链、最新V0账本、字典序、120个上传文件、固定工具/公式和最长证据路径 `232<240` 均通过。

## 5. 请求、init 与边界

- plan/control/manifest SHA-256：`64b824b36f5a38e659109d35b8e9796d383d2e2b4bfa2a4561223a794410d147` / `a21b8149592128e4068627b14149606debc0d794a07f2979f2ae1cdeef3e2a64` / `d1706898825b56e3e9100577db39c1c2c0a8b5174b70ec016ed40ecaf3695923`。
- 执行请求 SHA-256：`df3071e1c1913939239b3fb5de1db069e2d193e624ffd56ba5152c0bac4d335c`。
- 全锁 init 草案 SHA-256：`e0be5eb3bb6cf6c0755c8741693ce0e834d617dc0f8e751939cb6be032df2c01`。
- 未来 approval 固定 running=false、五项共存字段为 null；VPN 沿用 d0b08 的无参数 `rasdial` fail-closed 规则。
- deferred 必须从 pre-run V0 revision6 投影；成功收尾必须先 record-result、确认全锁，再释放 `v0b01-hold`。
- 本轮没有初始化 `scaleout_batch_v0b01`、修改真实 policy、连接服务器、读取真实数据或使用 GPU。

本报告是本地工程准备记录，不是执行授权、数据验收或科学结论。Claude 有限核对 PASS 后，真实 init 和每个服务器动作仍须用户明确批准。
