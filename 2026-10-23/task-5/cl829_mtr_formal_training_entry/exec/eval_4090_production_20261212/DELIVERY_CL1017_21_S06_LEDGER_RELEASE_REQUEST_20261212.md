# CL1017-21 放行申请：MTR nuPlan 06 的两份账本，以及 4090 核对里超线的三项 [C01]

Tier 1 - 判错的代价是 06 的账本白跑约 13 小时；恢复途径：账本不读标签，改了程序或卡再跑一遍即可。
Action: none

写于 2026-12-12 15:09，CL829 MTR nuPlan 执行会话。收件：科研（7）。依据：补充 CL1017-20 [C02] 与 CL1017-21 [C01]。

## 1 请您定两件事

1. **是否放行 06 的正式账本和证书账本，都在 118 的 GPU1 上跑。** 我建议放行 [N01]。
2. **换批超线怎么处置。** 登记写明：坐标线不过，查明原因前这项比较不进科学读数，失败的比较保留，证书账本不升为登记账本，改正式的批要负责人定 [C03]。

验收表要求任何一项不过就停下来报您 [C04]。K5、K6、K7 没过 [C05]，所以我没有往下跑 [N01]。

## 2 核对结果（06，32 个固定窗口，18,832 个动作；K7 是全部 2,915 窗的原始输入）

| 项 | 结果 | 逐位相同 | 最大位置差 | 超 0.1 mm / 超 1 mm | 首选改变 |
|---|---|---|---|---|---|
| K2 重复前向，正式 [C06] | 过 | 18,832 | 0 | 0 / 0 | 0 |
| K2 重复前向，证书 [C07] | 过 | 18,832 | 0 | 0 / 0 | 0 |
| K3 严格开关，正式 [C08] | 过 | 18,832 | 0 | 0 / 0 | 0 |
| K3 严格开关，证书 [C09] | 过 | 18,832 | 0 | 0 / 0 | 0 |
| K5 打乱批内次序 [C10] | **不过** | 17,180 | 2.67 mm | 5 / 2 | 0 |
| K6 批 128 对 64 [C11] | **不过** | 687 | 32.2 mm | 52 / 18 | 0 |
| K6 批 128 对 1 [C12] | **不过** | 0 | 32.2 mm | 43 / 22 | 0 |
| K7 原始输入，单独对批内 [C13] | **不过** | 3 | 1.65 mm | 15 / 2 | 0 |

- **严格确定性：三颗都关** [C14]。按补充件的规则，开与不开逐位相同就不开 [C08][C09]。
- 标签字段换成合成内容，输出不变（K8 过）[C15]。
- **K4（两张卡之间）没做：** GPU0 上还有 DenseTNT 08 [C16]。在它做完之前，06 的两份账本都放 GPU1，符合“留在同一张卡”的规则 [N01]。

## 3 超线的原因：批 128 对批 1 已查明，另外几组还没有

| 组 | 原因检验的结论 |
|---|---|
| K6 批 128 对 1（正式对证书） | **查明：单精度舍入，被折线选择放大** [C50] |
| K5 打乱次序、K6 批 128 对 64 | 同一检验正在 GPU1 上跑 [C25]，约半小时 [N01] |
| K7 原始输入 | 没有做原因检验；前面两组跑完接着做 [N01] |

**机理：** MTR 解码时按距离挑一批地图折线。换批后距离有极小的舍入差，排在边上的折线会换，轨迹就跟着跳 [N01]。

**第一次检验没过。** 判据事先写定：每个超线动作都要有折线选择的变化 [C17]。三组都有例外，所以结论是“原因未查明” [C18][C19][C20]。
- 把两边的折线选择强制成一样，最大差从 32.2 mm 降到 0.1040 mm（批 128 对 1）[C21]、0.1421 mm（批 128 对 64）[C22]，从 2.67 mm 降到 0.1135 mm（打乱次序）[C23]。
- 剩下的略高于 0.1 mm 的调查线。我没有改判据，另写了第二次检验 [N01]。

