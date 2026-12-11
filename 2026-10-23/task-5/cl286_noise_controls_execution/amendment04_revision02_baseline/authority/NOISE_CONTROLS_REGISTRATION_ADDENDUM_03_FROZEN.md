# 噪声对照登记 v1.0 补充说明 03（冻结版）

**冻结于 2026-11-19 16:59（UTC+08:00）**，依据用户 16:58 的裁定（`cl336_rulings_rounds25_26\RULINGS_2026-11-19_1658_addendum03_freeze.md`）。正文与草稿 v0.2（`c2b6b99cbce49045e35f4eac4e027e3a11f6a0407b2c842aa2fb2939e6f59b3f`）相同，只有两处机械改动：本标题与本段；第二节批准栏的 [time] 填为用户 16:44 确认措辞的时间。下文首段“本稿待独立复审……”记录的是起草时的状态：独立复审（`cl339_review_cl337`）、消解核对（`cl342_resolution_check_cl337`）与审查方最终把关（`cl345_gate_cl337_final`）均已完成。

本稿写于 2026-11-19，在 CL286 八道无标签闸门通过、正幅预测逐文件封存、14:36（UTC+08:00）签署代码冻结记录之后，在第一次噪声对照真值读取之前。封存核对于 14:21:49 结束，14:36 是签署时间。此时真值读取为 0 次。本稿待独立复审、审查方把关与用户裁定冻结，须先打时间戳、完成代码修订及重新冻结，再另行派发真值阶段。 `CODE_FREEZE_CL286.md:3–5` · `CODE_FREEZE_CL286.md:306–318` · `REPORT_CL286.md:19–23` · `RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:55–59` · `RULINGS_2026-11-19_1553_option_C_and_round27.md:18–22` · `DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md:11`

本补充落实第 25 轮裁定与方案 C，只改论文判读并加算同一扰动目标上的迁移对照。实验定义、幅度、随机流、已封存预测与数值门槛照旧。适用对象为 nuPlan 三颗正式种子 20261006、20261007、20261008。 `RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:33–43` · `RULINGS_2026-11-19_1553_option_C_and_round27.md:12–17` · `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:22` · `DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md:86–92`

## 一、等搜索次数的平移对照

在 δ=0.1 m，对每颗种子分别取 N1 的 ρ=P̄/H̄ 与 N1b 的 ρ_b=P̄_b/H̄。P̄ 是逐窗取最大收益并以零为下限后所得的总体均值，H̄ 是同一总体的正式替换提升空间均值。带一律标为 “nominal 98.75%”。两个方法、三颗种子的六条所需带中任一缺失或为 NA，只报数值。六条齐备时依次如下。 `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` · `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39–49` · `RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:35–38` · `response_fable52/RESPONSE_ROUND25.md:3–14` · `DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md:52–61`

**高分支。** 任一方法三颗种子的带下端均 l>0.50 即成立；l=0.50 不算。用下句，将方括号替为达标的方法，两者均达标则分别指明。并列另一方法逐种子的 ρ 与带。 `response_fable52/RESPONSE_ROUND25.md:5` · `response_codex/RESPONSE_ROUND25.md:3–5` · `RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:35–38`

> For each of the three checkpoints, the best of 14L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits).

`response_fable52/RESPONSE_ROUND25.md:5`

若仅 N1b 达标，附以下限定。 `response_fable52/RESPONSE_ROUND25.md:13` · `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:43` · `DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md:61`

> If only N1b qualifies as high, its √14-larger displacement prevents attributing the contrast to direction count.

`response_fable52/RESPONSE_ROUND25.md:13`

**低分支。** 高分支不成立，且两个方法各自三颗种子的带上端均 u≤0.20 时，采用下句；u=0.20 算通过。其余只报两种方法的数值。更大幅度的曲线及候选数对齐版均无论文句门槛。 `response_fable52/RESPONSE_ROUND25.md:5–7` · `response_codex/RESPONSE_ROUND25.md:5` · `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:49` · `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:92` · `SPEC_CL286_v0_3.md:161–164` · `SPEC_CL286_v0_3.md:204`

> With the same number of tries, 0.1 m translations of one object or of all objects together yield at most one fifth of mean H for each of the three checkpoints (nominal 98.75% upper limits).

`response_fable52/RESPONSE_ROUND25.md:6`

## 二、重测与同一扰动目标上的入向迁移

**第 1 步（冻结版第 0 步）。** N2 零幅全账本逐动作逐位一致，且三颗种子各自的点值 R(0.01 m)≥R(0.1 m)。等号通过。前提不满足或必需的 R 点值缺失即停止判读，照实报告并查原因。N1/N1b 的零幅按补充 01 的 R 门执行。 `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:96` · `NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:19–20` · `SPEC_CL286_v0_3.md:205` · `PACKET_ROUND25.md:55–58` · `response_codex/RESPONSE_ROUND25.md:11` · `DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md:65`

