# A4 codec-1 本地准备交付复审请求

合同 `SF-OBS-BOUNDARY-20261026-v1`，2026-11-06。派发 [CODEX_DISPATCH_A4_CODEC1_READINESS_V1.md](CODEX_DISPATCH_A4_CODEC1_READINESS_V1.md) 实测 SHA-256 `1979694272fac96fdfabfd070c8555624f3db49090332b592ece103a4a6ef1c6`，与用户提供值一致。交付状态 **DRAFT / BLOCKED_FOR_EXECUTION**。本请求请用户转交 Claude，只审本地交付。

## 三个前置缺口

| 缺口 | 代码核实 | 本地交付 |
|---|---|---|
| 预注册 K | `formal_calibration_run_v3.frozen_k`（24–41 行）校验 `unresolved.K_E_K_M_K_N_n_min_and_input_only_selection` 的 FROZEN 状态、值域、basis、frozen_by 与 evidence。由 `calibration_gate` 在共同授权之后调用。原预注册的状态仍是 `RULE_REGISTERED_VALUES_PENDING_EVIDENCE`，已存在的本地 K 冻结记录不会替代它。 | [拟写入的 K 项全文](DRAFT_V1/PREREGISTRATION_K_ITEM_PROPOSED_V1.json)、[原字节基础上的候选](DRAFT_V1/PREREGISTRATION_K_FREEZE_PROPOSED_V1.json)、[机械 diff](DRAFT_V1/PREREGISTRATION_K_FREEZE_V1.diff) 与 [字节核对](DRAFT_V1/PREREGISTRATION_BYTE_CHECK_V1.json)。 |
| provisional U 与阶段 2 预算 | `a4_remote_stage_v2.py:26` 先验证全 plan。`formal_a4_calibration_plan_gate_v1.py:148–171` 要求 provisional updates ≥20 且能被 20 整除、两臂一致、20 次验证与 `stage2_budget_cap_required=true`。因此 provisional U 不能推迟到 raw 之前再定。数字 `stage2_update_budget_cap` 只在 v2 第 42–49 行的 native 分支读取；codec-1 仍须通过全 plan 的规则，codec-1 的 preflight 本身允许该数字为 null。 | [U 与资源决定材料](A4_U_AND_RESOURCE_DECISIONS_V1.md)给出预注册原文、H 候选、实际规模、吞吐外推和资源建议。草案未填写 U、数字预算或任务限额。 |
| 历史草案指向 v1 | 历史 `A4_EXECUTION_REQUEST_V1_DRAFT.md` 第 5 行使用 v1。fresh Claude Opus 5.5（Anthropic，cross-family）的 CALL09 A4 v2 复审为 PASS，non-blocking 1 指出此处；回复 SHA `d8eb9a310b15e517db9f6745be6bbcf97a234eb4a2b9ef1e8ae97a7de380654b`。 | [v2 执行请求草案](A4_CODEC1_EXECUTION_REQUEST_V2_DRAFT.md)固定 v2 入口，明确历史 v1 不得执行，并逐条列出五条件的来源和验收。真实 spec、plan、request control、GPU probe 独立批准草案见同页。 |

### 预注册的候选字节与旧 SHA 影响

原 SHA `d54aee7dc86a8efb081fa8f60c57b7f171e7d54461545adc7b3c6070a967af04`，候选 SHA `b8f375cc5f2e78191738c54d58da309848fce703ac3254c82dabf69d3815cadc`。对原字节只拼接 K 项。测试直接比较项外 24,378 B 前缀和 19,259 B 后缀，逐字节相同。原 decision、basis 及其他原字段均保留。新增 E=4、M=2、N=2、n_min=30、四条已核 SHA 的证据及用户原文“冻结K的话我决定交给你来决定冻结，请你站在科研合作者的角度，独立思考，实事求是，细致负责。”证据分别为 K 冻结记录、V3 决定、历史 report.json 和 Claude 冻结记录 PASS。候选文件待用户独立批准后才可写入真实预注册。

[旧 SHA 引用索引](PREREGISTRATION_OLD_SHA_REFERENCE_INDEX_V1.json)扫描所列本地文档和控制范围内的 50 处文件引用，另递归检查本轮真实 policy，无旧 SHA 字段。分类处理如下。

