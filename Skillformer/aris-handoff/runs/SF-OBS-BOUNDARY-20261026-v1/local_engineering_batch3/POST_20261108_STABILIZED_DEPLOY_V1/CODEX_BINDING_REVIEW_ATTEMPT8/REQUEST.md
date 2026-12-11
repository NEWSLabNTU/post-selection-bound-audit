# 交给 Codex：raw readback 执行绑定复审（第八次，跨家族，只读）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`；预注册 `0fa06289…` 未改动；v20 链（Codex fix4 PASS）未改动。
- **对象：** 执行驱动 `execute_delegated_action_v8.py`（在你第七次复审 PASS 的 v7 基础上，只增加 raw readback）、绑定 `BINDINGS_V7/`（新增 `RAW_READBACK_FINAL.json`；upload 与 raw launch 计划字节不变）。
- **背景：** 第七次复审 PASS 之后，upload 为 PASS，raw launch 为 LAUNCHED，远端 RUNNING（`EXECUTION_V7/EXECUTION_SUMMARY_20261108.md`）。本轮只在本地准备 readback，不做任何服务器动作。设计与改动见 `BINDINGS_V7/READBACK_DESIGN_V1.md`，每条测试声明都写明了结果文件里的用例键名；v7 → v8 的差异可以直接比较两个文件。
- **用户决定（原话，2026-11-08 约 11:20 本地）：** "先准备 readback"。
- **实现者：** Claude Opus 5.5（Anthropic）。**复审者：** Codex（OpenAI / GPT 家族），属于已知跨家族复审。请写明你的身份，以及是否为 fresh 会话。
- **只读要求：** 不连接服务器，不运行任何网络命令（本轮的测试与干跑都不调用真实 rasdial，也不做提权调用），不修改 policy、预注册、合同或任何已交付文件。允许的写入只有本目录下的 `RESPONSE_TEXT.md`，以及重跑测试时自动新建的 `test-evidence/<随机目录>/`（只写在副本上，live policy 不变）。

## 回复格式（执行驱动据此机器判定）

把结论写入 `CODEX_BINDING_REVIEW_ATTEMPT8/RESPONSE_TEXT.md`（UTF-8）。规则（与执行驱动一致）：第一个非空行去掉两侧的 `*` 和空格之后，必须恰好等于 `VERDICT: PASS` 或 `VERDICT: BLOCK`；其余任何一行都不能写判定（即不要出现以 `verdict` 加冒号开头的行）。建议第一行就写成 `VERDICT: PASS` 或 `VERDICT: BLOCK`，后面不加任何字符。执行驱动只接受 PASS，并且要求本目录 `REQUEST_RECORD.json` 列出的执行驱动、请求文档、计划文件与 `APPROVAL_TEXTS.json` 的 SHA 与当前字节一致。

## 分级原则（用户本人采用）

> 如果问题只影响本地对可选失败证据的标签（原始字节已保存、可以离线重新判定），并且不涉及训练过程与产物、成功验收、已认证的终态、服务器端写入或授权范围，就记为 NON-BLOCKING；服务器端生产者、授权范围、成功验收与终态问题仍为 BLOCKING。

## 请特别判断

1. **readback 绑定：** `RAW_READBACK_FINAL.json` 相对已复审草案只改状态与目标 pin，目标 pin 取自 live policy 中已启动 raw 任务的登记值；批准文本逐字含 PROC_SCOPE、UNKNOWN_SCOPE、LOG_SCOPE。
2. **时钟输入：** 由现有时钟工具通过的条目经 policy 条目 → SUMMARY.json → clock_measurement.json 绑定；gate 仍校验时效。请判断这条绑定是否足够、是否需要别的做法。
3. **占用预检与 reconcile：** readback 时活动占用必须恰好是它自己的目标；READBACK_PASS 之后只执行一次 reconcile；最终检查要求目标已释放且 terminal_by_readback 指向本 readback、结局属于 RELEASE_OUTCOMES；FAILED 结局按终态释放（负结果保留），RUNNING_BY_READBACK 不算成功。
4. **只在训练结束后读取：** 依靠探针规则（任何允许名单外的同账户进程都会停下）防止训练未结束时用掉唯一的 readback 条目。请判断这是否充分，以及修复说明中每条测试声明是否都能在结果文件中找到对应用例。

## 可以本地重跑（Windows Python，无网络，不调用真实 rasdial，不提权）

