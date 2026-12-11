【请在一个新的 Codex 会话中发送以下全部内容；不要与"待决事项咨询"共用同一个会话】

# 复审请求：第 2 步准备材料（v1）

合同 `SF-OBS-BOUNDARY-20261026-v1`。作者：Claude Opus 5.5（Anthropic），2026-11-09。本请求由用户转交。请在回复开头写明你的模型名称和推理强度（effort）；相对作者，这是一次跨家族复审。

**范围：** 只读复审本地的准备文件。不要运行训练，不要连接服务器，不要修改下列任何文件，也不要修改合同、预注册或任何 policy 条目。两个工具的测试已在实验室服务器上跑过，记录见下表，你可以阅读。所有文件都还没有用于真实数据：诊断批次 `a4_diagb_task_1109` 仍在运行，尚未 readback。

请不要阅读 `POST_20261109_STEP2_PREP_V1/` 下的 `DECISION_CONSULT_V1.md`、`CODEX_CONSULT_DISPATCH_V1.md` 以及任何 `CONSULT_*` 目录。那些是另一项独立咨询，不属于本次复审。

**复审者不做的决定：** 协议上的选择属于用户，包括网格选项（L-a/L-b/L-c、Q-a/Q-b）、额外的稳定性检查、有种子失败时的选择规则、记录器的去留、分批方式。请指出错误、遗漏、没有写明的假设，以及与登记原文冲突的地方，但不要在选项之间做选择。

## 被审文件（路径相对于 `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/`）

| 文件 | SHA-256 |
|---|---|
| `POST_20261109_STEP2_PREP_V1/STEP2_AMENDMENT_DRAFT_V1.md` | `1dbc7692696c2183056b98180ee8acb69255fc9263bb578c9a8928aeb1e9eb42` |
| `POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V1.md` | `e7d4362957b1f68472d4ac4d771a16917c3f9351695ba7b14f5e7835a6afc591` |
| `POST_20261108_DIAG_BATCH_V1/compute_u_v1.py` | `1b584ecb8deda2f6bed934cd735e404eacbf1d50ee430994da9c1873d7444d2a` |
| `POST_20261108_DIAG_BATCH_V1/test_compute_u_v1.py` | `772add486030fc63b3d847995e7166e81dea797b92ac98f9c6133c26289d4b98` |
| `POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v1.py` | `94f4662808a5c7e1e5945611b6428b0d83e74cf7d5dac6c435e04747b8b38f59` |
| `POST_20261109_STEP2_PREP_V1/test_estimate_grid_budget_v1.py` | `447142140f2f267e56a21ca93b5441b71fdb469b9fff2d1f6054e6bd889236b4` |
| `POST_20261109_STEP2_PREP_V1/READBACK_CHECKLIST_V1.md` | `1ab681dc14340a1ff54589fe73f286910cf548d3c9bd71f5dfcff6617353a5a5` |
| 服务器测试记录（两个 suite）：`POST_20261108_DIAG_BATCH_V1/SERVER_TESTS/e1900/METHOD_RECORD.json` | `c43aff224d9924520264da70d79e3f076ea75cb93c1e70291ca8e1c312b98e42` |
| 早先的 compute_u 服务器测试：`POST_20261108_DIAG_BATCH_V1/SERVER_TESTS/u1031/METHOD_RECORD.json` | `8f4f9b03b01e22728a619918ec22ccfd6039ff3a009d629b60629cb95f343668` |

**参考文件（只读，不改）：**
- `aris-handoff/config/preregistration.json`（`0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524`）
- `aris-handoff/AMENDMENT_REQUEST.md`（`c9f3a0c37b398f92d78813bb84de4f7bea045653b48c703ab4b9dce1dc067c37`）：2026-11-08 条目的第 3.4 节和第四节，以及 2026-11-09 的指针条目
- readback 验收 `POST_20261108_DIAG_BATCH_V1/a4_detached_accept_v14.py`：`selection`、`diagnostics_check`、`complete_run`
- `POST_20261108_DIAG_BATCH_V1/stabilization_artifacts_v6.py`：前缀曲线的格式
- `POST_20261108_DIAG_BATCH_V1/formal_training_boundary_v15.py`：formal gate，第 225–245 行
- `POST_20261108_RAW_STAB_DIAG_V1/formal_s6_train_v6.py`：第 476 行的 LR 白名单，以及结果字段
- `POST_20261108_RAW_STAB_DIAG_V1/formal_native_model_v4.py`

## 问题

1. **compute_u_v1：** 是否逐字实现了登记的 `updates_U`？
   - 请核对：候选集合、严格的 `< 0.01`、0.75 t_k 这个点、"两条都满足"、不插值、负改善的披露、"U undetermined"，以及 stage-2 预算的约束是否留给用户。
   - 它与 readback 的 pin 绑定得对不对？包括：取回曲线的 SHA、readback 行里的 validations、门槛通过、COMPLETE、seed 1001 与 head 身份。
   - readback 可能产生的输入里，有没有它会错误接受、或者错误拒绝的？readback 的布局是：`ATTEMPT<n>/SUMMARY.json`（`verified` 即 accept_readback 的结果），加上 `RETURNED/<run>/prefix_curve.json`。
2. **estimate_grid_budget_v1：** 测量方法和模型能否满足 stage-2 规则？
   - 请考虑：失败 run 的速率、`run_id[1:4]` 映射到 head 的方式、并行准入时的利用率，以及写明的各项假设（joint 按 output_only 的速率计、任何 U 下都是 21 次评估、每条 run 都跑完）。
   - 网格条数 54 + 9 + 9 是否符合登记设计？
3. **STEP2_AMENDMENT_DRAFT_V1：**
   - 引用的登记值和行号是否准确？
   - 有没有哪个分支在列出的改动之外，悄悄改变了登记规则？
   - 需要同步的值是否列全了：网格、joint 单点、回退顺序、A4 描述、代码白名单、attention 键？
   - 风险与披露是否与修订申请第四节、第五节一致？
4. **FORMAL_GRID_CHAIN_DESIGN_V1：**
   - 缺口 C1–C9 是否真实存在、是否列全了？有没有遗漏的问题，会让正式网格在现有链路上跑不起来？
   - 分批方式（按 q 分 3 批，每批 21 条；codec-2 在各 q 的选择之后再跑）是否与登记规则冲突？
   - "有种子失败时如何选择"被认定为协议空白，而不是登记原文已经规定的事项。这个认定对吗？
5. **READBACK_CHECKLIST_V1：** 顺序是：停预热进程 → 重测时钟 → 探测与 VPN → readback。这个顺序安全吗？有没有哪一步缺少前提条件？

请在回复末尾给出 `VERDICT: PASS` 或 `VERDICT: BLOCK`。如有阻断项，逐条编号，写明文件、行号或章节、原因和修正方法；之后列出非阻断意见。
