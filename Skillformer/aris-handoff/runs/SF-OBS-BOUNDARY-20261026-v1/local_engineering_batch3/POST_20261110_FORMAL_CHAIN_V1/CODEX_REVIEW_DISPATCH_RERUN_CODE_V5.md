# Review request: rerun chain code, package R1 (code review, round 5)

> 中文摘要：
> - 第 4 轮复审剩下的 2 项阻断已修复，均有对抗用例：
>   1. "是否属于另一主线"和"属于哪个作业"分开判断，进程自己的作业 key 永远优先，只有没有 key 的才继承祖先的；
>   2. 监控的测试入口一律拒绝真实传输，任何副本、标记或台账都无法授权真实连接；演练改用自带的测试传输。
> - 测试：243 回归 79/79，241 全套 62/62；241 整合走查 k8 r1→r2→r3 全部符合预期。
> - 请一次列出全部阻断项。回复里请单独写一行 `REVIEWED_REQUEST_SHA256: <本请求文件的 SHA-256>`。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-11, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** This is a read-only code review. Do not connect to a server, run anything, or modify any file, the contract, the preregistration or any policy. The folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`. Paths below are under `…/POST_20261110_FORMAL_CHAIN_V1/` unless they start with `../`.

**Inputs.**
- Round 4 (your BLOCK, 2 items): `CODEX_REVIEW_RERUN_CODE_ATTEMPT4/RESPONSE_TEXT.md` (`bb7241a2d774af0fd7d108da67d6620be340771b0e15f7c9cd31c9a23fe39ba3`).
- Self-check, this round: `SELF_CHECK_RERUN_CODE_V5.md` (`9b2beb0f7565060993456d46c3b7c50be3dd78d3df3f4048b026e5ca9d0f7be0`).
- Earlier self-checks, still valid: `SELF_CHECK_RERUN_CODE_V4.md` (`7b8993a3dd051611decb24ecb0f078729f777e2c335a37cde071dbab6b8d40e4`) and `SELF_CHECK_RERUN_CODE_V3.md` (`7713c9893e92cc861214190934ce021b8ccef518651ae0d3d66930cc098bc289`).
- Design: `RERUN_CHAIN_DESIGN_V10_1.md` (`09664388ba1b2a1bc07220165377958ce6a3022e83e8246e8aa6ca63a62b7bce`), unchanged.
- 241 work log (Chinese): `../POST_20261110_SITE241_V1/WORK_LOG_241_V1.md` (`bb36ddd325a9a67e70c581ad7ff6008a099991a676af38ce8f21026768501ddd`).

**Code under review** (✱ = changed in this round; every other chain file is as in round 4):

| File | SHA-256 | Note |
|---|---|---|
| `RERUN_V1/coexistence_evidence_v2.py` | `a6e6eb6fcbf622de5522906883c0d4a2c119b71620eb093d19db27261a85bb5b` | ✱ item 1 (`attribute`: membership and identity separate) |
| `RERUN_V1/monitor_rerun_v1.py` | `aae69251e27357b9608937e133cf105a949838f332fa47cf38beef0192a22680` | ✱ item 2 (`test_main` refuses the real transport) |
| `RERUN_V1/execute_delegated_action_v14.py` | `c8d4e6f901810da8d96e920d8c3a2159b2e91a1235e8d76c44cd8a3e7c0ab51e` | unchanged since round 4 (uses `attribute`) |
| `RERUN_V1/a4_action_common_v24.py` | `a7607dd19309ae20e3d727ec8773768a2f69c43ff0c79a7678239496bc756f3e` | unchanged since round 4 |
| `RERUN_V1/classify_attempt_v1.py` | `1e368bfab828ec88b7671dcb671c374892cd789a7087225f9ceea42e923296b4` | unchanged since round 4 |

**241 site profile** (`RERUN_V1_241/`, derived):

| File | SHA-256 | Note |
|---|---|---|
| `../POST_20261110_SITE241_V1/derive_site241_v1.py` | `af869df9ac0785f0d384d85e7a15e4db5b7d41ab43d27c7d8fad00350c78e098` | ✱ (walk swaps follow the walk's new transport) |
| `RERUN_V1_241/coexistence_evidence_v2.py` | `90392d3acd8eba44b55f8c8fa380940530184bd6c116c3b0963df2aff592992b` | ✱ derived |
| `RERUN_V1_241/monitor_rerun_v1.py` | `aae69251e27357b9608937e133cf105a949838f332fa47cf38beef0192a22680` | ✱ copy |

**Tests and test tools** (test only):

| File | SHA-256 | Note |
|---|---|---|
| `RERUN_V1/test_probe_descendants_v1.py` | `4050f7948a3aeee3bd954a9ee0b106588f8486e588ef7ec5911343d5c95fcedf` | ✱ item 1 (class `Identity`) |
| `RERUN_V1/test_chain24_round1_v1.py` | `f7492c93985263ec1dfa651844aabeeb709763a13b599aae3e6986116ee56bea` | ✱ item 2 (`test_production_and_test_authority`) |
| `RERUN_V1/walk_rerun_v3.py` | `65bc0c51d95f56f931d5a8f629ad6fc43a893fe177f4e2beb844a2d9853939aa` | ✱ `walk_transport` (test code: only the walk's own task) |
| `RERUN_V1_241/walk241_v1.py` | `1193f13c1d8a06f16c82f94de6a54542c1c05425190263d8724975b36beff2c5` | ✱ derived |

**Server tests on these bytes.**
- 243, `SERVER_TESTS_r5reg.log`: 79/79. The suites are chain24 7, chain24r1 14, classify 24, cpass 2, stage17r 14, sup15 5, wdretry 3, probedesc 4, rbcensus 1 and siteiso 5.
- 241, `SERVER_TESTS_t241u.log`: 62/62. The suites are site241 6, stage17r_241 14, classify_241 24, sup15_241 5, wdretry_241 3, probedesc_241 4, rbcensus_241 1 and siteiso_241 5.
- As you noted, some methods record "local-only" on the servers: site241 `rebase` and `bundle`, and the siteiso namespace case. A total therefore does not mean that every check ran on both servers.

**Integrated walk on 241, these bytes (label k8: `RERUN_V1_241/test-evidence/w241_k8/`).**
- **r1:** READBACK_PASS, UNRESOLVED. p1 replayed the real launch payload: LAUNCHED; the guard stopped at DEADLINE (failed `auth`), with no admission; terminal COMPLETE with the watchdog proof.
- **r2:** READBACK_PASS, RUNNING_BY_READBACK, after the real MON_R2. That call went through `test_main` with the walk's own injected `walk_transport`.
- **r3:** READBACK_PASS, COMPLETE, after the real MON_R3 more than 30 min later. r3 released occupancy and recovered the launch SHA.
- **Check:** class (三), "never admitted"; amended_state STOPPED_EXHAUSTED. Five tampers were refused, and a valid receipt was accepted.
- **Attribution:** every executor run used the round-4 attribution on real 241 probes, and the CL125 rows passed P1 and P2.

**Disclosures.** Unchanged: the mixed-site run on the real original readback is a required step before the first rerun is prepared, and the walk's `check` mocks the original classification. New: the walk's monitor calls go through its own `walk_transport`, which is test code outside the chain.

Please write one line `REVIEWED_REQUEST_SHA256: <SHA-256 of this request file>` in your reply. List every blocking issue in one pass, and end with `VERDICT: PASS` or `VERDICT: BLOCK`.