```
"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe" -B test_execute_delegated_action_v8.py
"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe" -B dry_walk_executor_v8.py
```
在 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_STABILIZED_DEPLOY_V1/` 下运行。本轮测试与干跑使用合成的新鲜时钟条目，不受真实时钟记录 15:29 过期的影响。

## Experiment Plan
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V7\READBACK_DESIGN_V1.md` (`ba70dcee6c4fbe78aec8e9eec4d9e2126a7029947a9b7dbd5bb79a0fdeb4d658`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\CODEX_BINDING_REVIEW_ATTEMPT7\RESPONSE_TEXT.md` (`c1631c3e7cc39b06ae01a26cd98982146a2df8fcce52c106370dc18b00b83f8a`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\EXECUTION_V7\EXECUTION_SUMMARY_20261108.md` (`4a09d9decf71dd8520630066671e04a368c0bf470e0d36a231cd818ff58b495d`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V6\BINDING_REVIEW6_FIXES.md` (`fa6755b10c51ab975501ee36a1e30b063c84bbe01d12f91203e10e1fb1a6585e`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\DELEGATED_DEPLOY_DECISIONS_20261108_V1.md` (`60088eea1579720dc54632411362680ec5b77b773d78ad01c540d0ebdd8d9b7d`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261103_D0B08_LOCAL_PREP_V1\D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md` (`def3f8bafa3a742e638dd828045c9726f19bfee16f1d06f89d62b7f268e2d6b0`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V7\RAW_READBACK_REQUEST.md` (`9aa94fc3ad75b2dacc7ee2f6c096ee3d256e0e48e568a556a1e7ada1d0571e40`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V7\UPLOAD_REQUEST.md` (`b0deca909b53eb393735ae8a3b6ade78ed4f6281f7b0fff3c2e1eee5f2e88aaa`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V7\RAW_LAUNCH_REQUEST.md` (`7637f35e9d46d06be9aedad72452e055150aa9813248a7ade4d1b7b274a8b14e`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\USER_FIX4_DECISION_VERBATIM_20261108_V1.md` (`64f5eb8814665290dcb84e903771e5745b8a07bfb43b1bb621f469e9958ded9e`)

## Method Description
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\CODEX_FIX4_VERIFICATION_V1.md` (`7af5088fd4c002dcada88e31a30aca38c65ecfd22b702b7d2ef59b9bc3a733c2`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\CODEX_FIX4_REVIEW_RESPONSE_V1.md` (`aea6b00ca30fc0177198193a11f98729ef6902802181d34d7b7ac37271300f18`)

## Implementation
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\execute_delegated_action_v8.py` (`f0bac70a5edbaec7b2e66b38cd8cfddf7e718deeaebc2fdb49bd69d8d8cbc0c4`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\execute_delegated_action_v7.py` (`ba199a5b8733285a19708a55bd7b127e312bc4960a93c14bda40df208abed084`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\vpn_record_v2.py` (`ad3076f94a544e67b3a998b027f897a3b284cd99d29d2767bb7c108b79414f91`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\test_execute_delegated_action_v8.py` (`5051c209c404f1be080692e36012d85f39f37decd0afb6a94615a48f74d4e758`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\probe_fixture_v8.py` (`4ef81670602088d4e367d178a27d241b3f50c122e00c34fba2d0033c9c624b06`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V7\EXECUTOR_V8_TEST_RESULT.json.txt` (`3941e1c24b9291380be0472e09a59615498c630a66987bd9106d41e498151c75`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\dry_walk_executor_v8.py` (`140780bc4fb414ac4fe45e8a6ccc5ff77d5741470f34b80c71a806161b178f05`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V7\DRY_WALK_EXECUTOR_V8_RESULT.json.txt` (`39f6306982cad2fcbc1e68c8a9dd3b7b6c95a77937b64129b7500c8910b36fea`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\build_bindings_v7.py` (`4dfa9445f6aa058406fb9fe8364114db65c8a22dea2ea2e0d376ecf5e9e80f3e`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V7\FIELD_DIFF.json` (`b5ef87785877c6ae50f2d2cfc1d27aab3d33ed21d6412180ec0d6460b63a17cc`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V7\APPROVAL_TEXTS.json` (`8d25efd2696e61a518afc32334d186e974d0afc1e245f2b3b70e37a4ca9556b2`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V7\RAW_READBACK_FINAL.json` (`aead9d2c43f695bfe4d327008bbb8409e291768c5199f131935657d1fa3c4744`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V7\UPLOAD_FINAL.json` (`808e9b90aea47b79d4b761a903bfea5c64fd64b145bd05947f0dd05c0df479d7`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V7\RAW_LAUNCH_FINAL.json` (`8d6c25c3205ef4b495a8e0962f91e637c88e291da455fb75ae8b918b04ce2ce4`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\DEPLOY_DRAFTS_V5\RAW_READBACK_DRAFT.json` (`7e04902b2c2bebf83f27a17ed6fb5272ad0a3cf53f9c14c968f5079fe52bf30c`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\a4_detached_supervisor_v13.py` (`c18c0bfee70aab49f8b8d4125b554c1e5062b2713771e50c6ece3757c0e7c2b3`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\CLOCK_GENERIC_V1\scaleout_clock_remeasure_raw1107b\CLOCK_MEASURE_ATTEMPT1\SUMMARY.json` (`d25a49170712315fb596724f37780975ceeeda915a3d12089ca07a3be9f63f34`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\build_bindings_v3.py` (`f667f2b21c70dc131baea313d869052a63a863f658d31b01a94962a4ce62b0aa`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V3\FIELD_DIFF.json` (`ce268ad0cc6ec117dbf2d34b37849a6a1b6314f3f08df864f6bfb84ee18e7e1c`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V3\raw_task_policy.json` (`9fc101adf3d0509a89e4dc9c493a5a637f153c437caf6429b95ae3c6ba14377b`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V3\raw_task_spec.json` (`a3b28a7d7fc65e9cef0b5176281c294c8e4be3837833864c504fc4534e2aa3cb`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\DEPLOY_DRAFTS_V5\raw\training_request.json` (`357f433d758fccc3075c175f05bcdc0c99dbffcddb6cdcadec950f88287ea2c6`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\readonly_server_probe_v2.py` (`4f2f74b0bb0c136a9d859294fa9287325ae5b6d5bbb492c9766e93292ff16a8d`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\SERVER_PROBES\pre_upload_20261108T0220\stdout.txt` (`1e1d9af0b953fe17f14767fe983c045d0458ff0f7d2dc814d34d59f8ac7f2d78`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\a4_action_gate_v20.py` (`3ca83ee53b728e76ec64006e723f45cb467f0a485b497934d54b9fec30066208`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\a4_action_runner_v20.py` (`da06a1daca173dc115ebadbfcc96a0814ed8431e78bb70bbcfaf126b981dd408`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\a4_action_common_v20.py` (`a772d3c8a6c6c680d11c9bf5ca51dccd6f488e0039326bdb50c4f0870d203221`)
- `tools\update_execution_policy_gate_v8.py` (`febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6`)

## ARIS Phase 2.5 检查项与范围限制（与 API 复审相同的原文）

Review the following experiment implementation for correctness.

## Experiment Plan
(files listed under 'Experiment Plan' above; read them from the repository)

## Method Description
(files listed under 'Method Description' above)

## Implementation
(files listed under 'Implementation' above)

Check for:
1. Does the code correctly implement the method described in the proposal?
2. Are all hyperparameters from the plan reflected in the code?
3. Are there logic bugs: wrong loss, wrong data split, missing eval, leakage, metric mismatch?
4. Is the evaluation metric computed against ground truth, not another model's output?
5. Are seeds, result paths, logging, and failure handling sufficient for reproducible experiments?

Output:
- BLOCKING issues that must be fixed before deployment
- NON-BLOCKING issues that can wait
- Suggested patches or checks

=== SCOPE LIMITS (these bound what you PROPOSE, never what you look for) ===
Report anything that is actually wrong here — including a rare-looking case, if
this repo actually produces it. Then keep the fix in scope:
1. This is a RESEARCH-WORKFLOW tool, not a security paper. Verification is
   welcome; over-defense is not. Assume a cooperating operator on their own
   machine — a malicious local user is NOT in the threat model.
2. Do NOT propose SHA / hash / content-fingerprint / digest-binding schemes.
   Reporting a real defect in hashing code that already exists is fine.
3. NO speculative machinery: do not add feature flags, migration frameworks,
   compat layers, wrappers, pins, or similar mechanisms unless evidence shows
   a current repo defect they fix or an explicit existing invariant they must
   preserve. "Load-bearing", "compatibility", and "not scaffolding" are labels,
   not evidence. Point to the failing path/artifact or invariant, and check the
   proposal's factual premises, such as whether a named package version exists.
4. NO corner-case obsession: exotic encodings, symlink races, RTL text and
   millisecond races are out of scope unless you can show the case arises here.
5. Where a rubric or checklist is genuinely needed, do not over-mechanize
   judgement. A clear sentence a human reads beats a scored table nobody
   maintains.
Exception: code that runs remote commands, starts a network service, or installs
an MCP server runs on the user's machine with their credentials — trust-boundary
findings there are in scope and the default is strict.
Say plainly when something is correct. Do not manufacture findings.