**第二次检验：同样的动作用双精度重算，判据也事先写定 [C24]。批 128 对 1 这一组五条全过** [C51]：
- 测了 976 个动作，43 个超线动作都在内 [C52]。
- 两种打包的最大差，单精度 32.2 mm，双精度 1.63e-10 mm [C53]。
- 折线选择有变化的动作，单精度 57 个，双精度 0 个 [C54]。单精度下超 1 mm 的 22 个动作，全部伴随折线选择变化 [C55]。
- 五条判据各造了一个应当失败的例子，都被拒绝 [C56]。

**这件事对正式账本意味着什么：** 正式账本用单精度，折线选择踩在边上的动作，离双精度结果也可能差到厘米级。这组动作里两者距离的中位数是 0.0330 mm，最大 32.2 mm [C57]。这组动作特意收进了全部超线动作，不能当作整个账本的比例 [N01]。

**我为什么建议现在就放行：**
- 正式账本用的就是登记的批 128，重复前向逐位相同 [C06]。超线说的是“换一种批”时的差，正式账本里的数不会因此改变 [N01]。
- 登记的全量比较要有两份账本才做得了 [N01]。

## 4 06 的生产安排

| | 正式账本 | 证书账本 |
|---|---|---|
| 批 | 128 | 1 |
| 动作数 | 2,563,170 [C26] | 同左 |
| 实测速度 | 321.9 个动作/秒 [C27] | 66.0 个动作/秒 [C28] |
| 预计用时 | 约 2.2 小时 [N01] | 约 10.8 小时 [N01] |
| 预计大小 | 约 46 GB [N01] | 约 46 GB [N01] |
| 作业文件摘要 | `5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06` [C29] | `357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed` [C30] |

- **放行件里请写上这两个作业文件的摘要。** 启动工具会查放行件的摘要、它的 v6 回执和这两个摘要，缺一样就不生成启动脚本 [C31]。
- 作业文件与已跑过的核对作业相同，只改了名称、用途、窗口范围、三个输出与控制位置、放行路径和状态间隔 [C32]。
- 卡上有别人的进程时只等，不启动 [C33]。进程失败时用同一条命令接着跑，最多两次，已写好的分片核过摘要后保留 [C33]。
- 启动工具和接续逻辑用替身测过，17 项全过 [C34]。
- 两件事不能同时占 GPU1。放行到时原因检验若没跑完，我先停掉自己的检验，账本优先 [N01]。
- 07、08 进生产前，各自再跑 K5 到 K8 [C35]。

**附录要写的披露：** 06、07 用整卡 A100 训练，08 用 A100 的 MIG；三颗都在 RTX 4090 上评估；换批会让个别动作的轨迹差到厘米级，首选和保留的六条在 32 个窗口里都没变 [C01][C11][C12]。

## 5 补充 20 的其余几项：都写好并演练过

| 项 | 演练结果 |
|---|---|
| 第 12 项 计分程序 | 40/40 [C36] |
| 第 13 项 噪声前向 | 全部窗口的 CPU 检查过 [C37]；GPU 演练过：零噪声与正式账本 18,832 行全部相同 [C38]，0.1 m 噪声确实改变输出 [C48] |
| 第 14 项 Delta_MTR 锁定 | 过 [C39] |
| 第 15 项 策略与盲拟合 | 策略移植演练跑完 [C40]，MTR 专用的拒绝检查跑完 [C49]；盲拟合单元测试 35 项过 [C41]；两遍完整拟合都过 [C42]，产物只有绑定摘要这一个身份字段不同 [C43] |
| 留出输入构建 | 开发集全量重建过，自检 9/9 [C44]；没有放行件时拒绝，6/6 [C45] |
| 接标签 | 合成数据 55/55 [C46]；正式模式在 7b 放行前一律拒绝 [C47] |

## 6 还没做的

