VERDICT: BLOCK（2 项）

worker 没有改动 K 参数，读取范围也守住了：只读 INPUT_SPEC，不读 exclusions、targets 或 B，A 也不读未来数据。合成测试复跑通过，`python -I -B test_k_select_execution_v1.py` exit 0，证据在 `test-evidence/KS1_4d0a4cfe`。问题出在把它接到真实输入时，有两处会断。

## Blocking

### B1. 真实数据里不存在一个覆盖整个角色的 inputs manifest
- `k_select_worker_v1.py:65` 调用生产代码 `authenticated_manifest(role=…)`。这个函数（`formal_data_load_v5.py:49–59`）要求 `request['data_artifacts'][role]['inputs']` 是**一个** manifest，里面列出该角色的全部父日志，并且这些父日志的 group 都位于同一个 role_dir 下的 `inputs/<parent>`。worker 第 45 行还要求 D0 和 A 的这个列表等于完整的冻结角色，也就是 174 个和 45 个。
- 真实提取的产物是**每个父日志各有一个 manifest**。我核对过 231 份已验收回执：每个 role_dir 都是 `runs/<batch>/<parent>/formal_output/<role>`，没有两个父日志共用 role_dir。D1 adapter 也明确要求“每个 manifest 只含一个父日志”。
- 结果：真实环境里既找不到可以填进 `data_artifacts.D0.inputs` 的文件，也找不到 A 的；要硬造一个，就得在服务器上合并 store（会写 GB 级数据），或者修改生产加载代码。测试只用了单父日志的合成 store，所以没测出这个问题。
- **最小修复：** 新增一条 K 专用的输入流，作为第 2 级新代码，不改 `formal_data_load_v5`。输入是一份用 SHA 固定的“角色 catalog”，按已验收回执逐个列出父日志。对每个父日志，按回执 → inputs_manifest（SHA）→ `load_group`（固定 INPUT_SPEC）的顺序读取，并复用生产代码的 `read_manifest` / `_validated_rows` 做校验。catalog 必须正好覆盖完整冻结角色，并且只在 K gate 的授权范围内读取。测试至少要用 3 个父日志，分别放在不同 role_dir 下。

### B2. A 代理判定没有生产者
- worker 要求一份按 `(parent_log, record_id)` 和 anchor 逐行绑定的 `stored_A_proxy`，但这条链里没有任何步骤能生成它。请求草案自己也承认“真实代理产物的生成及验收需单独明确”。
- 生成它需要 A 的 `record_id` 和 `anchor_timestamp_us`，这两个数组都在服务器上，所以没法提前在本地算好。
- **最小修复：** 在 worker 里，对 A 的每条输入记录，用固定 SHA 的 adapter v2 + filter v4，在固定 timeline（作为上传文件，用 SHA 固定）上**直接计算**合格性，同时把逐行判定写进报告回传，代替“已存代理”这个输入。这样不需要额外的服务器读取，判定的来源也可以审计。

## Non-blocking

1. 读取 D0 首个历史父日志的输入数组前，要先导入它的回执，并让它出现在 catalog 里。
2. 请求里列出的其他前置缺项要按真实数据补齐，不能用合成值：D4=0 的真实证据和 boundary v6 报告 schema 的衔接、预算、时钟、批准。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。

本次只做了这些：在本地读代码、复跑测试、读已存回执的元数据。没有连接服务器，没有读真实数组，没有改 policy。
