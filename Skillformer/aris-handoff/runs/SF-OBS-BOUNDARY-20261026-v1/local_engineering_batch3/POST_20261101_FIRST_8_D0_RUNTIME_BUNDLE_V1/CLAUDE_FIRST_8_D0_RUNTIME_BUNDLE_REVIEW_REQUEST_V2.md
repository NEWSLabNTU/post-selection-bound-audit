# Claude 跨模型核对请求：首批 8 个 D0 今晚监看 bundle v2

请做一次只读、cross-model 核对并给出 `PASS` 或 `BLOCK`。请记录模型／提供方、会话是否 fresh、
实际读取和运行了什么。不要连接服务器、读取真实数据或 mini、打开数组、读取 T7 的
`terminal.json`／`ps`／目录、修改真实 policy／账本，或运行任何 runner 的真实 SSH 动作。

## 1. 用户本轮不可改的约束

- 旧 08:55 bundle 必须保留；新 bundle 用新批次号／新控制字节。
- `mainline_time_clock_basis=local`；下一主线时刻为 2026-11-01 22:25+08:00。
- 实际启动 cutoff 应约为 21:32；最后一个实际启动的父日志须能在 22:25 前返回。
- 禁入窗口为 20:55–21:05、22:25–22:35；批准不早于 21:05 才启动。
- 21:20 前没有批准，bundle 失效，不得自行改时间。
- 预计总耗时按 `1142 + 8×60 + 8×30 = 1862 s ≈ 31 min 02 s`，不是 19 分钟。
- cutoff 时尚未启动者保持 `NOT_STARTED`，下一批再跑，不算父日志失败；runner 非零。
- Claude PASS 前不得初始化真实条目；服务器动作仍需用户另行批准。

## 2. 固定审查对象与 SHA-256

目录：`POST_20261101_FIRST_8_D0_RUNTIME_BUNDLE_V1`，以及
`SCALEOUT_BATCHES_20261031/full_d0_batch01_runtime_v2`。

- spec v2：`722cf927caddefa8aa26e5846730aeceb46b748340d12db2b467d740c584113e`
- plan：`5862bade2e092c1444c7998bf1736d1de4ef25feb14d5f40eb5652ca53ab99dd`
- control-upload manifest：`4a4d1353558c7aad9a2ae08f84fabab253bf8bc643ce27cb1a3ca0fd7fe284a6`
- control-upload script：`218ea8c9beebb991b3bc00efa737736df9bec8ae8b0a563b517334bcfbcb75c4`
- 执行请求 v2：`bdf9997422fc1fbde8b42cdeccce22b75f1edf065a0808cb2103c3a4d73ca9d2`
- policy init v2（尚未应用）：`c02f5a9612c5e57b428fba40f69e22adfce63a153fbcc2ed1c6a9eec86f3e4dd`
- 边界测试 v4：`e77f7bc25ce25bcf58cae261e4a90d0c4e4ea3381922ce5e4b33a54c05a9cb94`
- 边界结果 v4：`d53ff8a97f0f915f3e5477937473b52cfc45c9e88dc1f6c74a0800eda32d5a40`
- 本地报告 v2：`d6ed7d46b5f6f20a3d19bcaf15eeca8c7a791a2d0984c02f08130237501660a8`
- gate v9：`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae`
- runner v2：`e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f`
- driver v12：`a3d924ad7c95a082730169ec3eada07edfc30ce7aef1fb256bafa194edd57812`
- D0 ledger revision 8：`b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`
- 时钟记录：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`

## 3. 必审问题

1. 新目录和绑定是否完整，旧 v1 是否确实未被覆盖；init 的 plan、manifest、request 等 SHA
   是否与真实文件一致。
2. 真实 driver 的 cutoff 是否确为 21:32；`21:32 + 3000 s < 22:25` 的证明是否只被正确地
   用于“最后一个实际启动者”，没有虚称 8 个必然完成。
3. 31 分 02 秒口径、21:05–21:20 启动窗口和两个禁入时段是否写对，是否有请求／plan／控制
   文件间的冲突。
4. clean cutoff 时 `NOT_STARTED`、已接受 ledger 状态、driver summary 和非零退出的解释是否
   与代码一致；gate 没有 PARTIAL 枚举时保持 `EVIDENCE_PENDING_INTERPRETATION` 是否是保守且
   不伪造 PASS／FAILED 的处理。若不充分，请判 BLOCK 并说明需要的最小改法。
5. 请重跑或等价核对本地 v4 测试：真实时钟记录须通过真实 `validate_plan`；真实 gate v9、
   runner v2、driver v12 须到 worker SSH 启动前；只替换该 `Popen`，不真正启动 SSH；8 个
   `worker_argv → worker_request(path,SHA) → extraction_argv` 链中都必须恰有一个空值
   `CUDA_VISIBLE_DEVICES=`。
6. 确认测试没有修改真实 execution policy、真实 plan 或权威 ledger，并确认真实 policy 中尚无
   v2 批次条目。

## 4. 输出格式

- `Verdict: PASS` 或 `Verdict: BLOCK`；
- blocking 按 P1/P2 编号，非阻塞项单列；
- 报告审查者身份、家族、会话 fresh 状态、实际运行的检查；
- 明确 PASS 只允许用户决定是否初始化完全上锁的条目，不授权服务器、提取、GPU、K、A4、
  calib04 或训练。
