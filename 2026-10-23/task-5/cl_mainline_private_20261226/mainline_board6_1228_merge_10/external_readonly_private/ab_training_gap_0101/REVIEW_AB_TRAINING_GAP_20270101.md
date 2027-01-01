# AutoBot WOMD 机制读取为何停在 training-gap

Tier 1 - 内部技术复盘。把核验缺口当成策略无效会改写论文判断，须用实发程序、原签方法和反例纠正。[N01]
Action: none

2027 年 1 月 1 日，台北。按 cl635 现行研究说明、核验规则 v4 和复核工具 v6，限负责人和主线总表。核对输入为本机实发软件、退出回执与已签设计。输出为本说明、[候选差异](AB_TRAINING_PROOF_r2.patch)及[算术记录](ARITHMETIC_r2.txt)。没有把差异装入任何作业，没有请求或读取标签。[C01][C12][C13][C14][C15][C16][N01]

## 结论与处置

**本次停点归入数值核验。** 不能据此给机制判负，也不能据此认定权重误差超过门槛。已复现旧程序会拒绝最优权重。实跑触发的是哪一组权重，旧异常丢掉了定位信息。先保持原估计量、权重、公开判据和读取次数，针对核验器修补。暂不重读。[C01][C04][C05][C09][C16][N01]

- 退出记录 [private receipt] 显示 19:30:41 退出 1。seed_main.py 423–429 逐颗完成后才调用 finish。ab_collect_r2.py 467–472 已过三颗齐备及共同窗检查。没有三份机制件和汇总，外部历史没有逐颗退出行。进程内已存在逐窗量，不能推论没算过任何结果。[C01][C02][C03][C04]
- packet_fields_j.py 239–245 在四折的可换窗上取训练输入，292–301 保留分组、臂及缺口，326–335 在内存整理失败索引。476–480 先核 15 份记录、每份两种分组、每种五臂，再判 training-gap。报错在第二处，说明 150 项中至少一项未证到阈值。该调用没有进入后面的 2,000 次重抽、机制汇总或补充 04。旧程序只抛出同一字符串，没有转出失败索引。[C01][C03][C04][C05]
- weights_i.py 31–58 的求解器结束条件按目标变化判断，60–86 为原继承和权重规则。training_j.py 77–88、276–301、341–391 另做严格核验，已含改进方向的后备步骤。没有证据把这次停点直接归为“没换起点”或“矩阵奇异”。[C05][C06][C07]

## 为什么好解也会被挡住

设 F(w) 是提交权重在训练窗的平均距离误差，F* 是非负权重最小误差。原程序用向上包住 F(w) 的 U 和最优误差的下界 L 判断。恒有 0 ≤ F(w) − F* ≤ U − L。右端超过 0.001 mm 只说明这次证明太宽。补充 03 性质 24 要求每套训练拟合满足这个上限。补充 02 第 49 行的 10⁻⁶ mm 管继承，另有首读增量核对，三者不能替换。[C05][C06][C08][C09][N02]

**可手算的反例。** 一列位移为 (1,0)，其余列为零。30 帧中前 10 帧目标横坐标为 1，后 20 帧为 2，纵坐标都为零。F(w) = (|1−w| + 2|2−w|)/3。中位数 w=2 唯一最优，F*=1/3。此时旧核验把零残差帧的方向设成零，另一组为 −1。列内积为负，原投影不补它，得到的下界截为零。改取前组 −1、后组 +1/2，逐帧长度不超过 1，列内积恰为零，下界正好 1/3。即便 w 只偏离 2 一点点，残差都非零，旧方向仍可能很松。[C05][C06][C16][N02]

| 同一算例 | 原缺口 mm | 改进后缺口 mm | 判断 |
|---|---:|---:|---|
| 手给最优权重 2 | 0.333333 | 3.69×10⁻¹³ | 通过 |
| 原拟合函数返回约 1.999999999999926 | 0.176049 | 3.94×10⁻¹³ | 通过 |
| 故意给较差权重 1.9 | 0.209383 | 0.033333 | 仍拒绝，另有更优可行权重的严格证明 |

原拟合函数的两套分组、五臂有十次同构判断。修补前十次均未过，修补后均通过，训练权重与预测逐字节相同。它们来自同一道数学手例，只证明这种失效机制存在。没有在真实任务上确认由哪一臂或哪类残差触发。[C15][C16][N02]

## 修补的边界

