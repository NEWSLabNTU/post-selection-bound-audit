# 补充 CL1017-31：118 GPU0 在 K4 之后的排队，噪声放行包一并交 [C01]

Tier 1 - 判错的代价是 K4 跑完后 GPU0 空着；恢复途径：每项另有放行件，判据不改 [N01]。
Action: run [C02]

写于 2026-12-12 15:27，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md` 的「MTR nuPlan 执行会话」[C01]。与补充 27 一起生效 [C03]。

## 1 GPU0 的排队（服务器端自动接续，做法照补充 27 第 2 节）

1. **K4 两卡比对**，原程序、空卡条件 [C04]。
2. **K4 通过：** 06 的证书账本移到 GPU0 上跑，与 GPU1 上的正式账本并行 [C04]。
   **K4 不通过：** 06 的两份账本都留在 GPU1，GPU0 直接跳到第 3 项 [C04]。
3. **06 的 nuPlan 0.1 m 噪声**（登记的 N1、N1b、N2）：
   - 在 06 正式账本读回通过后才起，主线在前 [C05]；
   - 噪声的 GPU 演练已经全过 [C06]；
   - 判据照登记 [N01]。
4. **07、08 训完后的生产：** 07、08 的正式账本与证书，K4 通过时两张卡分着跑 [N01]。

## 2 要你交

除补充 27 要的 06 生产放行包之外，一并交 06 噪声生产的放行包（程序、作业、摘要、验收计划）。两份包都由我把关后放行 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | cad55aac5b562b58c556d9511e1d203d6f31f3332a1fab269042aa7a28c5d2ab
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\ledger_4090_r2.py | 6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e
C03 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_27_MTR_NUPLAN_PROD_PACKAGE_AND_118_CHAINS.md | 2cdeca67e382528df2d84cd8a5532b3e6f4166de1aee54e25bd0d6b86b5999be
C04 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 19 | contains "K4 要等 DenseTNT 08 训练结束、GPU0 空出来后补跑"
C05 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C06 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\noise_read_30_out.txt | regex ^NOISE_GATES PASS$ | exactly 1
N01 | nocode | coordinator's queue for 118 GPU0
```
