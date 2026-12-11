# 交给 Codex：v21 readback 共存修订复审（第十一次，跨家族，只读）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`；预注册 `0fa06289…` 未改动；v20 链（Codex fix4 PASS）未改动。
- **对象：** v21 外层包装 `a4_action_coexist_v21.py`、`a4_action_gate_v21.py`、`a4_action_runner_v21.py`（v20 链文件一字不改、按 SHA 固定），执行驱动 `execute_delegated_action_v11.py`（= 你第十次复审 PASS 的 v10 加上 readback 共存；可直接与 v10 比较），绑定 `BINDINGS_V10/`（计划字节不变，新增共存决定、回复与 CL107 进程允许名单）。
- **背景：** 17:29 的只读探针发现另一主线 CL107 在 GPU 上训练（约 13:57 起，约 10 GB），我们的 raw 任务进程已全部结束。v20 链要求“另一主线没有 GPU 任务”，无法如实批准 readback；改动 v20 文件又会使已启动计划的链指纹失效。设计与理由见 `BINDINGS_V10/V21_COEXISTENCE_DESIGN.md`，每条测试声明都写明了结果文件里的用例键名。
- **用户决定（原话，2026-11-08）：** 约 17:35 共存决定（见 `USER_CL107_COEXISTENCE_DECISION_VERBATIM_20261108_V1.md`）；约 17:40 用户转达的 CL107 回复 "CL107接受共卡，为launch发布，不依赖ssh，你方的ssh不会影响本进程"；约 17:50 "107要训练很多天，我们等不了，如果目前的链条读不了，那就只能修订了"。
- **实现者：** Claude Opus 5.5（Anthropic）。**复审者：** Codex（OpenAI / GPT 家族），属于已知跨家族复审。请写明你的身份，以及是否为 fresh 会话。
- **只读要求：** 不连接服务器，不运行任何网络命令（本轮的测试与干跑都不调用真实 rasdial，也不做提权调用），不修改 policy、预注册、合同或任何已交付文件。允许的写入只有本目录下的 `RESPONSE_TEXT.md`，以及重跑测试时自动新建的 `test-evidence/<随机目录>/`（只写在副本上，live policy 不变）。

## 回复格式（执行驱动据此机器判定）

把结论写入 `CODEX_BINDING_REVIEW_ATTEMPT11/RESPONSE_TEXT.md`（UTF-8）。
规则（与执行驱动一致）：第一个非空行去掉两侧的 `*` 和空格之后，必须恰好等于 `VERDICT: PASS` 或 `VERDICT: BLOCK`；其余任何一行都不能写判定（即不要出现以 `verdict` 加冒号开头的行）。建议第一行就写成 `VERDICT: PASS` 或 `VERDICT: BLOCK`，后面不加任何字符。执行驱动只接受 PASS，并且要求本目录 `REQUEST_RECORD.json` 列出的执行驱动、请求文档、计划文件与 `APPROVAL_TEXTS.json` 的 SHA 与当前字节一致。

## 分级原则（用户本人采用）

> 如果问题只影响本地对可选失败证据的标签（原始字节已保存、可以离线重新判定），并且不涉及训练过程与产物、成功验收、已认证的终态、服务器端写入或授权范围，就记为 NON-BLOCKING；服务器端生产者、授权范围、成功验收与终态问题仍为 BLOCKING。

## 请特别判断

1. **v21 包装的正确性与范围：** 只替换 `validate_approval` 一个函数；GPU 任务字段为 true 时仅对 readback 放开，且须 running=true、证据 v1 校验通过、回复文件 SHA 吻合，然后在把该字段设为 false 的副本上运行完整的 v20 校验；launch / upload 维持 v20 规则；v20 文件在导入前按 SHA 核对。请判断这一包装是否保持了 v20 的其余全部检查、是否没有为 launch 打开口子、以及“链指纹不变”的做法是否可接受。
2. **共存证据的真实性：** 批准字段按探针实际所见填写（有 CL107 才为 true 并绑定决定，否则走 v20 路径）；回复文件如实写明由用户转达。请判断这是否满足字段语义与已有共存证据规则。
3. **探针允许名单：** 只放行 `COEXISTENCE_PROCESSES.json` 中逐行取自真实探针的 CL107 进程（精确 comm 与 args、数量上限），这些进程可以占 GPU；其他同账户 GPU 进程仍拒绝；upload / launch 不放行。请判断是否足够保守、是否会误放行。
4. **测试用的 launch 计划与证据对应：** 已执行 launch 的授权已不足 36,575 s 窗口，测试与干跑改用 `test_launch_plan_v1.py` 生成的仅测试计划（与真实计划只差 expires_at）。请判断这是否合适，以及设计说明中每条测试声明是否都能在结果文件中找到对应用例。

