# d0b09 本地准备报告 v1

日期：2026-11-03（Asia/Shanghai）  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
结论：`LOCAL_BUNDLE_VALIDATED / D0B08_NONBLOCKING_INTEGRATED / PENDING_CLAUDE_LIMITED_REVIEW / NOT_INITIALIZED / NOT_AUTHORIZED`。

## 1. d0b08 证据复审登记

- Claude 回复：`d0b08/CLAUDE_CROSS_MODEL_EVIDENCE_CHECK_RESPONSE_D0B08_V1.md`，完整 SHA-256 `78229390b9085bfeff128eefb05f18b0c16e141fdb0c2c86eb82e3e054f0c356`。
- 结论：PASS；审查者 Claude Opus 5.5（Anthropic，cross-family），会话不是 fresh。只读本机证据并重跑固定验收器；未连接服务器、未读数组/排除内容、未改 policy。
- non-blocking 1：以后统一先 `record-result`，确认重新上锁，再释放 hold。
- non-blocking 2：验收 preparer 的 deferred 列表直接从固定 pre-run ledger 投影，不从旧基准 plan 继承。
- 两项均已写入 d0b09 执行请求；没有回改 d0b08 的历史记录或证据。

## 2. d0b09 范围与生成物

- 最新 D0 ledger 为 revision 264，SHA-256 `4224a3351c146d8d0ff5b6daddbc8ba501dc90a493c38876233b2f659473310f`。
- revision 264 有 42 个 `NOT_STARTED`；排除历史首个 D0 `2021.05.14.00.01.18_veh-30` 后，其余 41 个按字典序全部进入 d0b09。
- 城市分布：Boston 15、Pittsburgh 13、Singapore 13。
- preparer v5 使用固定 batch_sources_v3 和 t8c1102b 时钟记录生成 bundle；plan/control script/manifest SHA-256 为 `e8b027f376da00b091bd2ac81a059e2f0ac6e44e854a1b03708311ca7a5ba898` / `9c6f32fe30d910bbc45bb6dd91f261fe89ddacf320751fd856b9033c71ed390b` / `03f0780e0ff4158d1dc9f0a2f35f00acf699da98005ab23978763db6a1ee968f`。
- control script 为 `807,188 B < 1,048,576 B`，41 个父日志全部保留；123 个上传文件。
- upload list SHA-256：`564489bbbe813abe4a8bef511ab4d016dc079ff7ad40a5ef1cf92f07a4cef5e8`。

## 3. 规划量

- 冻结 grid / provisional anchors：`15,140 / 12,039`；257 个 DB 分片。
- 分片总字节 `10,222,764,032 B`；逐父日志 `shard+map` 合计 `20,590,444,544 B`。
- 物理读粗估 `27,912,156,523 B`；read/rchar/output 固定上限合计 `108,637,274,112 / 304,655,695,872 / 3,513,778,176 B`。
- 无额外门禁等待约 `7,126 s`（1 小时 58 分 46 秒）。这些都是规划值，不保证 41 个完成，也不替代真实门禁和逐父日志上限。

## 4. 时间与校验

- plan：start `2026-11-03 14:00+08:00`、next-mainline `18:50+08:00`、local basis、expiry `14:50+08:00`。
- driver cutoff：`13:55+08:00`。最后实际启动的 worker 在固定 3,000 秒本机上限下严格早于 `14:45` 返回，早于 policy expiry 和下一主线时刻。
- t8c1102b 时钟记录 SHA-256 `58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4`，本批 expiry 前未满 24 小时。
- verifier v2 exit 0，结果 SHA-256 `bf44c3e2fd28b057a5243e005456b4ecae0a7464c095c51a37302a60ed2f37b0`。
- static checker exit 0，结果 SHA-256 `15337f60d4d819311c76ca9297826e520146a7bd4aad03809ebead0cfc2e45a6`。
- 41 条 worker 链、最新 ledger、全部 `NOT_STARTED`、历史父日志排除、123 个上传文件、固定工具/公式、`CUDA_VISIBLE_DEVICES=` 单一空值和最长路径 `232<240` 均通过。

## 5. 请求、init 与边界

- 执行请求 SHA-256：`134750a4c957198c6b4fc654391445ebcf2c634ca21bde4baec511604a4fce32`。
- 全锁 init 草案 SHA-256：`6ac22ca9d82164f01f9793c05bec14778ea53b708de449cb598632ca627eea74`。
- 未来 approval 固定 `other_mainline_server_action_running_user_confirmed=false`，五个共存字段全部为 null；届时仍须用户确认另一主线、hold、安静窗口、VPN 与本机唤醒事实。
- VPN 检查逐字沿用 d0b08：对无参数 `rasdial` 独立提权，输出含 `NEWSLAB442` 才可 open；失败则停下等用户手动连接并明确继续，禁止自动重连或凭据输入。
- deferred 验收输入必须由 pre-run revision 264 投影；收尾必须先 record-result、确认全部上锁，再释放 `d0b09-hold`。
- 本轮没有初始化 `scaleout_batch_d0b09`、修改真实 `execution_policy.json`、连接服务器、读取真实数据或使用 GPU。

本报告是本地工程准备记录，不是执行授权、数据验收或科学结论。Claude 有限核对 PASS 后，真实 init 和每个服务器动作仍须用户单独明确批准。
