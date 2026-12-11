# CL733 派发：终核植入信号对照的设计页 r5 与补充说明 05 草稿 v0.3（给 Codex；范围限于 CL731 的各条是否已解决与新的矛盾）

级别 1 - 写错的代价是冻结的条文里留下 CL731 指出而没真正解决的缺口，或修订时新引入的自相矛盾；恢复途径是负责人签字前再改一稿。本派发不批准任何运行。
Action: read-only
写于 2026-11-28 19:11，审查方（写出把关记录 [C01] 的会话），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C02]。收件：交付了 `REVIEW_CL731_CODEX.md` [C03] 与 `REPORT_CL731_CODEX.md` [C04] 的 Codex 会话。写入目标：你新建的 `T5\cl733_planted_signal_design_codex_final_check\REVIEW_CL733_CODEX.md` 与 `REPORT_CL733_CODEX.md`，以及同一目录下你新建的 `records\`；别的文件一律不动。可能的花费：你的会话额度。

发送条件：负责人把本派发发给你，即批准你照做。子代理与工作流的规则同你上一份派发 [C05] 的发送条件一段。

## 0 这项工作服务于论文的哪句话

同上一份派发 [C05] 第 0 节。审查方对你的再审逐条判断后写了把关记录 [C01]，改出设计页 r5 [C06] 与补充说明 v0.3 [C07]。这是冻结前最后一轮 GPT 一侧的核对，范围比前两轮窄。

## 1 你要做的事

1. **第 0 步**：核本派发旁的回执；核 [C01] [C06] [C07] 的摘要及它们旁边的回执 [C08] [C09] [C10]（结尾 `RESULT: PASS`、记录的摘要等于该文件摘要）；任何一项不符就停下。
2. **逐条核**：你在 CL731 里提的每条 MUST 与 SHOULD，在 r5 与 v0.3 里是否解决；凡改了的句子，对照它引用的原文或代码行核对，用你保存的脚本，输出写进 `records\`。
3. **一处与你的建议不同**：你建议排定复核的档被零档判掉时只报不复核；审查方改为把零档的限定并进判据（恢复 = U 严格大于 max(Δ, M) 且 V 严格大于 max(0, V_ref)），并在阶段 2 结束后才算 L₁（把关记录第 3 节第 1 条）。判断它是否成立；不成立时给出反例。
4. **新的矛盾**：r5 与 v0.3 之间、v0.3 各节之间，有没有修订引入的不一致。不提新的设计议题；你认为非提不可的，标为“范围外”，一句话写明理由。
5. 写 `REVIEW_CL733_CODEX.md`（英文，不超过约 800 词，第一行 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，CLEAN 只在没有 MUST 时用）与 `REPORT_CL733_CODEX.md`（第 0 步结果、打开过的文件清单、核对脚本的路径与摘要、破坏性命令扫描），然后停下。

## 2 绑定的文件

- 上一份派发 [C05] 第 2 节的全部绑定文件（含它继承的 CL729 派发的绑定），摘要照那里。
- 新增：把关记录 [C01]；设计页 r5 [C06]；补充说明 v0.3 [C07]；你自己的再审与报告 [C03] [C04]。

## 3 约束（不可变）

- 同上一份派发 [C05] 第 3 节：不检索目录、不递归列名、不连服务器、不联网、不运行流程代码；不得打开或列出 T5 下名字里带 sealed 或“封存”的任何目录或文件，`T5\cl719_planted_zero_seeds_own_judgement\`，台账与研究日志，任何真实标签表、真值、确认集与留出集的文件；不改被审的任何文件。
- 要防的失误：把范围外的议题写成 MUST；把工程细节定为 MUST；没有推导的数值线；篇幅远超要求。看不懂或拿不准的地方停下问，不要猜。

```claims
C01 | sha | T5\cl732_cl731_rereview_gate_and_design_r5\GATE_CL732_CL731_CODEX_REREVIEW.md | 8d3dda10f1a704645e814ca892c7886e2e03d68b9d64b239531d6ce4fdef1d11
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl731_planted_signal_design_codex_rereview\REVIEW_CL731_CODEX.md | 97f896ed8dbb7f43c409b7ef3645b3317f58821cfe7b9ee23ac574ed1c9e0cc9
C04 | sha | T5\cl731_planted_signal_design_codex_rereview\REPORT_CL731_CODEX.md | c981ffeb2c68d8e3b290fc927bb2583786159ae1a2e5e1cbfe13b647bcb0ed38
C05 | sha | T5\cl731_planted_signal_design_codex_rereview\DISPATCH_CL731_CODEX_REREVIEW_PLANTED_SIGNAL_DESIGN.md | 766495bc2a2eab8ca737077cef18e054864d2e6c357c3ccf926c0f6916d971fa
C06 | sha | T5\cl732_cl731_rereview_gate_and_design_r5\DESIGN_PLANTED_SIGNAL_20261128_r5.md | 4ecd8f50782363c755c0242d95405d50a7918f9c9c9f9b1577d50329a6763ad4
C07 | sha | T5\cl732_cl731_rereview_gate_and_design_r5\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_3.md | 037aa26b4f58a3b0f9fa75fbf2f3d8adf5ffc0334d5cc13631ee5b03c2ebe283
C08 | sha | T5\cl732_cl731_rereview_gate_and_design_r5\CLAIMS_GATE_CL732_CL731_CODEX_REREVIEW.txt | 2f7a772f79d8bd3025ec6d8bd030620b6c1922d05d310d3d4aadf0652cc216ec
C09 | sha | T5\cl732_cl731_rereview_gate_and_design_r5\CLAIMS_DESIGN_PLANTED_SIGNAL_20261128_r5.txt | 22a6d21d141e2bbdc2f50589fc747b69cf892b0d9308878fc3a0d0bf9aaecbf4
C10 | sha | T5\cl732_cl731_rereview_gate_and_design_r5\CLAIMS_POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_3.txt | 37bae04fbcf017545ae195f5aa0fc440cd472291612c9e7e9d6d274480ac1227
```
