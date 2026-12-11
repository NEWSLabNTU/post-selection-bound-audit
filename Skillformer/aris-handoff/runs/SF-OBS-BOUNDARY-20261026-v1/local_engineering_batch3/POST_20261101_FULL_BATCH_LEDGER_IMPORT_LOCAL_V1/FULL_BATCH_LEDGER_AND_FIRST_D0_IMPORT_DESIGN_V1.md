# 全量批次账本续接与首个 D0 导入设计 v1

状态：**仅本地准备，未复审，不可执行**。本目录没有修改真实角色账本、已验收运行目录、`execution_policy.json`、tracker、MANIFEST、events 或 AMENDMENT；没有连接服务器、读取 DB/地图/mini、打开 `.npy`、使用 GPU 或安装依赖。

## 1. 结论

全量阶段每个角色只能有一本完整、不可变、SHA 链接的权威账本。批次之间不存在“把两本账本逐项拼起来”的安全操作：

1. 每个批次计划固定当时的权威 head；
2. 批次产生的新 head 必须是旧 head 的完整验证后代；
3. 只有祖先到后代的 fast-forward 可以被称为续接；
4. 两个分叉 head 一律拒绝自动合并，保留两边证据并交用户决定；
5. 一个批次结束后，下个批次必须依据新 head 重新生成和复审，不能继续使用旧 head 上的计划。

`formal_full_batch_ledger_plan_v1.py` 实现两个不执行的本地入口：

- `plan`：要求批次父日志和显式 deferred 项恰好覆盖账本中全部非 `ENGINEERING_ACCEPTED` 项；已接受父日志不得再次计划，`RUNNING` 未闭合时拒绝；父日志不能跨批重复；每批必须有物理读和墙钟估算及依据。
- `reconcile`：验证两条完整 ledger v2 链；相同 head 或祖先/后代关系返回安全 fast-forward 结果；分叉直接非零拒绝，不写账本。

该规划层固定：`MAX_PARALLEL_RUNS=1`、每批用户批准、上传失败停批、任一父日志失败停批、禁止自动重试。用户已决定同批的 control-upload 与 batch-extract 可以共用一条批准；工具只记录这项工作流不变量，不把它扩张成任何执行授权。

## 2. 首个 D0 的真实边界

父日志 `2021.05.14.00.01.18_veh-30` 在当前 D0 权威账本 revision 8 中仍是干净的 `NOT_STARTED`；账本 SHA-256 为 `b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`。

已保存的 JSON 证据能够在本地核对：

- 原始 request `51a9eb19…f79e79`、policy `f28110e5…ee3223`；
- summary 为 D0、239 条记录、10 条排除、`A_future_read=false`、`B_access=false`；
- inputs/targets manifest 与 summary、父日志、控制哈希、记录数互相绑定；
- exclusions JSON 数量与 manifest/summary 相符；
- supervisor v4 是 clean completion，固定上限与记录一致；
- full-stat v3 中该父日志为 4 个分片、`765145088 B`，Las Vegas map report v4 为 `523767808 B` 且 `aligned_by_precommitted_rule=true`；
- 复审 086 meta 是 cross-family PASS，同时明确数组未检查、loader 未运行且会话不是 fresh。

JSON-only 就绪报告为 `PREPARED_JSON_ONLY_NOT_AUTHORIZED`，不是正式回执。原因是 `formal_parent_receipt_v2.py` 除了读取证据文件外，还会对 manifest 中每个数组做 `lstat` 并绑定 inode、size、mtime、device、link count；它不读取数组内容，但这些数组只在服务器原运行目录。当前本地回读没有数组文件，不能在本地生成真实 v2 回执。

## 3. 首个 D0 的正式导入顺序

1. 本工具和合成测试先经跨模型复审 PASS。
2. 用户单独批准 metadata-only 的服务器回执动作；该批准不包含重跑提取、loader 或读取数组内容。
3. 在服务器本线新目录中固定 receipt v2 工具 SHA、原 attempt 的证据 SHA、full-stat/map report SHA 和用户批准后的 acceptance decision；原 attempt 目录只读，不在其中写文件。
4. receipt v2 重哈希 stdout/stderr/GNU time/exit-code 等证据，对数组只做元数据 `stat`，生成新父级工程回执；任一不符即失败，不重试、不放宽。
5. 仅白名单回读 receipt/spec/decision，核对 SHA，并做新的证据复审。
6. 用户另行批准本地账本导入；以**届时**的 D0 head 为起点，确认父日志仍为干净 `NOT_STARTED`，依次写两条新 revision：`NOT_STARTED → RUNNING → ENGINEERING_ACCEPTED`。第二条必须 pin 已回读的 v2 receipt。
7. 任一步失败保留原状；不得把 completion record、086 回复或本 JSON-only 报告直接当作 ledger receipt。

revision 8 只是本次本地快照。如果其他 D0 批次先完成，正式导入必须重新 pin 新 head，并验证它是 revision 8 的后代且该父日志仍未启动。

## 4. 全量批次计划尚未生成的部分

本目录没有生成真实全量批次列表，原因不是工具缺失，而是以下输入尚未冻结：

- rchar 新公式仍待 A 数据后确定系数并复审；
- 每批父日志分组、物理读估算、墙钟估算和共享磁盘窗口尚未批准；
- calib04 仍锁定；
- 首个 A 批次及其覆盖门槛尚在另一工作流推进。

因此当前交付的是可验证的计划/续接机制，不是可提交给 runner 的真实 plan。真实计划必须显式列出每批父日志数、预计读盘量和耗时，并把未纳入者列为 deferred（含状态、原因和决定依据），不能靠遗漏表示延后。

## 5. 测试覆盖与边界

Windows CPython 3.9 的合成测试 8/8 通过，覆盖：

- 精确覆盖的两批加一个 deferred 项；
- 父日志跨批重复拒绝；
- 非 accepted 项漏列拒绝；
- ledger 祖先到后代 fast-forward；
- ledger 分叉拒绝；
- 首个 D0 JSON-only 正向准备不改 ledger；
- `.npy` pin 在文件访问前拒绝；
- manifest 记录数冲突拒绝；
- 首个 D0 已进入 RUNNING 时拒绝导入准备。

测试真实复用了生产 `formal_extraction_ledger_v2.py` 的 init/transition/完整链验证，以及生产 `formal_parent_receipt_v2.py` 的 supervisor 和 stat/map 工程校验。提取、worker、driver、服务器 receipt 生成和真实 ledger transition 都没有运行；它们不在本测试的覆盖范围。

本地真实证据运行只读取已保存的 JSON：request、policy、summary、manifests、exclusions、supervisor receipt、full-stat、map report、review meta 和 ledger JSON 链。非 JSON 证据只做路径/普通文件/大小元数据检查，没有读取或重算内容 SHA；输出明确把这一步推迟到 receipt v2。数组既未打开，也未检查元数据。

## 6. 仍需复审重点

- 计划层把 `FAILED_PRESERVED` 只允许列为 deferred，是否与后续人工 retry 决定流程衔接正确；
- fast-forward 判定是否覆盖所有路径/SHA 链攻击面；
- JSON-only 检查是否有把“工程证据就绪”误写成“正式回执有效”的地方；
- receipt v2 的服务器路径、工具部署位置和 acceptance decision 的生成/批准流程尚未确定，正式请求需在复审后另做；
- 正式导入时必须防止当前 head 已变化造成 TOCTOU。

