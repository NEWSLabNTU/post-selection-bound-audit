# CL660 交付报告：发送前审查结论 REVISE，未发送

写于 2026-11-27 约 20:53（UTC+08:00），执行方 Claude Code 会话。派发 `DISPATCH_CL660_PRESEND_REVIEW_AND_FABLE_CALL_r2.md` sha256 1d63373cf3b101fae9685702af406d39d7d45d7b312dff398eba4db0baa5dee9。

## 结论

- `PRE_SEND_REVIEW_CL660.md`（sha256 4bcfa3df84d6ebf9e2935c5e3f60af023165065299100d31fc5ce4a3a3f117da）。结论行为 `VERDICT: REVISE`，全文出现一次。
- 共 4 条 MATERIAL 倾向（S1–S4）和 4 条 MATERIAL 缺漏（G1–G4），另有若干 MINOR。
- 最重的三条：
  - 第 2 节把 F03 L365（P_diff 盲终拟合的输出摘要条件）说成 Wayformer 训练的双启动检查。
  - F01 只摘了 L9，同一条里负责人裁定的分段验收条件（L8–16）被截掉；正文把给执行方的“检查点逐位相同”当成现行规则。
  - CL417 的比对被写成“100 次都已通过”的先例，而 F10 里那几行是“待用户确认”的审查方补充。
- 摘录本身逐字无误：17/17 源摘要前缀相同，170/170 行相同。
- 按派发第 1 节：check 与 send 都**没有运行**，没有发出任何 API 请求，没有产生 `fable.reserved`、`fable_response.json`、`fable_response.md`（`records\final_state_cl660_out.txt` 已核实）。r3 与发送脚本均未改动。

## 第 0 步

- CLAIMS 文件 `CLAIMS_DISPATCH_CL660_PRESEND_REVIEW_AND_FABLE_CALL_r2.txt` 存在，最后一行是 `RESULT: PASS`。记录的摘要 1d63373c… 等于我收到的派发的摘要（本机 sha256sum 相同）。
- C01–C05 本机复核：C01 d3ed2410…、C02 24701523…、C05 32c8f793… 三个摘要相同。C03 是脚本第 21 行 `assert verdicts == ["VERDICT: CLEAN"]`，C04 是第 14 行 `CAP_USD = 4.0`，均与原文相同。
- 审查方理由与证据的矛盾：派发自身的理由没有发现矛盾。被审对象 r3 里的转述有与源文件矛盾之处，那是审查要找的东西，写在审查文件里，不构成停下的理由。

## 验收计划（性质由审查方列出；我在运行任何检查前写定，下列各行以本节为准）

| 性质 | 检查 | 预期值及来源 | 必须通过的用例 | 必须失败的用例 | 本次结果 |
|---|---|---|---|---|---|
| 被发送的字节就是审查过的包 | `send_packet_cl660.py` 第 18 行；`records\final_state_cl660.py`（sha256 60353495…） | PIN = d3ed2410…（派发 C01） | r3 原样，摘要等于 PIN | r3 改一个字节，摘要不同，第 18 行 assert 拒绝 | final_state：r3 摘要 = PIN；脚本未运行 |
| CLEAN 才发送 | 发送脚本第 20–21 行；final_state 用同样的解析 | 结论行恰为 ["VERDICT: CLEAN"]（派发 C03） | 审查文件只有一行 `VERDICT: CLEAN` | 结论行为 REVISE，就是本次的实际状态 | 结论行 = ["VERDICT: REVISE"]，故按派发不运行 check/send；拒绝路径未实跑 |
| 只发生一次调用 | 发送脚本第 26–27 行与第 37 行 `open("x")` | 三个输出都不存在才继续 | 目录里没有三个输出 | `fable.reserved` 已存在，第 27 行拒绝 | 三个输出都不存在；未发送 |
| 答复原样保存 | 发送脚本第 41–43 行 | md 正文 = JSON 里 text 块用 "\n" 拼接 | — | — | 未发送，无可比对象 |

未列的性质（1 行）：r3 正文所依据的摘录与源文件逐字相同。脚本 `records\check_excerpts_cl660.py`（sha256 466897e0…，运行前后相同）；预期 0 行不同；结果 17/17、170/170。它防的损失是：如果摘录被手改，回答者依据的原文就是假的。

## 子代理