**第 1a 步（方案 C）。** 对每一目标种子 B 和每一 ε∈{0.01, 0.1} m，取另外两颗来源种子 A、C 在各自**原账本**的逐窗赢家。同窗的合法替换收益最大且为正才选，正收益并列先按被替换槽号、再按换入 ID 的 UTF-8 字节序；正式弃权的窗（含 L=0）给 0。将选定的原动作以同一身份在 B 的 ε 扰动账本上兑现，保留 D′=J_B(S0′)−J_B(该动作) 的符号。缺记录或缺动作键不能当作弃权。 `RULINGS_2026-11-19_1553_option_C_and_round27.md:12–17` · `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:32–33` · `SPEC_CL286_v0_3.md:165` · `cl168_cross.py:141–147` · `cl168_cross.py:167–185` · `cl168_cross.py:223–245` · `DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md:66–80`

令 M 为窗→录制→车日的三级等权均值。对同一全体可评分窗，H̄′_B(ε)=M(H′_B)，H̄_B=M(H_B)。对每个来源分别算 Q′_A=M(D′_B(a_A))/H̄′_B、Q′_C=M(D′_B(a_C))/H̄′_B。T′_B(ε)=(Q′_A+Q′_C)/2；S′_B(ε)=[R_B(ε)−T′_B(ε)]/[1−T′_B(ε)]。R 的分子仍取 B 自己的原赢家。原有 T_B 的两条入向比仍在 B 的原账本上兑现、各除 H̄_B；原有 S_B 仍用 R_B(0.1 m)。 `RULINGS_2026-11-19_1553_option_C_and_round27.md:12–17` · `PACKET_ROUND25.md:25–29` · `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` · `SPEC_CL286_v0_3.md:165` · `SPEC_CL286_v0_3.md:194–197`

逐种子、逐幅度列 H̄′_B(ε)/H̄_B 的点值。两个幅度的 T′、S′ 都报点值与带。只有 0.1 m 的 S、S′ 进入第 2–5 支；0.01 m 新增量只报数值与带，原有 R(0.01 m) 仍用于第 1 步。1−R、T、R−T 可照列数值，不给这些差值指派可识别的成分。 `RULINGS_2026-11-19_1553_option_C_and_round27.md:12–17` · `DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md:65–80` · `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93–103` · `SPEC_CL286_v0_3.md:197`

原量与新增比值共用一批城市分层车日索引（种子 20261021，10,000 次），每次重抽保留日重数，重算各均值、各自的比、两个入向比的平均和归一化对比。名义 98.75% 带取逐抽值的线性百分位 0.00625、0.99375。仅依赖零分母或缺失输入的点值或该次重抽记 NA。T′=1 使相应 S′ 无定义；H̄′=0 使该目标幅度的 R、T′ 及依赖它们的量无定义。H̄=0 时提升空间比 H̄′/H̄ 无定义。任何一次必需重抽无定义则该量的整带为 NA；保留已定义点值与其他量。nuPlan 核实实测 H̄′=0 时按 CL286 的包装停止条款报告。 `NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:40–43` · `SPEC_CL286_v0_3.md:194–197` · `SPEC_CL286_v0_3.md:223` · `RULINGS_2026-11-19_1553_option_C_and_round27.md:13–17` · `DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md:72–80`

**第 2 支，优先判。** 第 1 步通过后，任一颗种子的 S 或 S′ 有定义的上端 u<0，即仅报该种子的 R 低于触发分支的迁移参照（S 对 T，S′ 对 T′），并调查原因，到此为止。另一颗或另一种带为 NA 不能否定已知的负上端。u=0 不能触发。没有已知负上端而所需输入缺失时，只报数值，不因缺数跳到后支。 `RULINGS_2026-11-19_1553_option_C_and_round27.md:15–16` · `response_fable52/RESPONSE_ROUND25.md:32–37` · `PACKET_ROUND25.md:55–62` · `response_codex/RESPONSE_ROUND25.md:12` · `DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md:73–80`

第 1 步通过后，对每个负上端见证各输出下列相应英文句一次，将 `{B}` 换成该种子编号。依次处理 20261006、20261007、20261008；同一颗先 S 后 S′。仅 S′ 触发时只输出第二句。两句的批准时间由审查方在用户确认措辞后填写，批准栏为 `approved by the lead on 19 November 2026 at 16:44 (UTC+8)`。 `GATE_RECORD_CL337_REVIEW_AND_CL307.md:16–21` · `DISPATCH_CODEX_REVISE_CL337_v0_2.md:21` · `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:22`

> For checkpoint {B} at 0.1 m, the nominal 98.75% band for S has an upper limit below zero; this comparison indicates R below T and requires investigation.

> For checkpoint {B} at 0.1 m, the nominal 98.75% band for S′ has an upper limit below zero; this comparison indicates R below T′ and requires investigation.

`GATE_RECORD_CL337_REVIEW_AND_CL307.md:16–21` · `DISPATCH_CODEX_REVISE_CL337_v0_2.md:21`

**第 3 支。** 三颗种子各自的 S 与 S′ 六条带均 l≥0.80（含等号），采用下句。 `RULINGS_2026-11-19_1553_option_C_and_round27.md:15` · `response_fable52/RESPONSE_ROUND25.md:33`

