# 交给 Codex：训练器 v6 / native 模型 v4 代码复审（第一次，跨家族，只读）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`；预注册 `0fa06289…` 未改动；正式训练定义未改动。
- **对象：**
  - `formal_native_model_v4.py`：v3 加上 `EncoderBlock` 的 `mask=None` 修复，以及诊断用的 `qk_rms` 注意力；
  - `formal_s6_train_v6.py`：v5 训练循环加上故障现场记录、诊断统计和 B/L/Q 诊断变体；可以直接与 v5 比较；
  - `formal_s6_diag_record_v1.py`：诊断文件记录器，以及修订条目第 3.4 节的门槛函数。

  设计与证据见 `V6_DELIVERY_V1.md`。
- **背景与用户决定：**
  - raw 已失败三次；外部咨询（gpt-6-astra）建议用对照 B 和两个单独测试的候选 L（峰值 1e-4）、Q（主 encoder 加 QK 归一化）做诊断，并先补齐故障现场记录。
  - 用户的决定和修订草案见 `AMENDMENT_REQUEST.md` 末尾的 2026-11-08 条目，用户原话："起草修订申请"、"S2 分阶段"、"开始实现 v6"。
  - 本轮只复审本地实现；部署链改造和服务器动作不在本轮范围内。
- **实现者：** Claude Opus 5.5（Anthropic）。**复审者：** Codex（OpenAI / GPT 家族），属于已知跨家族复审。请写明你的身份，以及是否为 fresh 会话。
- **只读要求：**
  - 不连接服务器，不运行网络命令；
  - 不修改 policy、预注册、合同或任何已交付文件；
  - 允许写入的只有本目录下的 `RESPONSE_TEXT.md`。如需重跑测试，请把输出写到本目录下新建的 `test-evidence/<随机目录>/`。测试本身只用临时目录。

## 回复格式

把结论写入 `CODEX_REVIEW_ATTEMPT1/RESPONSE_TEXT.md`（UTF-8）：
- 第一行恰好写 `VERDICT: PASS` 或 `VERDICT: BLOCK`，后面不加任何字符，其余任何一行都不要写判定；
- 阻断项逐条给出文件、行号、失败情形和修复要求；
- 非阻断项单独列出。

## 请特别判断

1. **v6 是否只增加了观测、不改变训练定义。** 测试 `v6_bitwise_v5_and_recorder_changes_nothing` 显示，在 CPU 上 v6 与 v5 的结果逐位一致，打开诊断后也逐位一致。请判断：
   - GPU 上是否还有哪条路径会改变训练轨迹：注意力统计那次前向（eval 模式、no_grad、临时关闭快速路径、fork 随机流）、每步的随机状态复制、更新后的有限性检查、第 0 步 V0；
   - 关闭快速路径的全局开关是否在所有情况下都能恢复。
2. **QK-RMS 层的语义。** 请对照 PyTorch 2.7 的 `TransformerEncoderLayer` 和 `MultiheadAttention` 判断：
   - mask 的形状与加法顺序；
   - dropout 的位置与概率；
   - pre-norm 结构；
   - 推理快速路径能否绕过它；
   - eps 1e-6 与 √d_head 缩放；
   - 类替换（`__class__`）是否安全，对 `state_dict` 和保存/加载是否有影响。
3. **故障现场记录是否足以定位首个故障。** 包括：
   - 非有限参数的名字和计数；
   - 失败那一步的 batch 和 loss；
   - 失败快照的"更新前/更新后"标记，以及随机状态与 sampler 的可复现性；
   - 更新后对参数和 AdamW 状态的有限性检查。
4. **诊断统计的口径。** Q/K/V 拆分、AdamW 的 √v̂ 与 eps 比例、相对更新、注意力的有效行、mask、entropy 与被遮蔽质量、确定性子采样：是否正确，是否有误导。
5. **记录器和门槛函数。** 字节上限不会抛异常但会跳过写入，这种做法是否合适；门槛实现是否与修订条目第 3.4 节一致，尤其是警报"第 3,840 步之后连续两个点都超过此前最佳的 3 倍"的边界。
6. **测试声明与结果。** `V6_DELIVERY_V1.md` 中的每条测试声明是否都能在 `TEST_RESULT_V1.txt` 中找到对应结果；有没有该测而没测的路径。

