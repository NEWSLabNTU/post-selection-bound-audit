# CL1017-20 第 2 节交付：MTR nuPlan 训完后要用的程序都写好并演练过 [C01]

Tier 1 - 判错的代价是训完后的收尾当天停下来改程序；恢复途径：改程序重演，没有动过标签、正式账本和留出数据。
Action: none

写于 2026-12-12 15:56，CL829 MTR nuPlan 执行会话。收件：科研（7）。

## 1 要您看的一处

**留出表的 L 分档，我从 AutoBot 的 26 / 52 改成了 19 / 44。** 复用的施加代码 [C02] 把 26 / 52 写死在程序里，那是 14 槽的三分位。签过的计划要求用 MTR 自己的正 L 三分位 [C03]。31 槽的开发集上算出来就是 19 和 44，三档各 655、636、624 个窗口 [C04]，与策略流程里的常数相同 [C05]。我按 19 / 44 做了 [N01]；您若要留出表沿用 26 / 52，告诉我 [N01]。

Wayformer 也是 31 槽。它的留出若复用同一份代码，请那条线查一下这个常数；我没有去核 [N01]。

## 2 七样程序

| 项 | 程序 | 演练 |
|---|---|---|
| 第 12 项 计分 | [C10] | 40/40 [C11] |
| 第 13 项 噪声前向 | [C12] | CPU 检查全过 [C13]；GPU 上零噪声与正式账本 18,832 行全部相同 [C14] |
| 第 14 项 Delta_MTR 锁定 | [C15] | 过 [C16] |
| 第 15 项 第一轮策略 | [C17] | 演练跑完 [C18]，拒绝检查跑完 [C19] |
| 第 15 项 盲拟合 | [C20] | 两遍完整拟合都过 [C21]，产物对比过 [C22] |
| 留出输入构建 | [C23] | 自检 9/9 [C24]，拒绝 6/6 [C25] |
| 接标签 | [C26] | 55/55 [C27] |

各项的文件摘要在末尾的 claims 里 [N01]。第 13 项只演练了 32 个固定窗口 [N01]。

## 3 另外补的一样：留出施加

接标签要读一个“冻结动作包”。补充 20 没有点名这一步，我补上了 [C30]。它把盲拟合产物和第一轮定稿策略施加到窗口上，全程没有标签路径；正式模式现在一律拒绝 [C31]。

公式代码原样复用 AutoBot 的施加步骤，只改两处 [C32]：L 分档切点，以及封存件里检查点的字段名 [N01]。

**在真实开发集输入上** [C33]：
- 2,915 个窗口现算的特征，与已验收的特征表逐位相同 [C34]。
- 用 MTR 输入建的身份索引，与已验收的索引相同 [C35]。留出没有历史缓存，账本索引靠它 [N01]。

**在合成数据上，171 个窗口、三颗种子** [C36]：
- 盲拟合产物由真正的拟合入口生成，策略定稿取自第 15 项的演练 [N01]。
- 各臂、匹配名单和菜单，与另写的逐窗重算一致，六组全过 [C37]。六组是三颗种子各两套阈值，其中一套让每道门都只放行一部分窗口 [C38]。
- 故意改错参数或胜者编号，六种都被查出 [C39]。
- 配错文件、配错种子等 20 种情形都停下，不留下包 [C40]。
- 同一配置跑两次，以及换进程数，结果逐字节相同 [C41]。
- 接标签程序用这个包跑到了底，各臂误差与重算相差不到 1e-12 mm [C42]。

**前三次演练没过，都已查清：**
1. 第一次：只读边界之内找不到临时目录，正常运行也停了。程序已改 [C43]。
2. 第二次：M2 有 98 个窗口对不上 [C44]。错在我的核对脚本，它读到了循环里最后一个窗口的轴；施加程序的 M2 没有改 [N01]。
3. 第三次：个别窗口的动作对不上 [C45]。我把阈值正好取在某个窗口的分数上，最后一位的舍入就会翻转。第四次单列了这种情形，证实不同的窗口分数都恰好等于阈值 [C46]。真实拟合的阈值若也压在某个分数上，同样只有那个窗口会受影响 [N01]。

## 4 还没做的

