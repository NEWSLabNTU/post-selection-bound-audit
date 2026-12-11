# WOMD 补充说明 04 v0.14：冻结前要用户签收的原文（摘录）

由审查方用脚本从 `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_14.md`（SHA-256 `a17e5c2b403f1c3baa22237fd19a9a0c5e6b4d4602d65c16fe68bebed35648d4`）按行号原样摘出，未改一字。每段前的数字是正文行号。

## 一、五句英文论文句（C3）与未改动的三句

【220】   > For each of the three checkpoints, the best of 14L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits, treating scenarios as independent).

【224】   > If only N1b qualifies as high, its √14-larger displacement prevents attributing the contrast to direction count.

【228】   > With the same number of tries, 0.1 m translations of one object or of all objects together yield at most one fifth of mean H for each of the three checkpoints (nominal 98.75% upper limits, treating scenarios as independent).

【260】  > For checkpoint {B} at 0.1 m, the nominal 98.75% band for S has an upper limit below zero; this comparison indicates R below T and requires investigation.

【262】  > For checkpoint {B} at 0.1 m, the nominal 98.75% band for S′ has an upper limit below zero; this comparison indicates R below T′ and requires investigation.

【266】  > At the nominal 98.75% lower limits (treating scenarios as independent), each checkpoint's own winners keep at least 80% of their normalized excess over cross-seed transfer under a 0.1 m perturbation.

【270】  > At the nominal 98.75% lower limits (treating scenarios as independent), each checkpoint's own winners keep at least half of their normalized excess over cross-seed transfer under a 0.1 m perturbation.

【274】  > Under a 0.1 m perturbation, each checkpoint's own winners retain no more than other seeds' winners transfer, to within 0.20 on the normalized scale (nominal 98.75% bands, treating scenarios as independent).

## 二、三项选择所在的原文（C1、C2、C6）

【373】- **缺输出时的先后**（复审意见 10）：先报种子不合格（可用性门的结果与上面按通过颗数的规则）；通过的颗数够这条读法或预测用时，再看它所需的输入，按具体读数或预测自己用到的输入判可用性（解决核对 SHOULD 6）。恰好两颗通过时，合格的合并预测照判，包括只依赖点值的 P6、P7（点值与 Δ_W 有限即判）；某条读法只缺旁列的 98.75% 带时，保留有限的 95% 主读数，标"98.75% 带不可用"；P13、P14 缺带时的标签沿用"不判分：带不可用"（待确认 C1）。

【465】每条预测按它原问的事件判分。只判命中或不中，不算适当评分。原问的区间水平是 98.33% 的，判分时用同一张 20,000 行的矩阵另取一条 98.33% 的带（即 1 − 0.05 ÷ 3；两端 0.05 ÷ 6 与 1 − 0.05 ÷ 6），只用于给这些预测判分，不用于任何终点的状态或读法。按点值问的按点值判。"水平"一栏写"推定"的，是预测当时没有随它记下水平、按当时生效的规则推定的；这样的判分标为事后判分。P10–P12 各含三项，逐项判、逐项记不适用。P13、P14 写成时没有记录水平，当时生效的规则也没有给描述对比规定水平：水平记"没有记录"；在 95%（实际报告的带）与 98.75%（"另行提取的 98.75% 带（同一批行；用于 P13/P14 判分，并列于两个描述读法旁）"；标签照第 31 轮 Fable 回答第 159 行，用户 2026-11-20 10:47 裁定，P6）下各判一次，两者一致才记命中或不中，不一致记"取决于水平，不判分"（P13：95% 的带含 0 为命中，98.75% 的带不含 0 为不中；P14：98.75% 的带上端 < 0 为命中，95% 的带上端 ≥ 0 为不中；端点恰为 0 算含 0）。这条规则依据第 24 轮 Fable 5.2 的回答，用户 2026-11-19 12:22 裁定；Codex 的回答是不判分。带为 NA 时无法确定两个水平是否一致，记"不判分：带不可用"（第 31 轮 Fable 回答第 170 行；这是对 12:22 规则的补充，待确认）。P13、P14 判分的对象是合并量（依据：98.75% 带只给合并量，P6；待确认）。两份独立复审此前要求水平没有记录的预测不判分或标为事后判分（v0.4 复审第 9 条，v0.5 复审第 5 条）。P13、P14 依赖带；P15 只依赖点值，点值与 Δ_W 有限且至少两颗种子通过即判。

【540】8. **第 9、10 项的闸先于读真值**（用户 2026-11-20 10:47 裁定，P3.3；照第 31 轮 Fable 回答第 55 行）：CL308 规格（`cl308_womd_noise_controls_presealing\SPEC_CL308_v0_2.md`，v0.2，`5e17c74b63200563d022682f3b3bcd22d02fe2ac136e584b7d89c6e81d43c88b`）的第 9、10 项全部闸与核对（P、T、U、K、R、V、伪真值、封存）对三颗种子都有签收的通过回执、全部正幅预测封存并取 SHA 之后，才读任何一颗种子的评估真值。各闸的定义与容差照 CL308 规格，本补充说明不重抄、不改动。封存只须先于读真值（第 2 条原文不变）。

## 三、早先保留到冻结时过目的五项所在的原文

【595】- 用户 11-19 10:26：门槛类与区间水平类的选择先问 Codex 与 Fable。第 22 轮据此问了 `m_mm` 与第 7 项的带；两项按回答定（见第 9、10 项第 5 条与审查方的处理记录），冻结时由用户过目。

【614】用户 22:50 同意的是 v0.4 里写的五处改动。v0.5 按 Codex 的复审改了其中两处（窗口序号、候选数对齐版）并加了一处（真值读取的安排），见第 1–3 节；这三处须在冻结时由用户过目。