## 可以本地重跑

在 WSL 中、本目录下运行（大约需要 35 分钟 CPU）：

```
/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B test_raw_stab_diag_wsl_v1.py
```

## Experiment Plan
- `aris-handoff\AMENDMENT_REQUEST.md` (`537dfb10a571af22454df0449bb0b16719e4eed0375a54b3144fe4cc7a775631`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_RAW_STAB_DIAG_V1\V6_DELIVERY_V1.md` (`2178f1922118be0c1e72e287b2e761574dd908e6a460c377260aa1c5acec7263`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_RAW_FAILURE_ANALYSIS_V1\RAW_FAILURE_ANALYSIS_V1.md` (`f95111dda64c3d3daa1925ca9af92aea0ac23d24a1bcd2eb1e318b01d304f7af`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_EXTERNAL_CONSULT_V2\CLAUDE_EXTERNAL_CONSULT_COMPARISON_V2.md` (`5a09a949c7e99429107dcaee12b786f1f8f938bedb43feba27e3f6deef36da56`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_EXTERNAL_CONSULT_V2\API_CONSULT_ATTEMPT1\RESPONSE_TEXT.md` (`854142d7ef6b61049385a2aed0fc6bc3a210ddd8b6ad5b5019e2cccddf6287bf`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_EXTERNAL_CONSULT_V2\API_CONSULT_FOLLOWUP_ATTEMPT1\RESPONSE_TEXT.md` (`a60febfa08cf95b81c3ac758c975bc3ec1dbdf1c82ade377c173d8f72a4c64a9`)
- `aris-handoff\config\preregistration.json` (`0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524`)

## Method Description
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_STABILIZATION_V1\formal_native_model_v3.py` (`d4a9a698b47579351f9ebff35047c9403ff5e6cbaa4a05a8e1b020d6a0a60cff`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_STABILIZATION_V1\formal_s6_train_v5.py` (`ef23c13bb3a35914908920e7d418e08592ff2312f25628a7ca515b31b16d9032`)
- `aris-handoff\tools\formal_s6_train_v2.py` (`3304eaa9a2bc288d0ab59007eddde99a5071ea81ab1854b98483f5842bd767b4`)
- `aris-handoff\tools\formal_native_model_v2.py` (`ae541f24b68ecb8f57725f0ef4675cc506f43963666daa3ba3a02e824ef63aa6`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_STABILIZED_DEPLOY_V1\formal_prefix_artifacts_v3.py` (`0f2e40051f71eae2c5ed37d51bc8ecc466777627db054076910f6697f0e0eadb`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\RAW_RERUN_V1\bundle\model_utils.py` (`5a45d9f0b448256bf83c01076eed3c5a8f0f36533fc7b1b6a6225309340484b0`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\RAW_RERUN_V1\bundle\model_state.py` (`b95184caea6467cfb5d18e140b999ec559d32aae8d9243ad7737b9f350bc383f`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\RAW_RERUN_V1\bundle\model_fourier.py` (`328ddb03166d5dcee2b36c32c679fc4488945e5adfa81c67eec18558ebfc1ad8`)

## Implementation
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_RAW_STAB_DIAG_V1\formal_native_model_v4.py` (`3785ddcfd33946a948079ad492a7b6f9985000ff51f0a9e7045012e4861d49f7`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_RAW_STAB_DIAG_V1\formal_s6_train_v6.py` (`95f0bb73e1cabca122d03788aa4330e3cbe541c0783bb1dddb62e1b12ef0a3f2`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_RAW_STAB_DIAG_V1\formal_s6_diag_record_v1.py` (`fa1ad5975b777085b7ce6ed48c8606e979688bcce515ebe59c83f1a66c708333`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_RAW_STAB_DIAG_V1\test_raw_stab_diag_wsl_v1.py` (`4592b480393455088b9ca3e514dba0fdf870323402365706da61bd1523e1f58f`)
- `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261108_RAW_STAB_DIAG_V1\TEST_RESULT_V1.txt` (`404b147909835251d03cb0f9d6cc111602c8900c98f15c96af772428ef1cc882`)

## ARIS Phase 2.5 检查项与范围限制（原文）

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