- **开发集整程彩排：** 三颗真实种子从盲拟合、施加到接标签连着跑一遍，要等正式账本和盲拟合正式产物 [N01]。
- **留出描述表的读取程序没有写** [N01]。接标签时按动作存了误差标量，以后算这些表不必再开标签 [C47]。
- **第一轮的数值核对（B10）没有写完：** 登记的写回比较只用 07 [C48]，要等 07 的权重；排列和换批已在 4090 核对里对 06 测过 [N01]。
- 留出账本是否也算严格数值界，要在 7b 定 [N01]。

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_20_MTR_NUPLAN_INPUTS_AND_PREP.md | fd62a9275a51a24be21ee714b0f857b22c3767ba89187ee5490a538955325608
C02 | line | T5\cl965_heldout7b_apply_entry\exec\actions.py | 91 | contains "np.searchsorted([26, 52], excess"
C03 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 105 | contains "Carry D strata with label-free MTR positive-L type-7 terciles; L=0 separate."
C04 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6997_10.4.42.241\stdout.txt | regex ^CUTS terciles of positive L \[19\.0, 44\.0\]; windows per band L=0 / low / middle / high \[1000, 655, 636, 624\]; .+$ | exactly 1
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_policy31_20261212\r1\runtime\policy31\cl1012_r1\l_contract.py | 2 | contains "CUTS=(19, 44)"
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\candidate_manifest.json | 7846715b7076582b1b80ee78bf48f4be7454d3a7aa3d58e4a5f1d51e58ab4f2d
C11 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6931_10.4.42.241\stdout.txt | regex ^REHEARSAL PASS 40/40 \[\]$ | exactly 1
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\ledger_4090_r3.py | b98bcae8e26bd6cac6a4e3076601a4f3018590922f564bde8ed3f058c2f87865
C13 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\noise_read_30_out.txt | regex ^NOISE_ALL PASS .+$ | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\noise_read_30_out.txt | regex ^PASS V zero N2 equals the formal ledger \{"equal": 18832, "rows": 18832, .+$ | exactly 1
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\delta\delta_mtr_lock.py | d3d5cba62afcf58a692c9427fdfb954d6e21725a674359eeefd3e55fa401cec4
C16 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6924_10.4.42.241\stdout.txt | regex ^RESULT PASS case pass \| overall PASS$ | exactly 1
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_policy31_20261212\r1\runtime\RUNTIME_SHA256.txt | 2cdc5143b1cf11ec429b34fe8611bdcd57eb499642cbe0b3e5905f92550064e9
C18 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6938_10.4.42.241\stdout.txt | regex ^WF31_CL1012_REHEARSAL_COMPLETE [0-9a-f]{64}$ | exactly 1
C19 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6938_10.4.42.241\stdout.txt | regex ^MTR_CHECKS_COMPLETE$ | exactly 2
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_blindfit_20261212\r3\SHA256SUMS.txt | 681dc7efcd35c90aea42c31207939f7e771e13d79e33d2f13ad8bd14cc2e5eb9
C21 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6954_10.4.42.241\stdout.txt | regex ^\{"all_pass": true, "failed": \[\]\}$ | exactly 2
C22 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_blindfit_20261212\records\compare_handoff_out.txt | regex ^COMPARE_HANDOFF PASS$ | exactly 1
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\tools\build_inputs_split.py | a31b3664a37cfeb5489d67a877f0cc149584e36cd0a20f0757deec2687993dac
C24 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\records\check_split_241_out.txt | regex ^SELFTEST 9/9$ | exactly 1
C25 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\records\test_refusals_01.txt | regex ^REFUSALS PASS 6/6$ | exactly 1
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r1\code\SHA256SUMS | 8efb85b6c351071a30e6bef42ac03681d4df65b597586e81c8fee7b6db7fd7d0
C27 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\records\rehearse_run_01_out.txt | regex ^SUMMARY 55/55$ | exactly 1
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\SHA256SUMS | 6bf6a54d6730933f89e9f32461a689253c226ef4f5586158cb1f0cfb81c83012
C31 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7003_10.4.42.241\stdout.txt | regex ^PASS A9 refuses no_real rc 2: real mode is not released$ | exactly 1
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\DIFF_vs_cl965.diff | ab44d79fa1d8fa8c630a3a5d07163351d6cdb7a187c3aebd6d6909a36c44ecf8
C33 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6982_10.4.42.241\stdout.txt | regex ^RESULT: PASS$ | exactly 1
C34 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6982_10.4.42.241\stdout.txt | regex ^PASS A1 (x_o bit for bit \(59365, 43\)\|x_oi bit for bit \(2484681, 111\)\|row index\|H_cv geometry bit for bit\|anchor speed\|offsets\|windows, order, sizes 2915 windows, 1915 replaceable) ?$ | exactly 7
C35 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6982_10.4.42.241\stdout.txt | regex ^PASS A2 identity index equals the accepted cache index 2915 windows$ | exactly 1
C36 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7003_10.4.42.241\stdout.txt | regex ^WORLD windows 171 actions 15225 replaceable 117 cases 23$ | exactly 1
C37 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7003_10.4.42.241\stdout.txt | regex ^PASS A3 A4 A5 (good\|partial) seed 2026100[678] equals the window-by-window reference \{\}$ | exactly 6
C38 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7003_10.4.42.241\stdout.txt | regex ^PASS A3 partial: some replaceable windows act and some abstain, all seeds .+$ | exactly 1
C39 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7003_10.4.42.241\stdout.txt | regex ^PASS SELFTEST .+ is seen .+$ | exactly 6
C40 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7003_10.4.42.241\stdout.txt | regex ^PASS A9 refuses .+$ | exactly 20
C41 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7003_10.4.42.241\stdout.txt | regex ^PASS A10 .+$ | exactly 2
C42 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7003_10.4.42.241\stdout.txt | regex ^PASS A6 (good\|partial): window losses of the joined arms equal the reference largest difference [\d.]+e-13 mm$ | exactly 2
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\mtr_apply.py | 628121b392f1b7cdcd201ffbaa26823c5edc5257a3e3de057cf112282837a2c1
C44 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6990_10.4.42.241\stdout.txt | regex ^FAIL A3 A4 A5 seed 2026100[78] equals the window-by-window reference \{'M2': 98\}$ | exactly 2
C45 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6997_10.4.42.241\stdout.txt | regex ^FAIL A3 A4 A5 partial seed 2026100[78] equals the window-by-window reference .+$ | exactly 2
C46 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7003_10.4.42.241\stdout.txt | regex ^PASS A3 edge seed 2026100[678]: gates differ only where the score is the threshold [021] such windows$ | exactly 3
C47 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\ACCEPTANCE_PLAN_LABEL_JOIN_MTR.md | 5 | contains "以后的机制读数不必再开一次标签"
C48 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 130 | contains "MTR seed 20261007, compact versus in-place writeback on every replacement in the bound timing list."
N01 | nocode | executor's own statement of what was done, not done, not checked, or recommended
```