> At the nominal 98.75% lower limits, each checkpoint's own winners keep at least 80% of their normalized excess over cross-seed transfer under a 0.1 m perturbation.

`response_fable52/RESPONSE_ROUND25.md:33`

**第 4 支。** 否则，六条带均 l≥0.50（含等号），采用下句。 `RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:39–42` · `RULINGS_2026-11-19_1553_option_C_and_round27.md:15` · `response_fable52/RESPONSE_ROUND25.md:34`

> At the nominal 98.75% lower limits, each checkpoint's own winners keep at least half of their normalized excess over cross-seed transfer under a 0.1 m perturbation.

`response_fable52/RESPONSE_ROUND25.md:33–34`

**第 5 支。** 否则，六条带均含零，且各自 u≤0.20，即各带均 l≤0≤u≤0.20（含端点），采用下句。 `RULINGS_2026-11-19_1553_option_C_and_round27.md:15` · `response_fable52/RESPONSE_ROUND25.md:35` · `response_codex/RESPONSE_ROUND25.md:15`

> Under a 0.1 m perturbation, each checkpoint's own winners retain no more than other seeds' winners transfer, to within 0.20 on the normalized scale.

`response_fable52/RESPONSE_ROUND25.md:35`

**第 6 支。** 其余只报数值。两个幅度都不作“数值偶然”的判断。 `RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:39–42` · `response_fable52/RESPONSE_ROUND25.md:36–38` · `DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md:79–80`

## 三、冻结原文的替换范围

冻结登记 §5 第 86 行末句中的“三颗种子同时满足”按具体量词读：高分支逐方法看三颗，第 2 支用任一已定义负上端，第 3–5 支两种对比均须三颗满足。第 89、90 行的论文句用第一节的英文；第 91 行的“其余”明确含任一所需带 NA。第 92 行限定幅度与方式的句子照旧。 `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86–92` · `RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:35–38` · `RULINGS_2026-11-19_1553_option_C_and_round27.md:15–16` · `response_fable52/RESPONSE_ROUND25.md:5–7`

冻结登记 §5 第 93 行仅替换公式后对“种子特有的那部分”的解释；T、S 原式保留。第 94 行的配对构造及第 95 行的分母规则扩及 T′、S′；第 95 行末句按第 2 支的已定义见证和第 3–5 支的全体门槛执行。第 96 行的前提保留，在其后插入第 1a 步。第 97 行整支（含括号中未在扰动目标上测迁移的前提）由第 2 支替换；第 98、99、100、101 行逐行由第 3、4、5、6 支替换。第 102 行的幅度许可取消；第 103 行保留数值记账，撤下对这些量的成分解释。§3 第 55–57 行已有的完整账本、包装方向和 R 的公式保留，第 1a 步是利用同一打分表另作的配对取数。 `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:55–57` · `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93–104` · `RULINGS_2026-11-19_1553_option_C_and_round27.md:12–17` · `DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md:65–80`

补充 01 §5 第 40 行末句的同批重抽量清单扩入 T′、S′；第 42 行的受影响量清单相应扩入两者。第 41 行的端点、第 43 行的三颗平均点值口径、§6 的十五次访问与落盘边界照旧。补充 01 其余各句与补充 02 的 U32 出处更正继续有效。 `NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:38–50` · `NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md:7–15` · `RULINGS_2026-11-19_1553_option_C_and_round27.md:13–17` · `DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md:88`

## 四、登记披露（核实稿英文原文）

### 17.2

> The packet requested one forecast per quantity. Codex’s intervals apply to individual seeds and Fable’s to the arithmetic mean of three, with a separate factor-of-1.3 check against the observed mean. Hit counts use those respective populations.

`VERIFY_AUDIT_MUSTS.md:83`

### 17.4

> The median candidate-bearing window had 38 candidates, and available development measurements included a 0.499 mm median seed-1 winner gap and legal deletion gains of 27.71 and 32.27 mm on seeds 1 and 2. The slot-order check observed no Top-1 changes under its own intervention. The original forecasts apply to N1 and N2, while N1b has a separate reviewer forecast, the same draw count and √14 times N1’s joint displacement at equal per-object amplitude.

`VERIFY_AUDIT_MUSTS.md:114`

### 18.1

> The action digest covers the four object arrays, including the trajectory mask. The map, map mask and prediction-target index require separate checks. Codex selected full N2 replay, and Fable prescribed it when the digest lacks complete model-input coverage.

`VERIFY_AUDIT_MUSTS.md:129`

### 18.2

> The tagged round trip includes later and partial batches because row permutations can change the candidate-count-matched maxima. Prefix fixtures check the first 32 draws per slot for N1 and the first 448 draws per window for N1b.

`VERIFY_AUDIT_MUSTS.md:144`

### 18.4

> The earlier highest-precision batch-position check on an intermediate checkpoint reached about 0.19 mm, and Stage 2 records a 0.187 mm batch-flip bound. An exceedance of 0.1 mm requires investigation before freeze. The changed-batch pass criterion remains at most 1 mm with identical Top-1.

`VERIFY_AUDIT_MUSTS.md:159`