1. 原核验已过的臂原样返回。仅在原核验失败时，用平滑距离构造另一组方向。平滑结果不进入正式评分，候选权重不替换提交权重。程序在原二进制列上精确投影，核每帧范数不超过一，所有非负列内积不大于零。由此原逆矩阵路线的正内积扣款严格为零。按各组原窗数合并，只用更高的有效下界。原 0.001 mm 门槛不动。[C05][C06][C08][C09][C15][N02]
2. 独立反查有没有更好的可行解。只在候选权重非负且有限时，用原误差向外取界，按组累计“原解下端减候选上端”的正部，分母仍为所有训练窗。各组权重可分别选择，故这是可证明的优化不足下限。超出 0.001 mm 记为 improvable，须检查原求解器。若原权重通过改进后的证书，原来挡住它的就是下界。其余仍拒绝，记为 unproved。失败只给私域异常补种子序号、折、分组、臂和类别，不打印逐窗值、权重、目标或策略收益。[C08][C09][C15][N02]
3. 以 r2 差异为准，目标为实发包合并后的两份源码。仅作审阅。原签 R5 保持原样。原岗若接入，须按实际改后程序重新绑定，不能沿用旧程序摘要。现有核对只覆盖算法手例和语法，未实测部署后的时间、完整入口或真实数据。NDPNet 同样调用 pkt.mechanism，不由此推断其实际结果，也不改在跑作业。[C04][C05][C12][C13][C14][C15][C16][C17][N01]
4. [private receipt] 停在训练核验，超出 15:06 裁定限定的首读增量核对。旧批准限一次，不能据此重启。若要再取真实目标，由负责人就这个具体停点另行批准。建议在原域用现有替身入口验证修补后再决定。若本格不再取目标，保留已核首读与独立拆分，把本次机制格写作核验未通过，不能填零。[C01][C10][C11][N01]

```claims
C01 | sha | WITHHELD_INPUTS/record_016 | bc2582991a7e61aa51b3dd8b9e13a5dd12bc5ed388c3b63e97b91461c0cde73e
C02 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\evo20_r5\seed_main.py | f968b80d9950b79593a68af78d6ebd36cc67d24055b11d2f938a3cb618fcfed8
C03 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\ab_collect_r2.py | 5c39452719f0fb323250ec3a21f3a1fb5f0e82b47b0949fb73c65942c43af612
C04 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\aim_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\packet_fields_j.py | 2566e525fea340c2e40d15edd4802ee840f90ebc6e9e39a05e1e14377bfb7e0c
C05 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\aim_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\fast30p\train30p\training_j.py | 3eaf56ed1680941c133bfb099ef8bfdd9d28024adf0e58e3cbc7420d513c8c2a
C06 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1329_keyan11\primary_29a\plane_29d_r2\plane_29d.py | 76d30b76a7593dbb38bc03bac84b554d1e018d870929d15250cad2ccfc352555
C07 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\weights_i.py | 08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906
C08 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C09 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C10 | sha | T5\cl_mainline_second_use_20261226\p12_walk_20270101\external_readonly_reviews\RULING_P12_BREAK_RULE_20270101.md | 80ae82d4c9dee02b60d9b9db82cad717c071931bf6ab1e9d61babbfeb2ede861
C11 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\evo20_r5\USER_RELEASE_RULING.md | d3bac1e24914845cfae6498fdc2da89dfff15c725f92b081f7d6f6e29d464456
C12 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\evo20_r5\measured_next.py | ce4991745467031decf98dd34c87546da524fa46fd53b270586cfd9ebf510eb1
C13 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\evo20_r5\CODE_MANIFEST.json | 63386c1710ab2cf3e14d4d481d6cc552047c7abb04013708e194cb18f704a83b
C14 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\P12_AB_31F_SOFTWARE.tar.gz | 173f5e1bbfc53fa433c34af3b59b695d3b5f5bfe7fc6955b81ded5840892ac99
C15 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\ab_training_gap_0101\AB_TRAINING_PROOF_r2.patch | ef615e587b4c20e07c1b42408936222569eef4b5f9d9e09ec6c7aa1b236c01b0
C16 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\ab_training_gap_0101\ARITHMETIC_r2.txt | 44af13d95fe7d352b2af9cc17d20cb8182580f183cca961bb09f9dbc45599ae9
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\first_read\rev\job29r2.py | 6946d07023f28032cda8dd852680bf5dad39d847d31e16718341ce30dd14c709
N01 | nocode | Internal review only. No execution order, change to a live process or permission to access data.
N02 | nocode | Algebra, fixed arithmetic example, inference limits and suggested numerical procedure. No claim about actual failing fold.
```