- **继续保留原 pin 的历史执行和复审。** K 夹逼 `FINALIZED_REAL_BUNDLE_V1/V2`、`FINALIZED_OPERATIONAL_FIX_V1/V2/V3` 的 dependency lock、spec、upload/read plan、K control policy 和 read reapplication 固定执行时的旧 prereg。其已经发生的上传、读取、失败和最终报告及复审封套保留原字节；无需为历史结果重签。K 冻结证据仍引用原报告 SHA。若以后有人申请一项仍需要旧工具链的**新动作**，应提交新的确切控制、plan、审批和复审，不能复用已消费授权。
- **继续保留原 pin 的历史决定资料。** codec-1 复用决定的 review input/record、read2 materiality 封套、tracker/AMENDMENT 的时间点登记和历史校准预算讨论都是当时证据，无需重签。
- **未来实际 A4/S6 须绑定批准后的字节。** `formal_training_boundary_v4.common_gate` 第 41–65 行用 `auth.preregistration_sha256`、`auth.old_assets_sha256`、`auth.request_sha256` 和 tool/control SHA 做精确核对。实际 A4 要生成新 request、spec、plan 和精确动作授权，经复审再批准；正式 S6/G1 另按届时已批准的预注册和证据重绑。生产 gate 代码自身没有固定旧 prereg SHA。D0/V0 307 份回执固定角色 freeze、parents、contract、当次 request/policy 与生产提取代码；这些接受证据无需随 K 项变更重签。

## D0/V0 清单与复用条件

D0 rev 348（174 父日志、60,830 条）和 V0 rev 270（133 父日志、78,437 条）的 pinned ledger 与每份终态回执均通过 SHA 校验。使用生产 v5 manifest writer 从回执字段重建全部 614 份单父 manifest，逐份与回执 manifest SHA 相等。以生产 `read_manifest` 校验四份角色级候选清单。来源索引 [D0_V0_MANIFEST_SOURCE_PINS_V1.json](DRAFT_V1/D0_V0_MANIFEST_SOURCE_PINS_V1.json) SHA `b37c581717557d8a9d8c70514cb23cc5908fd5875aaa42948dbdd520e0b7129e`，逐父列出回执路径/SHA、原 manifest 路径/SHA 和条数。核对使用已存元数据；数组 SHA 从回执取值，未重新读数组。

| 本地 v5 清单候选 | SHA-256 |
|---|---|
| [D0 inputs](DRAFT_V1/ROLE_MANIFESTS_DRAFT_V1/D0/inputs_manifest.json) | `8f8acd9d2b9b8eb758c7308c14a3324faab0ac5315a173675076339456957426` |
| [D0 targets](DRAFT_V1/ROLE_MANIFESTS_DRAFT_V1/D0/targets_manifest.json) | `e3299b6e5e65c0c82764fd72db02c77cb02988c07d2fc38e1ee13ab20bf78c69` |
| [V0 inputs](DRAFT_V1/ROLE_MANIFESTS_DRAFT_V1/V0/inputs_manifest.json) | `d8bcaefb300d23df9f1b0882d1cfaea6b64d154646802e7ec24755f0c9499849` |
| [V0 targets](DRAFT_V1/ROLE_MANIFESTS_DRAFT_V1/V0/targets_manifest.json) | `c3a77ef5a0488a46d39605cf084a669b91418f0d64d616a490a685488a8b356d` |

