# CL753 派发：补充说明 07 草稿 v0.6 与设计页的 GPT 一侧终核（给 Codex）

级别 3 - 写错的代价是冻结一份漏掉对立解释、或把附条件的界写成无条件的登记补充；恢复途径是冻结前改，冻结与推送早于任何真实收益读取。本派发不批准任何运行。
Action: read-only
写于 2026-11-28 23:36，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `REVIEW_CL743_CODEX.md` [C02] 的 Codex 会话；不在了就开新会话。写入目标：只新建 `T5\cl753_supp07_final_review\REVIEW_CL753_CODEX.md`。可能的花费：你的会话额度。

发送条件：负责人把本派发发给你，即批准你照做。

## 1 背景（全部可从下列文件核对）

植入信号对照（补充说明 05 [C03]，第二族由 06 [C04] 改构造，可行性判法见推导 v1.2 [C05]）。阶段 0 在真实无标签输入上判两项策略的第二族都不可行（签字页 [C06]，κ 槽位 0.250、候选 0.085）。原因是数据结构：同一录制的相邻评估窗口相隔中位 225 秒、很少共享对象（数据结构表 [C07]）。负责人随后定（21:58–23:32 的裁定 [C08]–[C15]）：用补充 07 回应“窗内置换去掉同一对象的延续、使管线显得更灵敏”这一对立解释——主读数是不靠收益的覆盖界与等效样本（执行方计算 [C16]、各录制贡献 [C17]，审查方独立复算 [C18]），次要读数是真实表上相邻协方差对 999 个窗内置换的排位，以及检验等方差条件的两项。草稿 [C19]，设计页 [C20]。旧的设计页 r6 [C21]，阶段 0 原件 [C22][C23]，走查 [C24]，v1.3 r2 的派生入口与置换代码 [C25][C26]。

## 2 你要做的事

0. 第 0 步：核本派发旁的回执与 [C01]–[C26] 的摘要；任何一项不符就停下。
1. 通读 [C19] 与 [C20]，找错：数学或推导错误、与 05、06、推导 v1.2 或彼此矛盾的句子、超出证据的措辞、引用对不上原文、把建议写成裁定。
2. 窗内置换（第一族）除了“去掉同一对象的跨窗口延续”之外，还有哪些途径可能让管线在置换表上比在真实表上显得更灵敏（或更迟钝）？列出 [C19] 与 [C20] 没有列的；对每条说它是否能用已有的无标签量或恒等运行里的量检验。
3. 列出这条线上与 07 相关、但 07 没有引用的已有结果、设计或前提（在 [C03]–[C26] 范围内），并指出哪些前提从没有对数据核过。
4. 下面这条换算对不对，不对就给出正确的写法：“最坏情形下等效样本降到 0.79，对应标准误至多放大 1/√0.79 ≈ 1.125 倍；植入阶梯每档差 2 倍，所以这一对立解释挪不动一整档。”审查方已知的两个弱点，请你一并判断：(a) 恢复的判据不是 z 检验，而是三系统平均 U 严格大于 max(Δ, M) 且 V 严格大于 max(0, V_ref)（05 第 5 节），M 是第一族零档的最大值，标准误放大也会动 M；(b) 最低一档（2Δ）的下一档是零档，这两档之间不是 2 倍关系，而最低一档能否恢复正是灵敏度的下限。
5. 写 `REVIEW_CL753_CODEX.md`（英文，不超过约 900 词，第一行 `VERDICT: FREEZE AS IS`、`VERDICT: FREEZE WITH NOTED CORRECTIONS` 或 `VERDICT: REVISE BEFORE FREEZE`），然后停下。第三种必须指出哪个文件哪一行、错在哪里。

## 3 约束（不可变）

