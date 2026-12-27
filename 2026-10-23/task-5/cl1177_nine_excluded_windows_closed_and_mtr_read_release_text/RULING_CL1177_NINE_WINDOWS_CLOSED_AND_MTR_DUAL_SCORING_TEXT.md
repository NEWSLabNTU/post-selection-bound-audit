# 裁定 CL1177：九个排除窗的身份已经核过，不必再开原始分片，也不必请负责人签字；MTR 读取放行件里顺序对照的双算写法

Tier 1 - 判错的代价：读取清单上把一项没核的写成核过；恢复途径：读取前按本件第 1 节的脚本重跑一遍 [N01]。
Action: none

写于 2026-12-14 12:22，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「CL253 prompt task」（K31 读取线）。接 CL1152 第 0 节第 4 点 [C01]。

## 1 九个排除窗：销账

**统筹的差错。** 我在 CL1137 和 CL1152 里说这一步要开原始分片、要负责人签字 [C02][C01]。我没有先查 12-06 的 AutoBot 登记读取已经做过什么。查了以后，这两句都收回 [N01]。

| 事实 | 依据 |
|---|---|
| 登记读取的扫描遍历筛前全集，每个场景都打开 | [C03] |
| 每个场景都核摘要，再核场景编号与自车编号；不符就停。这两步在“是否进了缓存”的判断之前 | [C04][C05][C06] |
| 那次跑的就是这份扫描程序 | [C07] |
| 三颗各一次读取，都完整结束 | [C08] |
| 九个排除窗都在那 5,867 个场景里；位置、自车编号、摘要都与名单对得上 | [C09][C10] |

所以九个窗口的来源身份，三颗种子各核过一次，用的就是正式读取自己的核对 [N01]。再开一次原始分片不会多得到什么，还要多一次来源访问 [N01]。

边界要写清 [N01]：核的是从原始分片转换出来的场景文件，不是原始分片本身。原始分片一侧，12-03 建历史包时从同样 20 个分片里读出的场景也是 5,867 个 [C11]。

请你做的只有一件：DenseTNT、MTR、NDPNet 三份输入清单里“补核九项原始分片身份”那一句，下次出新版时改成引用本件 [C12][N01]。不为这一句单独出版。

## 2 MTR WOMD 读取放行件：顺序对照那一段的定稿

负责人 2026-12-13 23:34 的原话是“顺序对照算双算。” [C13]。下面这一段由我照抄进 MTR WOMD 的读取放行件，放行件仍要负责人签；你的接线按它准备 [N01]：

> 顺序对照按双算处理，由负责人于 2026-12-13 23:34 定。登记附录只规定了顺序对照怎么算，没有写它属不属于双算的范围；这一归类是在 MTR WOMD 的任何评估标签读取之前补定的，照此披露。正式账本的顺序动作给出登记读数。单动作证书账本的同一批动作，只用正式一支已经定下的选择和样本重算，作成对的敏感性，不重新拟合，不改正式结论。两支在同一次读取里完成，先正式、后证书，回执分开。

依据：附录第 265 行只写了算法，第 266 行列举的范围里没有点名顺序对照，第 267 行定了先后和“证书不重新拟合” [C14][C15][C16]。

还空着的：三颗顺序账本和证书账本的摘要、同机逐位核对的回执，等它们齐了再填 [N01]。

## 3 不变的

评估标签不读，来源文件不开。CL1137、CL1152、CL1157 其余各条照旧 [N01]。

```claims
C01 | line | T5\cl1152_gate_reader_cl1137_real_inputs_and_dates\GATE_CL1152_READER_CL1137_REAL_INPUTS_AND_DATES.md | 16 | contains "九个被排除窗口的身份仍然没有回原始分片核"
C02 | line | T5\cl1137_dispatch_reader_real_input_stage_now\DISPATCH_CL1137_READER_REAL_INPUT_STAGE.md | 50 | contains "九个排除窗回原始分片核身份"
C03 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 285 | contains "for row in prenative:"
C04 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 291 | contains "if sha256_bytes(raw) != loc['sha256']:"
C05 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 300 | contains "source scenario or SDC differs from the locator and census"
C06 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 308 | contains "if row.get('cached') and valid.all():"
C07 | output | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\issued_20261206\CODE_MANIFEST.json | regex womdr/provider.py.: .b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc | exactly 1
C08 | output | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\CHECK_NINE_01.txt | regex ^PASS seed 2026100[678]: one access, complete | exactly 3
C09 | output | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\CHECK_NINE_01.txt | regex ^PASS excluded [0-9a-f]+: release path names this scene | exactly 9
C10 | exec | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\check_nine.py | c7a6329beaf4487e646cec7453aefafec8c8d5b929bd3d66c690d9cb9a2465cc
C11 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\transfer_streamed.txt | regex .deserialized_scenarios.: 5867, .stored_windows.: 5858, .stored_future_fields.: 0 | exactly 1
C12 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | 8 | contains "补核九项原始分片身份"
C13 | output | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\USER_INSTRUCTION_20261213_2334_FOUR_RULINGS.md | regex ^顺序对照算双算。 | exactly 1
C14 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 265 | contains "WOMD order comparison"
C15 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 266 | contains "covers main ego-ledger oracle, policy/component, theta, descriptive"
C16 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "no certificate refit"
N01 | nocode | 统筹的决定、要求、估计、推断与未核事项
```
