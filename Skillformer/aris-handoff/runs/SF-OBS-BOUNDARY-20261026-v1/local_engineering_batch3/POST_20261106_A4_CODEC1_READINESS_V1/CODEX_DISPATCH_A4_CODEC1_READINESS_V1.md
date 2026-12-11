# 派发：A4 codec-1 启动准备 v1（只做本地，不含服务器动作）

日期：2026-11-06
目标：把 A4 的第一项任务 codec-1 准备到“只差用户逐项批准”的状态，同时逐条落实 codec-1 复用的五个条件。raw 和 output_only 本轮只准备到需要用户决定的那一步。

依据：
- K 冻结记录 `POST_20261106_K_FREEZE_DECISION_V1/K_FREEZE_RECORD_V1.json`（`575a79d4…`），Claude 记录复审 PASS（`c21a762a…`）。
- codec-1 复用决定（`b7915ce2…`）和五条件清单（`2926def6…`）。
- A4 请求草案 `POST_20261103_A4_EXEC_PREP_V1/A4_EXECUTION_REQUEST_V1_DRAFT.md`。
- A4 入口 v2 已获 fresh Opus API 复审 PASS：`POST_20261104_CLAUDE_API_B_REVIEWS_V1/CALL09_A4/REVIEW_RESPONSE.md`。

## Claude 已发现的三个前置缺口（先核实，再处理）

1. **K 冻结必须写进预注册，A4 门禁才认。** `formal_calibration_run_v3.frozen_k()` 读的是 `preregistration.json` 中 `unresolved["K_E_K_M_K_N_n_min_and_input_only_selection"]`，要求 `status=FROZEN`，并带有 `value`、`basis`、`frozen_by` 和 `evidence`。这一项现在仍是 `RULE_REGISTERED_VALUES_PENDING_EVIDENCE`。
   - 先例：2026-10-28，第 2、3 两项经用户明确批准后，按 `frozen_entry_shape` 改为 FROZEN，其余文本经机械核对完全不变。
   - **本轮只准备，不写入。** 请提交：
     - 拟写入的这一项全文：value 为 E=4、M=2、N=2、n_min=30；evidence 为冻结记录、V3 决定、`report.json` 和 Claude 复审的 SHA；frozen_by 引用用户委托原文；
     - 机械 diff，证明其余字节不变；
     - 预注册 SHA（当前 `d54aee7d…`）变化的影响清单：哪些已验收的 control、gate 或记录 pin 了旧 SHA，是否需要重签，哪些历史记录保持旧 SHA 不动。
   - 写入预注册要用户单独批准。
2. **plan gate 对 codec-1 也要求 U 规则和 stage-2 预算上限。** `formal_a4_calibration_plan_gate_v1.validate_plan` 对整个 A4 plan 检查 `u_rule`：provisional updates ≥ 20 且能被 20 整除、`stage2_budget_cap_required` 等。这些值目前没有登记，属于协议参数，第 3 级。
   - 请提交决定材料：可选值、依据（预注册 `training_updates_optimizer_scheduler_precision` 原文、D0 规模、batch 32、按吞吐估算的耗时），并说明各选项对 U 选取的影响。由用户决定，Codex 不自行填写。
   - 如果门禁设计确实允许 codec-1 先单独走、U 留到 raw 之前再定，请用代码引用证明；不能为此改门禁。
3. **请求草案里写的还是 v1 入口。** API 复审的 non-blocking 第 1 条要求改用 `a4_remote_stage_v2.py`，并把 v1 标为不得使用。

## 本轮要做的（第 1、2 级）

1. **条件 2：** 从已验收账本（D0 rev 348 有 174 个、V0 rev 270 有 133 个）生成最终 D0/V0 的 inputs 和 targets 共 4 份 manifest 的 pin，列出每个 SHA 和来源回执，说明与正式实验使用的是同一绑定，并列出 codec 训练代码的 SHA。不读 A，不读 B。
2. **条件 1、4、5：** 在启动前核对表里填入真实位置和 SHA：
   - 条件 1：codec 规格逐项对照预注册（400 epochs、seed 1、架构、loss 权重、Adam、batch 128、D0 归一化、按 V0 记录加权的 ADE 选 epoch）；
   - 条件 4：raw 和 output_only 标为 `not_confirmatory`；
   - 条件 5：登记时间早于 A4 启动的证据。
   - 条件 3 是完成后才能核对的项目，只写验收方法，不能标 PASS。
3. **codec-1 资源估算：** 用本地合成数据或已有的工程实测，估算 400 epochs 的墙钟时间，给出单任务时限和输出上限的建议值，写明依据。由用户确认。
4. 生成 codec-1 的真实 spec、plan 和 request 草案，以及 GPU 只读 probe 的批准草案。缺用户决定的字段用明显的占位符，状态保持 DRAFT。
5. **走真实入口：** 在 policy 副本上用真实 gate、runner 和 a4_remote_stage_v2 走到 SSH 边界（只替换 `Popen`），真实 policy 前后不变。由于预注册和 U 尚未写入，预期会 fail-closed，请如实报告停在哪一步、报的是什么错。另外用合成的预注册副本，在 K 已写入、U 填测试值的情况下走一次正例，证明补齐之后这条链能通。
6. 交付：`A4_CODEC1_READINESS_DELIVERY_REQUEST_V1.md`，内容包括：三个缺口的核实结论、预注册写入草案和影响清单、U/预算决定材料、五条件核对表、资源估算、测试命令与结果。交给 Claude 做交付复审。

## 禁止

- 不连接服务器，不查询 GPU，不读真实数组，不读 A 或 B。
- **不写 `preregistration.json`**，不改合同，不改真实 policy，不 init 或 open 任何真实条目。
- 不自行决定 U、预算上限或时限。
- 不释放 `read2-final-20261105-hold`，不启动 A4，不训练。
- 不改 codec-2 的设计，不缩减网格。
- 不在服务器上安装任何东西，也不使用另一主线的环境。