四候选清单以生产 loader 实际校验的三个共同控制 freeze/parents/contract 为 aggregate provenance。终态回执指向 307 个独立角色目录；`formal_data_load_v5.authenticated_manifest` 返回 manifest 父目录，随后从该目录的 `kind/<parent>` 取数组、从同一根取输入排除元数据。当前需另行批准聚合出两个完整角色根。现有 `formal_extraction_finalizer_v2.py` 支持同文件系统硬链接并核元数据；它要求五项 aggregate controls（还含 request/policy），并校验 ledger chain、冻结 parents 及原单父 manifest，读取排除元数据。若采用其正常产物，应在未来获批的实际汇总后验收四份最终字节并重绑两条请求。新增 aggregate request/policy pin 会改变这里的候选 SHA。无论采用哪个独立批准的部署方法，A4 及正式实验必须使用**同一组部署后最终四 SHA**，并固定同一训练模块及 native 源码。完整 [五条件启动前和完成后核对表](A4_CODEC1_EXECUTION_REQUEST_V2_DRAFT.md#codec-1-复用五条件)中第 3 条为 `PENDING_AFTER_RUN`。

## 真实入口证据与仍缺的执行能力

本地通过 Python 3.9.13 `-I -B` 调用真实 `a4_remote_stage_v2.py` CLI。所有测试控制生成在临时目录，另逐字节复现了 14 份草案文件。正例用原 policy 字节生成合成授权副本，以实际 SHA 固定候选 prereg 副本。provisional U=20、合成任务限额和合成 codec reference SHA 只用于测试。合成数据文件故意缺失，用以核对 preflight 不依赖打开它们。真实 policy、真实 prereg 前后逐字节相等。

| 测试 | 实测退出与结果 |
|---|---|
| 真实 codec-1 draft | exit 2，`A4 draft/identity differs` |
| 未授权 GPU draft | exit 2，`separate status approval absent`，早于 GPU 子进程 |
| K plan 状态待批准 | exit 2，`A4 requires an actual reviewed user-frozen K` |
| 合成 K plan 有效但缺 provisional U | exit 2，`A4 provisional U/convergence rule differs` |
| 合成 U 合法，prereg 使用真实原字节的副本 | exit 2，`A4 requires an approved K freeze with evidence` |
| 候选 K 副本与合成 U 有效但缺未来 codec SHA | exit 2，`A4 codec reference SHA-256 differs` |
| 缺一条复用证据 | exit 2，`five reuse evidence entries required` |
| 候选 K 副本与合成 U 有效，数字 stage-2 cap 为 null | exit 0，`A4_PREFLIGHT_ONLY_NO_EXECUTION`，未创建任务输出 |

**全 plan 的先后依赖。** `formal_a4_calibration_plan_gate_v1._validate_stage` 第 57–92 行要求 raw 和 output_only 在 codec-1 开始前已有 `codec_reference_sha256`，以及三任务的正数限额。只有 codec-1 完成并通过验收才会有可登记的真实 checkpoint SHA。草案保留 null，真实入口拒绝。是否按新版本分阶段建立同一批准链，须单独提出、复审并由用户决定；native 阶段仍须用真实 completion 和同一 checkpoint，保持已有门禁。正例的合成 SHA 只用于证明现有入口的校验顺序。

**SSH 未覆盖。** 现有生产路径为远端 worker 入口 v2 → plan gate → calibration/training gate → bounded child。既有 A4 交付报告明确将实际 transport 留待以后；当前没有找到调用 v2 的 A4 专用本地 SSH runner 和动作 gate。测试真实入口到 `--preflight-only` 返回，尚未测试 SSH `Popen`。A4 专用外层的独立交付须绑定确切权限、超时和回传规则，再用 policy 副本及只替换 SSH `Popen` 的方式验收。

复跑命令从本目录执行，使用 Python 3.9.13。

```powershell
python.exe -I -B .\test_a4_readiness_v1.py
python.exe -I -B ..\POST_20261103_A4_EXEC_PREP_V1\test_a4_timeout_origin_v2.py
python.exe -I -B .\estimate_codec1_resources_v1.py
```

[真实 v2 CLI 证据](test-evidence/A4_V2_PREFLIGHT_V1.json)、[既有超时回归的复跑输出](test-evidence/A4_V2_TIMEOUT_ORIGIN_V1.json)与[合成 CPU 资源估算证据](test-evidence/A4_CODEC1_SYNTHETIC_CPU_V1.json)见 [manifest](MANIFEST_A4_CODEC1_READINESS_V1.json)。实测前后 policy SHA `410f388609a6557993f320acbb0a1ecc6db1908c42f404f2e9e238bc8c72cf7e`。

## 请 Claude 核对

请复核候选 K 项是否只改批准目标范围、旧 SHA 影响分类是否正确，核对终态回执与生产 manifest 的绑定及五条件的事实状态，并复跑真实 v2 preflight。请将 v2 三阶段的先后依赖、角色聚合和 SSH 证据缺口分别评定，区分本地交付 verdict 和真实动作是否具备执行条件。回复请写明审查者身份、模型家族、是否 fresh、BLOCK/PASS、blocking 与 non-blocking。

本轮没有连接服务器、查询 GPU、读取真实数组或启动 A4。真实 prereg、policy、合同和原有执行门禁保持原字节；`read2-final-20261105-hold` 未释放。