只读上面引用的文件；不读任何收益或标签表；不提与上面四问无关的新议题；不评价负责人已签的条文取舍（κ 的 1/2 界、第二族不跑）。不明白就停下问。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl743_rulings_2122_corrections_and_review\REVIEW_CL743_CODEX.md | cb021f3531c8f7b9911670c4c9897925fad15aeabe65c48f017182ede99af58a
C03 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C04 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md | 866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc
C05 | sha | T5\cl740_family2_construction_amendment\DERIVATION_FAMILY2_FEASIBILITY_v1_2.md | ab928e378aa2b1aa989c7a99409555c1ee790e4c470e14bf8ffcad28213a609c
C06 | sha | T5\cl748_stage0_feasibility_stop\FEASIBILITY_PAGE_STAGE0_FAMILY2.md | 0b65f82e435a6e1c51ebb70173581d5525c10d9003a376a4e17a2a5227c6f02d
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\DATA_STRUCTURE_DEV_EVAL.md | 5ef281bd29febc71e25d6857d204b0e0603c3081fccd0d42f98d9c9ff318787b
C08 | sha | T5\cl746_rulings_2158_supp07_walk\RULINGS_2026-11-28_2158_supp07.md | 2161cb09e211a835d8497c70560ddf336b71ec36bb9d8e29955b612682140d3f
C09 | sha | T5\cl746_rulings_2158_supp07_walk\RULINGS_2026-11-28_2209_supp07.md | d3cbb8616db791ca5d4c1f0b382aa4b346c3191af0b1ae5f8088cfb14b40c944
C10 | sha | T5\cl746_rulings_2158_supp07_walk\RULINGS_2026-11-28_2217_supp07.md | ad0af2fe8484a43334a159654e63a489f7cea26bc0f90e112aafd5cd400ec0e2
C11 | sha | T5\cl746_rulings_2158_supp07_walk\RULINGS_2026-11-28_2224_supp07.md | e919977980d288d2c71eaac18322970efd9e51c95e830614eab594122fda2e6f
C12 | sha | T5\cl748_stage0_feasibility_stop\RULINGS_2026-11-28_2240_stage0_stop.md | 21a308aff27ece44aad41173b5c2b94e90357ef4cfd360c21f4b144a2a5a11dd
C13 | sha | T5\cl748_stage0_feasibility_stop\RULINGS_2026-11-28_2256_signature_and_corrections.md | 51bd3b11cb5dbb0793646be9ae2bdd4f2543c0e42c6bf84cd1c9498168f1cc49
C14 | sha | T5\cl750_neff_recompute\RULINGS_2026-11-28_2319.md | 72607f2b314aec0aa47c127772f6858e77240476947e955d8aaff7b928833123
C15 | sha | T5\cl750_neff_recompute\GATE_SUPP05_SUPP06_AND_RULINGS_2332.md | d743863ffed62d5280cc6cf64a1b6ca55e0a8785ba93f30300775b08b84e73a4
C16 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\COVERAGE_STAGE0_REAL.md | edd738932c7332428eaade5a7586a18b3d2e1ae6364937e6142ad44733cec38b
C17 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\NEFF_BY_RECORDING.md | 76858092ed1823e62596e4380751777f5f654849acae26b9bd2d8926daaffd83
C18 | sha | T5\cl750_neff_recompute\recompute_neff_run1.txt | 1e7e953b62d692c822da43f84559ac8166f2b40109e2f1add27b7e118a32a8a6
C19 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_6.md | e539fe97c945d0b278310effb86e4eba21a6f62e423ec21cb3dcc54302186dde
C20 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128.md | b20a1e6be8598fc46bc7d7a36ae74c4ab269a4b22a4efbe58b0d4a73e52e4a2f
C21 | sha | T5\cl734_cl733_final_check_gate_and_design_r6\DESIGN_PLANTED_SIGNAL_20261128_r6.md | 06b49e3d5d986c9fe873b6896bc7be6bd9861738c3fc7d2451ea54a2689ff1e5
C22 | sha | T5\cl739_v1_3_and_stage0_dispatch\stage0_real_output\STAGE0_REAL_NOTE.md | fa4b51195e748e615f1bf301c2584728ef26517044162f32daf2b41646950574
C23 | sha | T5\cl748_stage0_feasibility_stop\check_stage0_coverage_run1.txt | eb3db104c6c9ea4a0fcc225d6bef3587b7615c8657853c80795f1ea108145c3b
C24 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\WALK_SUPP07_QUANTITIES.md | 17e1ca9452126b16e03475bc8df010d3a2ef4ee0ec608174c4f0d782abd515fb
C25 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r2\code\cl162\run_planted.py | 4284b00de341d3b4c036205d7d67557d815d1620f11391726d7c2d60ea4db4bb
C26 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r2\code\cl162\planted.py | ecec6b75b43ae2ca20b370277a640bc4948647bf1ca4ab8759bb46ff71bf46a7
```