- **留出施加程序：** 盲拟合产物到“冻结动作包”这一步还没移植。接标签要用它的输出，演练里用的是合成的动作包 [N01]。我接着写这一件 [N01]。
- MTR 的 RANK 与 B10 两种回执的生成程序还没写 [N01]。
- 留出账本是否也算严格数值界，要在 7b 定。接标签程序现在不算；标签合上后补不了 [N01]。
- K4、07 和 08 的检查都还没做 [N01]。

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | aa6112f5b565a8c8ab63d6ec0cdf54217ead4e07ca3742673ca9a53d6e98c2f4
C02 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_20_MTR_NUPLAN_INPUTS_AND_PREP.md | fd62a9275a51a24be21ee714b0f857b22c3767ba89187ee5490a538955325608
C03 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 298 | contains "If the coordinate line fails, the comparison does not enter scientific reading until the cause is found, the failed comparison is kept, the certificate ledger is not promoted to the registered ledger, and any change of the formal packing is the owner's ruling."
C04 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 21 | contains "停下来报科研（7）"
C05 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^FAIL K[567] .+$ | exactly 3
C06 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PAIR K2f  equal 18832/18832 maxgap_m 0 max_abs traj 0 probs 0 top1 0 keptset 0 >0\.1mm 0 >1mm 0$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PAIR K2c  equal 18832/18832 maxgap_m 0 max_abs traj 0 probs 0 top1 0 keptset 0 >0\.1mm 0 >1mm 0$ | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PAIR K3f  equal 18832/18832 maxgap_m 0 max_abs traj 0 probs 0 top1 0 keptset 0 >0\.1mm 0 >1mm 0$ | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PAIR K3c  equal 18832/18832 maxgap_m 0 max_abs traj 0 probs 0 top1 0 keptset 0 >0\.1mm 0 >1mm 0$ | exactly 1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PAIR K5  equal 17180/18832 maxgap_m 0\.00267 .+ top1 0 keptset 0 >0\.1mm 5 >1mm 2$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PAIR K6a  equal 687/18832 maxgap_m 0\.0322 .+ top1 0 keptset 0 >0\.1mm 52 >1mm 18$ | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PAIR K6b  equal 0/18832 maxgap_m 0\.0322 .+ top1 0 keptset 0 >0\.1mm 43 >1mm 22$ | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PAIR K7 alone_vs_first_in_natural_batch equal 3/2915 maxgap_m 0\.00165 .+ top1 0 keptset 0 >0\.1mm 15 >1mm 2$ | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^VERDICT strict determinism for all three seeds = off$ | exactly 1
C15 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PASS K8 synthetic label fields change nothing$ | exactly 1
C16 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^VERDICT one seed may be split over both cards = open \(GPU0 not free yet\)$ | exactly 1
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\PLAN_DIAG_PACKING_r2.md | 97f84bc4ac9366c9a00833fdf3a6d9eedc8a2bcc32071fc4a9e1a7c924cd0a34
C18 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\noise_read_09_out.txt | regex ^VERDICT cause NOT established$ | exactly 1
C19 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\noise_read_28_out.txt | regex ^VERDICT cause NOT established$ | exactly 2
C20 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\noise_read_28_out.txt | regex ^JUDGE K[56]a?$ | exactly 2
C21 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\noise_read_09_out.txt | regex ^FACT largest gap mm: A-B 32\.2047  C-A 0\.1040  D-B 0\.1040$ | exactly 1
C22 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\noise_read_28_out.txt | regex ^FACT largest gap mm: A-B 32\.2105  C-A 0\.1421  D-B 0\.1421$ | exactly 1
C23 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\noise_read_28_out.txt | regex ^FACT largest gap mm: A-B 2\.6732  C-A 0\.1135  D-B 0\.1135$ | exactly 1
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\PLAN_DIAG_FLOAT64_r2.md | 6309b7c3a3ebd52d8e98ef45e5d81af36149dad0921faf5fbc8e098987b73541
C25 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_02_out.txt | regex ^PID 97945$ | exactly 1
C26 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\records\check_split_241_out.txt | regex ^\{"actions": 2563170, .+"windows": 2915.*$ | exactly 1
C27 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^JOB gpu1_formal_off_s06 actions 18832 seconds 86\.5 since_go 58\.5 rows/s 321\.9 .+$ | exactly 1
C28 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^JOB gpu1_cert_off_s06 actions 18832 seconds 312\.6 since_go 285\.4 rows/s 66\.0 .+$ | exactly 1
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\jobs\prod_s06_gpu1\prod_formal_s06.json | 5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\jobs\prod_s06_gpu1\prod_certificate_s06.json | 357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\make_prod_start_r2.py | 07ee5b6bdc2297330e41478d132ff8b1495be5821241298b76416160de3c1986
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\make_prod_jobs.py | 5fc8dc7c36e9f25c8ddd6277ca73e14cf3a460b573a1a10120d6067b085f07cc
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\chain_prod.sh | 92e586371b317c4368acac9fcdf7dc7be3305b91971b117e55e3adbb1c2444ee
C34 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\test_prod_start_03.txt | regex ^SUMMARY 17/17$ | exactly 1
C35 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 20 | contains "07、08 进生产前各自再跑 K5 到 K8"
C36 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6931_10.4.42.241\stdout.txt | regex ^REHEARSAL PASS 40/40 \[\]$ | exactly 1
C37 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\noise_read_30_out.txt | regex ^NOISE_ALL PASS .+$ | exactly 1
C38 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\noise_read_30_out.txt | regex ^PASS V zero N2 equals the formal ledger \{"equal": 18832, "rows": 18832, .+$ | exactly 1
C39 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6924_10.4.42.241\stdout.txt | regex ^RESULT PASS case pass \| overall PASS$ | exactly 1
C40 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6938_10.4.42.241\stdout.txt | regex ^WF31_CL1012_REHEARSAL_COMPLETE [0-9a-f]{64}$ | exactly 1
C41 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6947_10.4.42.241\stdout.txt | regex ^Ran 35 tests in 78\.636s$ | exactly 1
C42 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6954_10.4.42.241\stdout.txt | regex ^\{"all_pass": true, "failed": \[\]\}$ | exactly 2
C43 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_blindfit_20261212\records\compare_handoff_out.txt | regex ^COMPARE_HANDOFF PASS$ | exactly 1
C44 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\records\check_split_241_out.txt | regex ^SELFTEST 9/9$ | exactly 1
C45 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\records\test_refusals_01.txt | regex ^REFUSALS PASS 6/6$ | exactly 1
C46 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\records\rehearse_run_01_out.txt | regex ^SUMMARY 55/55$ | exactly 1
C47 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r1\code\join_mtr.py | 382 | contains "real mode is not released"
C48 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\noise_read_30_out.txt | regex ^PASS negative control: 0\.1 m N2 differs .+$ | exactly 1
C49 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6938_10.4.42.241\stdout.txt | regex ^MTR_CHECKS_COMPLETE$ | exactly 2
C50 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_read_11_out.txt | regex ^VERDICT cause established: single-precision rounding, amplified by map selection$ | exactly 1
C51 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_read_11_out.txt | regex ^PASS F[1-5] .+$ | exactly 5
C52 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_read_11_out.txt | regex ^FACT tested 976 listed 43$ | exactly 1
C53 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_read_11_out.txt | regex ^FACT largest gap between the packings, mm: single 32\.2047 double 1\.63e-10$ | exactly 1
C54 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_read_11_out.txt | regex ^FACT changed selections: single 57 actions, double 0 actions$ | exactly 1
C55 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_read_11_out.txt | regex ^FACT above 1 mm in single: 22, of these with a changed selection 22$ | exactly 1
C56 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_read_11_out.txt | regex ^SELFTEST 5/5$ | exactly 1
C57 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_read_11_out.txt | regex ^FACT distance of single from double, mm, (largest: first packing 32\.2068\|median: 0\.0330) .+$ | exactly 2
N01 | nocode | executor's own recommendation, estimate or statement of what was and was not done
```
