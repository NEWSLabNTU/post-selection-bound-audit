# 交给 Codex：执行绑定第五次复审（跨家族，只读）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`；预注册 `0fa06289…` 未改动；v20 链（Codex fix4 PASS）未改动。
- **对象：** 两个一次性服务器动作的执行驱动 `execute_delegated_action_v5.py` 与绑定 `BINDINGS_V4/`（bundle upload；detached raw calibration launch）。
- **上一轮：** API 复审 ATTEMPT4（gpt-6-astra xhigh）为 BLOCK，2 项，Claude 核实均属实（`BINDINGS_V3/BINDING_REVIEW4_VERIFICATION.md`）；修复说明见 `BINDINGS_V4/BINDING_REVIEW4_FIXES.md`。
- **用户决定（原话，2026-11-08 约 10:15 本地）：** "继续修补，修补完之后交给codex复审"。
- **实现者：** Claude Opus 5.5（Anthropic）。**复审者：** Codex（OpenAI / GPT 家族），属于已知的跨家族复审。请在回复中写明你的身份。
- **只读要求：** 不连接服务器，不运行 rasdial 以外的网络命令，不修改 policy、预注册、合同或任何已交付文件。允许的写入只有本目录下的 `RESPONSE_TEXT.md`，以及重跑测试时自动新建的 `test-evidence/<随机目录>/`（只写在副本上，live policy 不变）。

## 回复格式（执行驱动据此判定，务必遵守）

把复审结论写入 `CODEX_BINDING_REVIEW_ATTEMPT5/RESPONSE_TEXT.md`（UTF-8）。**第一行必须单独一行、且恰好是** `VERDICT: PASS` 或 `VERDICT: BLOCK`（后面不加任何字符）；正文中不要再出现以 `VERDICT:` 开头的行。执行驱动只接受第一行为 `VERDICT: PASS`、全文只有这一行判定，并且本目录 `REQUEST_RECORD.json` 列出的执行驱动与请求文档 SHA 与当前字节一致的复审。

## 分级原则（用户本人采用）

> 如果问题只影响本地对可选失败证据的标签（原始字节已保存、可以离线重新判定），并且不涉及训练过程与产物、成功验收、已认证的终态、服务器端写入或授权范围，就记为 NON-BLOCKING；服务器端生产者、授权范围、成功验收与终态问题仍为 BLOCKING。

## 请特别判断

1. B1 修复（`main()` 对 BaseException 的处理、`Executor.step()` 的 INTERRUPTED 记录、收尾后再抛出）是否完整关闭"open 之后收尾被绕过"这一类。
2. B2 修复（`finish()` 先写最后一次 STEPS.json、再判定、再写方法记录；方法记录写入失败时打印值与退出码一致）。
3. **设计决定，请明确表态：** 中断恰好落在 close 子进程本身时，不重试 close，只记录 `gate_left_open: true` 并重新抛出中断（理由：重试会无视操作者的 Ctrl+C，并违反不重试原则）。如果你认为这里必须再尝试一次 close，请说明，这属于用户决定。
4. 修复说明中的每一条测试声明是否都能在结果文件中找到对应用例（上一轮曾有声明超出测试覆盖的问题）。

## 可以本地重跑（Windows Python，无网络；干跑的每个用例各调用一次本地无参数 rasdial，只读）

```
"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe" -B test_execute_delegated_action_v5.py
"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe" -B dry_walk_executor_v5.py
```
在 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_STABILIZED_DEPLOY_V1/` 下运行。时钟记录在本地 15:29 过期，之后 approval 预检会按设计拒绝。

## Experiment Plan
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V4\BINDING_REVIEW4_FIXES.md` (`aa37bac948228b656c01f98847ee55489bc415c254314517654a27c89a979562`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\API_BINDING_REVIEW_ATTEMPT4\RESPONSE_TEXT.md` (`ea8c2341842fa27fb3ea5c1b71ed2def3bea9fae3759b3718ee5a8c721efb145`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V3\BINDING_REVIEW4_VERIFICATION.md` (`1e632cf14a03ff6bde44d9f29f013ff6107169dff2b7681bb824c5c2514395ae`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V3\BINDING_REVIEW3_FIXES.md` (`ec886502570866084c413e8b0d3c69c0a9747cb2c6001b83e79105d4e827cd0a`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\API_BINDING_REVIEW_ATTEMPT3\RESPONSE_TEXT.md` (`8a10b740d261b2be563c7e77e5c07e658e4a19f193146901ec8b2fb352c13579`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\DELEGATED_DEPLOY_DECISIONS_20261108_V1.md` (`60088eea1579720dc54632411362680ec5b77b773d78ad01c540d0ebdd8d9b7d`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V4\UPLOAD_REQUEST.md` (`f8dee20709e28968c9385b522f8a99b9123ef0196a7360bbba1f146575c3075d`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V4\RAW_LAUNCH_REQUEST.md` (`27bff16f0ce5202e513d0287639ac69a68fcec97bab5e17c93bff0e8c4b45936`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\USER_FIX4_DECISION_VERBATIM_20261108_V1.md` (`64f5eb8814665290dcb84e903771e5745b8a07bfb43b1bb621f469e9958ded9e`)

## Method Description
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\CODEX_FIX4_VERIFICATION_V1.md` (`7af5088fd4c002dcada88e31a30aca38c65ecfd22b702b7d2ef59b9bc3a733c2`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\CODEX_FIX4_REVIEW_RESPONSE_V1.md` (`aea6b00ca30fc0177198193a11f98729ef6902802181d34d7b7ac37271300f18`)

## Implementation
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\execute_delegated_action_v5.py` (`04c0daafcad869c641c37b15fa0c6eddb6f15e46109109c390dbbf9028dbdd71`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\test_execute_delegated_action_v5.py` (`53f34622c37306e30ab0b78759e2bcd630b0bfe473ea1a1f749853783da894b5`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\probe_fixture_v5.py` (`2937e46b5c8fcf0ebb14b6575cd3e846706b9c680562f4d88bec7841921bc7a0`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V4\EXECUTOR_V5_TEST_RESULT.json.txt` (`2fceedb30b45f84df0b5c8987160294ffcdf83099ea9e61cb85e3cb24962fbfe`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\dry_walk_executor_v5.py` (`869c3ffc100130faef6ae7db0c198cc3cd57c002b60e02e60b5cdbb223aa74c4`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V4\DRY_WALK_EXECUTOR_V5_RESULT.json.txt` (`a86535c206ed35cbbf14e7c507219f36ec0a1b763cd6ba7073141d2bae6def30`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\build_bindings_v4.py` (`f01d8e3ac0371f7b34fe3815bb872cc2523b7346a75c772bb3113612b9a67938`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V4\FIELD_DIFF.json` (`c4ee53ae786925129a7308197f9d7933355aae99c10c8086ef35d726f8f9457a`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V4\APPROVAL_TEXTS.json` (`b4920a5840b0677caf60648c2c6c6a345dac8382f92acd955a45ec73951e4579`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V4\UPLOAD_FINAL.json` (`808e9b90aea47b79d4b761a903bfea5c64fd64b145bd05947f0dd05c0df479d7`)
- `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\BINDINGS_V4\RAW_LAUNCH_FINAL.json` (`8d6c25c3205ef4b495a8e0962f91e637c88e291da455fb75ae8b918b04ce2ce4`)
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