- 依派发第 5 节的授权，以及用户本次调用 workflow-authoring，跑了一次只读工作流 `wf_5af38674-9d3`：4 个代理，约 53 万 token，用时 210 s。
- 提示里带了禁读清单和纪律 D 原文；检索只许在 UniTraj `models/mtr` 内。
- 工具调用范围：`records\agent_scope_cl660.py`（sha256 6502a246…）扫了全部代理记录，结果是 107 次工具调用，越界 0（`records\agent_scope_cl660_out.txt`）。没有任何代理打开 cl654、cl655、cl661，没有写文件、联网或用 shell。两个代理各在 `models/mtr` 内做过一次 Glob。
- 代理的结论我在源文件上复核过，审查文件里每条 MATERIAL 都经过本人复核；未复核的条目注明“子代理报告”。

## 前提文件节

底单由 `cl637_reviewer_tools_v4\scan_session.py`（sha256 9b46d340…）生成，见 `records\scan_session_cl660_out_r2.txt`。第一次运行 `records\scan_session_cl660_out.txt` 用派发摘要作起点标记，命中了扫描命令本身，只覆盖 1 次调用；第二次改用本会话第一个计划调用作标记，覆盖 33 次调用。两份都保留。脚本没有改。

| 文件 | 标记 | 支撑哪条陈述 |
|---|---|---|
| `PACKET_MTR_DETERMINISM_r3.md` | 前提 | 审查对象；若它不同，审查文件的全部条目都不成立 |
| `cl443_…\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md` L3、L318、L355–365 | 前提 | S1、S2 末段、S8 |
| `cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md` L5–20 | 前提 | S2 |
| `cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md` L20–28、L30 | 前提 | S3 |
| `cl656_third_model_line_handoff\HANDOFF_THIRD_MODEL_LINE_20261127.md` L16、L24–31 | 前提 | S4、S6、S7 |
| UniTraj `models/mtr/MTR.py` L40–60、L104、L536–566、L598–620、L838–845 | 前提 | G1、G2、G4、G7 |
| UniTraj `models/mtr/motion_utils.py` L20–50 | 前提 | G2 |
| `ops/attention/attention_utils_v2.py`、`ops/knn/knn_utils.py`、`ops/attention/src/attention_func_v2.cpp`（grep 输出） | 前提 | G3 |
| v2 权重核与值核的 .cu（反向部分） | 前提 | G5，以及第 3 节代码事实属实 |
| `configs/method/MTR.yaml` | 前提 | G4、G8 |
| `build_excerpts_cl660.py`、`assemble_cl660_r2.py` | 前提 / 背景 | G6 末条（.h 被扫）；摘录格式 |
| `send_packet_cl660.py` | 前提 | 验收计划各行 |
| `cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md`、`ENVIRONMENT.md`、`RELEASE_NOTES.md` | 背景 / 工具 | 纪律条文；scan_session 的位置 |
| 子代理结果 `tasks\w0xtefd02.output` | 背景 | G6 中未复核的条目 |
| `records\*.py` 与 `*_out.txt` | 工具 | 上文各项核对 |
| 记忆文件 no-workflow-orchestration.md、fable52-api-max-tokens.md | 背景 | 无 |

应有却不存在：`T5\reviewer_tools\scan_session.py`。纪律 v4 C 节写的是这个路径，`ls reviewer_tools/` 报 No such file。按 `ENVIRONMENT.md` L10，现行位置是 `T5\cl637_reviewer_tools_v4\scan_session.py`，已改用它。没有服务器读数。

## 破坏性命令扫描

见 `records\scan_session_cl660_out_r2.txt`：标出 6 次。其中 4 次是 Write，写的是本任务目录下我新建的文件（三个 records 脚本和审查文件）；2 次是 `>` 重定向，写新的 records 输出文件。没有 rm、mv、kill，没有覆盖任何已有文件。扫描范围：本会话主记录，从计划起点到第二次扫描为止。之后又写了 records 输出与本报告，都是新文件。子代理记录另由 agent_scope 覆盖。

## 其他拿不准、我已选了做法的事项

1. **是否运行 check。**派发写的是结论为 CLEAN 时先 check 再 send。结论为 REVISE，我两个都没运行，改用只读的 `final_state_cl660.py` 核对状态。备选是运行 check 来演示它会拒绝；我没有选，因为验收计划里没有为此预先写定反例。
2. **重发时值得审查方知道的一点（不在审查范围内，不影响结论）。**发送脚本是非流式 urllib 请求：max_tokens 64000，超时 900 s。本机记录里同一模型在 64k 下的调用用过 280–560 s，是用 SDK 流式发的。非流式长请求有可能被服务端或中间网络提前断开。脚本这样设计，我没有改。
3. **T5 根目录的一次列名。**为找 scan_session，我在 T5 根目录做过一次 `ls reviewer_tools/`：不是递归，路径也不存在。另外逐个打开过 `cl637_reviewer_tools_v4` 下点名的文件。都没有越出纪律 D，记在这里备查。
