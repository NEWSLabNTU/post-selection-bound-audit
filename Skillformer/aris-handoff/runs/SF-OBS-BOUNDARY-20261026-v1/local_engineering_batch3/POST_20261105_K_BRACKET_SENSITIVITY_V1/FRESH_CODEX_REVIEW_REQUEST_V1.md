# Fresh Codex review request: bounded K bracket sensitivity V1

请以 fresh reviewer 身份只读审查本目录方案 B 实现。不得连接服务器、读取真实数组、修改文件/policy、冻结 K 或启动 A4/训练。

## 决定

用户批准“按方案 B 做有界夹逼敏感性检查；不改变注册 K 规则，检查通过后仍须由用户明确冻结 K”。review216 建议：注册 proxy 与完整 A input-only 上界在相同 D0 candidate centers 下比较；E/M/N K 全同、missing pose=0、无新 invalid reason 才可 GO，且 GO 仍待用户冻结。

## 审查重点

1. `formal_k_bracket_v1.py` 是否确实让两个人口使用同一次 D0 拟合的中心；是否保持原候选、seeds、ARI、n_min、90% 与 fallback。
2. 注册 primary result 是否与 `formal_k_select_v3` 等价；诊断是否可能反向修改 registered K。
3. GO/STOP 条件、首差异停止、near-threshold cell 披露、missing-pose 固定证据和 `actual_K_frozen=false` 是否 fail-closed。
4. worker 是否只读 D0/A inputs 与固定 A timeline，不新增 B、targets、exclusions、DB 或 GPU；完整 A 是否只是同一已认证 A input stream 的上界。
5. common/gate/runner/remote 的 SHA closure、一次性执行、先 close、回传校验和篡改拒绝是否充分；是否存在能把 STOP/GO 冒充已冻结的路径。
6. 17,620 与旧约 17,501 的解释是否足以关闭 review216 的来源问题；若不足请明确指出所需的额外只读证据。
7. 测试是否覆盖算法 GO/STOP、阈值、missing pose、真实 worker、真实 gate/runner 到 SSH Popen、模块/回传篡改；指出任何替身边界。

## 输出格式

给出 `PASS` 或 `BLOCK`、`scope_complete=yes/no`、blocking/non-blocking 分项、审查者身份/模型家族/fresh 状态。PASS 只表示本地实现可进入未来逐动作批准准备，不授权任何服务器动作或 K 冻结。

## 白名单

- `formal_k_bracket_v1.py`
- `k_select_worker_v3.py`
- `k_select_common_v3.py`
- `k_select_gate_v3.py`
- `k_select_runner_v3.py`
- `k_select_remote_v3.py`
- `test_k_bracket_sensitivity_v1.py`
- `test_k_bracket_worker_v1.py`
- `test_k_bracket_gate_runner_v1.py`
- `run_tests_v1.ps1`
- `K_BRACKET_SENSITIVITY_LOCAL_DELIVERY_REPORT_V1.md`
- `test-evidence/TEST_RESULT_V1.json`
- `test-evidence/WORKER_V3_20ad0c72/TEST_RESULT.json`
- `test-evidence/WORKER_V3_20ad0c72/worker.out`
- `test-evidence/CHAIN_V3_c0c374a6/TEST_RESULT.json`
- 原固定 `aris-handoff/tools/formal_k_math_v2.py`
- 原固定 `aris-handoff/tools/formal_k_select_v3.py`
- 原固定 `POST_20261103_K_SELECT_EXEC_PREP_V1/k_select_worker_v2.py`
- review216 `POST_20261105_READ2_MATERIALITY_REVIEW_V1/CALL1/REVIEW_RESPONSE.md`
- read2 `reason_counts.json` 与 aggregate summary（只读 JSON）
- `AMENDMENT_REQUEST.md` 本次决定末节

禁止把本地合成 PASS 写成真实敏感性结果；禁止建议自动冻结 K。
