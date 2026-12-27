# 补充 CL1017-27：现在交付生产放行包；补一项 Top-1 读数；118 两张卡改成服务器端自动接续 [C01]

Tier 1 - 判错的代价是生产在原因未查明时开跑、要作废，或卡在等人时空着；恢复途径：生产只在统筹放行件到位、双精度判别全过后才起，判据不改 [N01]。
Action: run [C02]

写于 2026-12-12 15:15，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md` 的「MTR nuPlan 执行会话」[C01]。

## 0 统筹已读的结果

- 核对链判定：K5、K6、K7 过不了 1 mm 坐标线，K1、K2、K3、K8 通过，严格确定性定为关 [C03]。
- 折线选择的判别 J1 到 J5 没有全过：J1、J2 过，J3、J4、J5 不过。强制用同一折线选择后，残差最大 0.1135 mm（K5）和 0.1421 mm（K6a）[C04]。
- 双精度判别 14:54 已在 118 GPU1 上起跑 [C05]。
- 设计第 10.3 节第 6 条：原因查明前，这几项比较不进科学解读；正式装批的任何改动由负责人裁 [C06]。

## 1 现在做

1. **交生产放行包：** 06 的正式账本与证书，在 118 上跑，用已验收的程序与开发集输入。内容照补充 21 第 1 节：程序与作业摘要、卡的安排、存储位置、读回验收、退出记录。附你的验收计划 [C07]。
   - 一颗种子的两份账本放在同一张卡上，直到 K4 通过 [C08]。
2. **补一项 Top-1 读数：** 用已存的 K5、K6a、K6b、K7 账本，在 CPU 上算 Top-1 轨迹前 30 帧的逐动作差，报：
   - 超过 0.1 mm 的数目；
   - 超过 1 mm 的数目；
   - 最大值。

   这正是登记读数用的那条轨迹 [C09]。不读标签 [N01]。
3. **双精度判别补上 K7：** 跑完当前这一轮后，把 K7 里超过 0.1 mm 的动作，按同一份判据 F1 到 F5 再跑一轮 [C05]。

## 2 118 两张卡改成服务器端自动接续（tmux 或 setsid，不靠本机）

- **GPU1：**
  1. 双精度判别跑完，判定程序出结果。
  2. 同时满足以下三条，才起 06 生产：
     - F1 到 F5 全部通过；
     - 统筹的生产放行件已放到 118 上的约定位置；
     - 卡上没有进程。
  3. 任一条不满足，就停下报告。判据与界限一律不改 [C05][N01]。
- **GPU0：**
  1. 等 DenseTNT 08 离开 GPU0。用原来那个"空卡才启动"的条件：连续两次读数无进程 [C08]。
  2. 用原程序与原作业 `jobs/checks_gpu0` 起 K4，跑完判定 [C08]。
  3. K4 通过，就在生产放行件允许的范围内把下一颗种子放上 GPU0；不通过，两卡各跑各的种子 [C08]。
- **交付：** 自动接续的脚本先在 118 上用替身演练。演练要覆盖：判别不过时不起生产、没有放行件时不起、卡没空时只等。脚本摘要连同演练结果一起交 [N01]。

## 3 不变

- 不读标签，不改判据、界限、窗口与装批 [N01]。
- 共卡规则只适用于负责人说的那张卡 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl783_mtr_design_r10
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | cad55aac5b562b58c556d9511e1d203d6f31f3332a1fab269042aa7a28c5d2ab
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\ledger_4090_r2.py | 6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e
C03 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^FAIL K[567] | exactly 3
C04 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\noise_read_30_out.txt | regex C-A (0\.1135\|0\.1421) | exactly 2
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\PLAN_DIAG_FLOAT64_r2.md | 6309b7c3a3ebd52d8e98ef45e5d81af36149dad0921faf5fbc8e098987b73541
C06 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 298 | contains "If the coordinate line fails, the comparison does not enter scientific reading until the cause is found"
C07 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | aa6112f5b565a8c8ab63d6ec0cdf54217ead4e07ca3742673ca9a53d6e98c2f4
C08 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 19 | contains "K4 要等 DenseTNT 08 训练结束、GPU0 空出来后补跑"
C09 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 295 | contains "e(a) uses the Top-1 query trajectories of the two passes over the 30 scoring frames"
N01 | nocode | coordinator's instructions
```
