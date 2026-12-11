# Fresh Codex re-review request V2: bounded K bracket sensitivity

请以 fresh reviewer 身份只读复审 V1 两项 blocking 的关闭情况及当前完整包。不得连接服务器、读取真实数组、修改文件/policy、冻结 K 或启动 A4/训练。

## 必查

1. 无效 D0 candidate 时，未拟合 cell 是否明确 unavailable、没有伪造零占用；有效最小+无效较大是否仍保留注册候选/fallback；最小候选无效是否能通过 worker/runner 返回结构化 STOP。
2. blocked primary 是否始终带 `actual_K_frozen=false`；worker、completion、runner 对 GO/STOP 的退出语义是否一致且 fail-closed。
3. `A_POPULATION_COUNT_PROVENANCE_RECONCILIATION_V1.md` 是否固定了旧 17,501 的脚本、输出、角色/边界输入及 SHA，是否准确说明 17,245+256；是否清楚承认 119 条无法凭旧聚合证据逐条重建。
4. 原注册规则、primary 等价性、共享 D0 centers、GO/STOP、角色/读取边界、一次性 gate 和冻结禁令是否没有回退。
5. 三个测试入口及证据是否覆盖算法与真实合成 worker→runner 的两类 invalid candidate；如实标记 SSH/remote 替身边界。

## 输出

给出 `PASS` 或 `BLOCK`、`scope_complete=yes/no`、blocking/non-blocking、审查者身份/模型家族/fresh 状态。PASS 只表示本地实现可送跨家族复审，不授权服务器动作或 K 冻结。

## 当前白名单

- 本目录六个实现文件 `formal_k_bracket_v1.py`、`k_select_{worker,common,gate,runner,remote}_v3.py`
- 三个测试文件和 `run_tests_v1.ps1`
- `K_BRACKET_SENSITIVITY_LOCAL_DELIVERY_REPORT_V2.md`
- `A_POPULATION_COUNT_PROVENANCE_RECONCILIATION_V1.md`
- `FRESH_CODEX_REVIEW_RESPONSE_V1.md`
- `test-evidence/TEST_RESULT_V1.json`
- `test-evidence/WORKER_V3_3d0fb116/{TEST_RESULT.json,worker.out,worker_stop.out,worker_invalid_larger.out}`
- `test-evidence/CHAIN_V3_540dae74/TEST_RESULT.json`
- 原固定 `aris-handoff/tools/formal_k_math_v2.py`、`formal_k_select_v3.py`
- 原固定 `POST_20261102_K_PREP_TOOLS_V1/{formal_k_boundary_v6.py,formal_k_run_v6.py}`
- 旧来源报告列出的旧脚本/输出/CSV/timeline JSON，以及当前 read2 `reason_counts.json`（只读文本/JSON）
- `aris-handoff/AMENDMENT_REQUEST.md` 的本决定及本次补充

禁止把本地合成 PASS 写成真实敏感性结果；禁止建议自动冻结 K。