## 可以本地重跑（Windows Python，无网络，不调用真实 rasdial，不提权）

```
"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe" -B test_execute_delegated_action_v11.py
"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe" -B dry_walk_executor_v11.py
```
在 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_STABILIZED_DEPLOY_V1/` 下运行。本轮测试与干跑使用合成的新鲜时钟条目，不受真实时钟记录 15:29 过期的影响。

## Experiment Plan
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V10\V21_COEXISTENCE_DESIGN.md` (`814ab628490321476c2a18eb242a900ef2cdb336391172dc4aa72b16b16bc91c`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\USER_CL107_COEXISTENCE_DECISION_VERBATIM_20261108_V1.md` (`87b545a9a689963e5e955633eb4c54ab2200cae9d59bdb3afd0adba68f68e7e7`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\CODEX_BINDING_REVIEW_ATTEMPT10\RESPONSE_TEXT.md` (`c9f4a290b4cb453d5afc9e6275df871c7c42e63b2e8b77f3b761b9682f98f1b2`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\CODEX_BINDING_REVIEW_ATTEMPT10\CLAUDE_VERIFICATION.md` (`a993fe4383462e3897211d6433e56f7f8e392d4079ad049b3a34cd401174077f`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V9\BINDING_REVIEW9_FIXES.md` (`92969a733e9f7bb0483777d91e6c7dca3d947962306526bf02fdda8aa825ef09`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V7\READBACK_DESIGN_V1.md` (`ba70dcee6c4fbe78aec8e9eec4d9e2126a7029947a9b7dbd5bb79a0fdeb4d658`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\SERVER_PROBES\clock_20261108T1730\stdout.txt` (`e062137eaf47b78000f2b4759739b69c4f6290f27f81a9d1282c04722dff1f50`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\SERVER_PROBES\clock_20261108T1730\INSPECTION.json` (`91952fdd94e56e3e057770333458e8cd795e5409aa9bb9d9add34998e8375cb1`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\CLOCK_GENERIC_V1\scaleout_clock_remeasure_rb1108a\CLOCK_ACCEPTANCE_REPORT_V1.md` (`3075f251211aaff35bf2455858d03ba66d18ce9453cf29e84c08b67e293bf373`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\CLOCK_GENERIC_V1\scaleout_clock_remeasure_rb1108a\CLOCK_EXECUTION_METHOD_V1.json` (`8e6d94176c2853a8cb1864b708ae37b4df20ea05bef5e99df9b81b91aaf031c9`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\EXECUTION_V7\EXECUTION_SUMMARY_20261108.md` (`4a09d9decf71dd8520630066671e04a368c0bf470e0d36a231cd818ff58b495d`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V6\BINDING_REVIEW6_FIXES.md` (`fa6755b10c51ab975501ee36a1e30b063c84bbe01d12f91203e10e1fb1a6585e`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\DELEGATED_DEPLOY_DECISIONS_20261108_V1.md` (`60088eea1579720dc54632411362680ec5b77b773d78ad01c540d0ebdd8d9b7d`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261103_D0B08_LOCAL_PREP_V1\D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md` (`def3f8bafa3a742e638dd828045c9726f19bfee16f1d06f89d62b7f268e2d6b0`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V10\RAW_READBACK_REQUEST.md` (`5cfc7523d2c9ec53e3cf657a783171e635fe934a3f4a10ad515910befc55b552`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V10\UPLOAD_REQUEST.md` (`e12c79ae1d46f9c557d598432b42bcf68e168b3920a6627e3b89508ab4a8565b`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V10\RAW_LAUNCH_REQUEST.md` (`352a8a9d36e075cf6791d289818b248ccfde13d4aee903825f8544b6ffb7395c`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\USER_FIX4_DECISION_VERBATIM_20261108_V1.md` (`64f5eb8814665290dcb84e903771e5745b8a07bfb43b1bb621f469e9958ded9e`)

## Method Description
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\CODEX_FIX4_VERIFICATION_V1.md` (`7af5088fd4c002dcada88e31a30aca38c65ecfd22b702b7d2ef59b9bc3a733c2`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\CODEX_FIX4_REVIEW_RESPONSE_V1.md` (`aea6b00ca30fc0177198193a11f98729ef6902802181d34d7b7ac37271300f18`)

## Implementation
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\a4_action_coexist_v21.py` (`4b3a8c6680a99cdac54b5f68fa522fa0a6b1c85dc31b9650537bdb07f2a9d67a`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\a4_action_gate_v21.py` (`6c2bc679937d7a9e637e0fbe2b1785d17b594bf3120942aa1bb60efa5a8d1e7d`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\a4_action_runner_v21.py` (`843cda4c7a1127796966c9a500e0725f1ad9c875db280e3785858d21a660660c`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\execute_delegated_action_v11.py` (`690a5a2db78afb621a52f5bd62fc300ff8454fd623ee6e572c250873f9bfc7ec`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\execute_delegated_action_v10.py` (`8228d17dffe75af6c0e5a5c0d8698cc71b1e856fe791f87309258680cd7cbb09`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\vpn_record_v2.py` (`ad3076f94a544e67b3a998b027f897a3b284cd99d29d2767bb7c108b79414f91`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\test_execute_delegated_action_v11.py` (`404333debd362ae4d449f8b90a087a7892026e59c1499ed6efe783ff02a9c71c`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\probe_fixture_v11.py` (`b107647ba0d8df4fe094b431475bdebcb5a6352bccf5c7c2e6bb3cf3c3cc3f22`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\test_launch_plan_v1.py` (`5a02ab2be946fe294149ef2f5d67ff0cc9dbc1710b69b70ca7bdcaeeba59aa19`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V10\EXECUTOR_V11_TEST_RESULT.json.txt` (`2b2c1746c03d3702ed4c9c8c55675a8380dc6ae9f0964980ae74af5a6a264223`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\dry_walk_executor_v11.py` (`6925ad27ea9893e2d2cfc9def9f149bd03eb44324a6f4b224b2ba3e6c7973005`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V10\DRY_WALK_EXECUTOR_V11_RESULT.json.txt` (`269bbbed603d22adc6144cb44974a26406a6dbdf175cd803257f12720ee08f9a`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\build_bindings_v10.py` (`08ab77b0e94eec8db93ed59651e8a16c09c53d32cf55ef91cbd3c344a7da574d`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V10\APPROVAL_TEXTS.json` (`5337bd8cb00c5a0e2a821ef3b53b505e37f5120c2217301c628033572daf01eb`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V10\COEXISTENCE_DECISION_V1.json` (`02971533fe199a95c7924a2294940f4123438552a7f3aa6ff67547fda3a27e39`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V10\OTHER_MAINLINE_REPLY_V1.md` (`ba390d26ada47675c42ee195b193e95a74d2ec828fa3b5ba155767989f26f578`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V10\COEXISTENCE_PROCESSES.json` (`3f76d3a73593824ad71f1d935b335de263928eb3b0e8831d8e041d2bea16b294`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V10\RAW_READBACK_FINAL.json` (`aead9d2c43f695bfe4d327008bbb8409e291768c5199f131935657d1fa3c4744`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V10\UPLOAD_FINAL.json` (`808e9b90aea47b79d4b761a903bfea5c64fd64b145bd05947f0dd05c0df479d7`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V10\RAW_LAUNCH_FINAL.json` (`8d6c25c3205ef4b495a8e0962f91e637c88e291da455fb75ae8b918b04ce2ce4`)
- `tools\generic_coexistence_evidence_v1.py` (`c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75`)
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


