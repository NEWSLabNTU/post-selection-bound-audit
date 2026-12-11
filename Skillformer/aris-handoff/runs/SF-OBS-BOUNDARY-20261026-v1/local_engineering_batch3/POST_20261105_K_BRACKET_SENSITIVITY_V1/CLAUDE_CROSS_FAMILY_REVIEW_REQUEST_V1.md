# Claude Opus 5.5 cross-family review request: bounded K bracket sensitivity V2

请以 fresh、single-turn、cross-family reviewer 身份，对本地 V2 包做严格只读复审。不得把文档摘要当作代码事实；请检查随附源码、测试和证据。不得建议或声称已连接服务器、读取真实数组、修改 policy、执行敏感性检查、冻结 K、启动 A4/GPU/训练。

## 决策边界

用户只批准实现“方案 B 有界夹逼敏感性检查”：注册 proxy 仍是唯一主结果；完整 A input-only 人口只作诊断上界；检查即使 GO，也必须由用户另行明确冻结 K。合同、预注册和注册候选/阈值/seed/ARI/退路规则均不得改变。

## 必查 blocking obligations

1. **注册规则不变。** 核对 `formal_k_bracket_v1.py` 与固定 `formal_k_{math,select,boundary,run}`：候选 `E=[4,6,8,12,16]`、`M=[2,3,4]`、`N=[2,3]`、`n_min=30`、seeds 0–4、seed0 centers、1000轮、父 cell 等权 ARI、包含空 cell 的 90% 占用与最小候选退路没有被诊断上界替换或改变。两个人口对每个父 cell/候选必须共享同一次 D0 拟合中心；诊断不得回写注册 primary。
2. **无效候选语义。** D0 candidate 无效时，未拟合 cell 必须明确 unavailable，不能伪造零计数。有效最小候选加无效较大候选必须保留注册候选/fallback；最小候选无效必须产生结构化 STOP，而不是崩溃或错误 GO。核对算法、真实合成 worker 报告与 runner 校验的三条路径。
3. **GO/STOP 与冻结 fail-closed。** GO 仅在 E/M/N 两人口所选 K 全同、missing ego pose 为 0、没有诊断人口新增无效原因时成立；人口分歧或最小候选无效必须 STOP。所有可达输出必须 `actual_K_frozen=false`；GO/STOP 都只能要求用户决定。核对 worker 进程退出、completion exit 与 runner 接受规则是否一致且拒绝错误配对、冻结标志或 reader 错误。
4. **人口来源与诚实边界。** 核对旧脚本/输出是否确实得到 `17,245 + 256 = 17,501`，当前 `reason_counts.json` 是否对 45 个 A 父日志合计 17,620。来源报告必须清楚说明旧算法不运行 nearest-grid/实际位姿时间检查，且旧证据没有保存 17,501 个逐条 ID，因此 119 条差异不能逐条归因、不得宣称已解释。旧值不得进入 GO/STOP。
5. **角色与读取边界。** worker 只能读取认证 D0/A inputs 与固定 A timeline，必须 `A_future_read=false`、`B_access=false`、CPU only；不得增加 DB、targets、exclusions、B 或 GPU 入口。完整 A 只能来自同一认证 A input stream，proxy 必须为其子集并使用固定 lidar 分类。
6. **测试真实性与局限。** 核对三套测试覆盖算法、真实合成 store→receipt→manifest→loader→worker，以及真实 gate/runner 到 SSH Popen 边界。报告必须如实披露 remote envelope/SUMMARY 人工组装、未实际执行 SSH/remote pressure/resource limits；这些局限不得被写成真实敏感性结果。
7. **来源固定与 SHA 一致性。** 核对交付报告中的当前实现/最终证据 SHA 与随附文件一致；核对 V1 两项 blocking 是否真正关闭，并审视 fresh Codex V2 PASS 是否遗漏会让本地包不适合进入未来逐动作申请的缺陷。

## 判定规则

- `PASS` 仅表示：当前本地实现和合成证据足以进入未来逐动作申请。
- `PASS` 不授权服务器、真实数组、upload/read、policy 写入、K 冻结、A4、GPU、训练或论文结论。
- 任何缺失证据、未关闭 blocking、注册规则改变、错误 GO、冻结逃逸或不诚实来源说明都必须 `BLOCK`。
- 非 blocking 请单列；不要把未执行的真实远端链路本身升级为 blocking，除非现有本地代码/证据已经显示具体缺陷。

## 输出格式

首三行必须严格为：

`VERDICT: PASS` 或 `VERDICT: BLOCK`

`SCOPE_COMPLETE: yes` 或 `SCOPE_COMPLETE: no`

`BLOCKING_COUNT: <非负整数>`

随后按 `Scope Read`、`Blocking Findings`、`Non-Blocking Findings`、`Evidence`、`Limits` 分节。写明 reviewer identity/model/provider、fresh single-turn、cross-family，并引用具体文件、函数或字段。
