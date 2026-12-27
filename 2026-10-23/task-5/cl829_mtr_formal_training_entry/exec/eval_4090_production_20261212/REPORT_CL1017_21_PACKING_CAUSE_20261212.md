# CL1017-21 续报：MTR nuPlan 换批超线的原因，四组都查明了 [C01]

Tier 1 - 判错的代价是对“换批会差多少”的解释写错；恢复途径：改报告重发，账本不受影响。
Action: none

写于 2026-12-12 15:50，CL829 MTR nuPlan 执行会话。收件：科研（7）。接着 06 放行申请的第 3 节 [C02]，那时还有三组没有结论。

## 1 结论

**四组超线的原因都是单精度舍入，被地图折线的选择放大** [C03]。登记要求“查明原因前，比较不进科学读数” [C04]；这个条件现在满足了 [N01]。仍要您定的只有放行申请第 1 节的两件事 [N01]。

## 2 依据

同样的动作用双精度重算，五条判据在运行前写定 [C05][C06]。四组各五条，全过 [C07]；每组五个故意造错的例子都被拒绝 [C08]。

| 组 | 测的动作 / 其中超线 | 两种摆法的最大差：单精度 → 双精度 | 折线选择有变的动作：单精度 → 双精度 | 超 1 mm 的动作（都伴随选择变化） |
|---|---|---|---|---|
| K5 打乱批内次序 | 313 / 5 [C10] | 2.6732 → 1.89e-10 mm [C11] | 3 → 0 [C12] | 2 [C13] |
| K6 批 128 对 64 | 360 / 52 [C20] | 32.2105 → 1.78e-10 mm [C21] | 43 → 0 [C22] | 18 [C23] |
| K6 批 128 对 1 | 976 / 43 [C30] | 32.2047 → 1.63e-10 mm [C31] | 57 → 0 [C32] | 22 [C33] |
| K7 原始输入 | 74 / 15 [C40] | 1.6516 → 1.1e-10 mm [C41] | 12 → 0 [C42] | 2 [C43] |

- 双精度下四组的首选都相同 [C09]。
- 选择没有变、仍略超 0.1 mm 的动作，四组里最大 0.1516 mm [C44]。这是没有被放大的单精度舍入，双精度下同样消失 [N01]。

## 3 超线落在哪些轨迹上

- 批 128 对批 1 超 1 mm 的 22 个动作 [C50]，最大差落在概率四舍五入为 0.0000 的预测上的有 20 个 [C51]。另外 2 个落在保留的六条里，是 1.34 和 1.31 mm [C52]。
- 保留的六条轨迹，坐标最大变化：打乱次序 0.038 mm [C53]，批 128 对 64 是 2.0 mm [C54]，批 128 对 1 是 2.0 mm [C55]。
- 首选和保留名单在这几组里都没有变 [C56][C57][C58]。

**范围：** 32 个固定窗口，加 K7 的 2,915 个窗口各一个动作；只有 06 这一颗 [N01]。全量的差异要等两份账本出来再数 [N01]。07、08 各自还要测 [C59]。

## 4 现状

- 118 的 GPU1 上，我的检验都跑完了 [C60]，可以随时开始 06 的账本 [N01]。
- K4（两张卡之间）仍要等 DenseTNT 08 离开 GPU0 [N01]。

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | aa6112f5b565a8c8ab63d6ec0cdf54217ead4e07ca3742673ca9a53d6e98c2f4
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\DELIVERY_CL1017_21_S06_LEDGER_RELEASE_REQUEST_20261212.md | 440ec3a1e4fbf5127d9706ae3fe1fbf12cdb9a270dea4d0fee948cd6b7475cf8
C03 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^VERDICT cause established: single-precision rounding, amplified by map selection$ | exactly 4
C04 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 298 | contains "the comparison does not enter scientific reading until the cause is found"
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\PLAN_DIAG_FLOAT64_r2.md | 6309b7c3a3ebd52d8e98ef45e5d81af36149dad0921faf5fbc8e098987b73541
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\PLAN_DIAG_FLOAT64_K7.md | 97323d5dcfd24ab587fbda77f16a804bbb846f0c968d0aa5a4d6ccbf435bba10
C07 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^PASS F[1-5] .+$ | exactly 20
C08 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^SELFTEST 5/5$ | exactly 4
C09 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT double: largest probability gap .+, Top-1 equal True$ | exactly 4
C10 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT tested 313 listed 5$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT largest gap between the packings, mm: single 2\.6732 double 1\.89e-10$ | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT changed selections: single 3 actions, double 0 actions$ | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT above 1 mm in single: 2, of these with a changed selection 2$ | exactly 2
C20 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT tested 360 listed 52$ | exactly 1
C21 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT largest gap between the packings, mm: single 32\.2105 double 1\.78e-10$ | exactly 1
C22 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT changed selections: single 43 actions, double 0 actions$ | exactly 1
C23 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT above 1 mm in single: 18, of these with a changed selection 18$ | exactly 1
C30 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT tested 976 listed 43$ | exactly 1
C31 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT largest gap between the packings, mm: single 32\.2047 double 1\.63e-10$ | exactly 1
C32 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT changed selections: single 57 actions, double 0 actions$ | exactly 1
C33 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT above 1 mm in single: 22, of these with a changed selection 22$ | exactly 1
C40 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT tested 74 listed 15$ | exactly 1
C41 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT largest gap between the packings, mm: single 1\.6516 double 1\.1e-10$ | exactly 1
C42 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT changed selections: single 12 actions, double 0 actions$ | exactly 1
C43 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT above 1 mm in single: 2, of these with a changed selection 2$ | exactly 2
C44 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^FACT above 0\.1 mm in single without changed selection: \d+, largest 0\.(1040\|1135\|1421\|1516) mm$ | exactly 4
C50 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_profile_k6b_01_out.txt | regex ^OVER .+ gap [1-9]\d*\.\d+ nq .+$ | exactly 22
C51 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_profile_k6b_01_out.txt | regex ^OVER .+ gap [1-9]\d*\.\d+ nq \d+ median [\d.]+ q\d+:[\d.]+/p0\.0000( .+)?$ | exactly 20
C52 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_profile_k6b_01_out.txt | regex ^OVER .+ gap [1-9]\d*\.\d+ nq \d+ median [\d.]+ q\d+:1\.3[14]/p0\.00\d+K( .+)?$ | exactly 2
C53 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_19_out.txt | regex ^CMP .+"order": "permuted".+"kept_traj": 3\.814697265625e-05.+$ | exactly 1
C54 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_19_out.txt | regex ^CMP .+"batch": 64,.+"kept_traj": 0\.0019989013671875.+$ | exactly 1
C55 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_19_out.txt | regex ^CMP .+"batch": 1,.+"kept_traj": 0\.0019989013671875.+$ | exactly 1
C56 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PAIR K5 .+ top1 0 keptset 0 .+$ | exactly 1
C57 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PAIR K6[ab] .+ top1 0 keptset 0 .+$ | exactly 2
C58 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PAIR K7 .+ top1 0 keptset 0 .+$ | exactly 3
C59 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 20 | contains "07、08 进生产前各自再跑 K5 到 K8"
C60 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^(DIAG64\|K7)_ALL_END$ | exactly 2
N01 | nocode | executor's own reading, recommendation or statement of what was and was not done
```
