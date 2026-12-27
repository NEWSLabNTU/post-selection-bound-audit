# 与施教授讨论前的结果摘记

Tier 1 - 核对两次已结束的正式运行及其已提交汇总，不作新的实验放行。
Action: none

**内部备忘，2026 年 12 月 22 日，台北。** 这份补记只含 AutoBot 和 Wayformer 的 WOMD 结果。取回四份原汇总，无新前向、真值读取或调参。两模型各三颗，种子编号为 06、07、08。主表与下文同信息对照每颗覆盖 5,858 个场景。K2 另取子集。结果暂限负责人内部，不改变原发布权限。〔[C01] 28–42 [C02] [C03] [C04] [C05] [C06] [C07] [C16] [C17] [C18] [C19]〕

**最值得讨论的变化**是原来只对 AutoBot 展示的方向对照，现在也有 Wayformer 的原配对区间。保留 N6 的出手窗和步长，沿预测残差的完整方向走，三秒平均误差分别再降 **0.520 和 0.198 mm**。因此选用哪条直接修正规则会改变换对象策略的剩余增量。两模型上 S 的点值仍高于该直接修正。没有 S 与该修正的直接配对带。〔[C02] [C07] [C24] [C25] [C28] 371、463〕

## 1　先报主结果，再报方向对照

正数为误差减少，单位 mm。S 为单换策略，C 为本域交叉拟合校准。W4 比较 N6 和 C，W2 比较 S 和 N6。Δ 为共同过门种子原生三秒平均误差的 1%。下表按原场景配对口径给出 95% 带。〔[C01] 28–42 [C02] [C03]〕

| 模型 | W4 主比较 | W2 关键次要 | Δ |
|---|---:|---:|---:|
| AutoBot | 15.406 [13.006, 17.788] | 1.209 [−0.574, 3.071] | 3.789 |
| Wayformer | 0.588 [0.203, 0.962] | 1.445 [0.828, 2.086] | 2.702 |

AutoBot 的 W2 方向未定，Wayformer 的 W2 为正。两者的区间上端均低于各自 Δ。AutoBot 的伴随 AF 带分别为 W4 [12.512, 18.209]、W2 [−0.986, 3.467]。这些结论限于两张 WOMD 表。AutoBot nuPlan 留出 W2 为 3.794，超过该域 Δ 3.185，日带 [1.981, 5.608]、双向聚类带 [1.755, 5.834] 均覆盖 Δ，必须同时呈现。带端点向外保留三位。〔[C01] 32–42 [C02] [C03]〕

| 模型 | M1−N6 原 95% | 同次 98.75% | S−M1 点值 | S−CG 点值 |
|---|---:|---:|---:|---:|
| AutoBot | +0.520 [0.258, 0.780] | [0.190, 0.851] | +0.689 | +2.309 |
| Wayformer | +0.198 [0.119, 0.279] | [0.095, 0.302] | +1.247 | +0.983 |

原配对项是 N6−M1。为方便阅读，表中反号并调换上下端点。M1 在 N6 出手窗内保留步长，把速度层主轴换成预测残差方向，零模长沿用原步。CG 直接修正输出，有自己的参数和门。最后两列仅取同一基线下的点值差，不能据此宣称动作选择的独立因果效应、统计等效或胜过全部直接修正。Wayformer 的 CG、M1、N6 对 C 分别为 1.050、0.786、0.588 mm，预定参照 N6 未在该格取得最高点值。〔[C02] [C07] [C10] 内 wf16/contrast.py 5–47、readers39/cl298_core.py 412–424 [C24] [C25] [C28] 106、371、463〕

## 2　同一批场景里多给一些换入候选，事后能多改善多少

每个模型分别取槽外候选至少 32 名的场景。D 为事后最优删除。U1 均匀抽一名换入者，再用真实未来选换出位置，计算对所有换入者的精确平均。U32 在窗内不放回抽取 32 名，事后择优，重复 100 次取均值。Uall 用全部候选。都从原生 Top-1 预测算三秒平均误差改善。允许弃权时保留不干预选项。〔[C08] 43–57 [C09] 76–92、164–190 [C10] 内 wf16/readers39/statistics_core.py、items18_k31.py [C11] 69〕

下表为**三个种子点值的算术平均**，是对已登记逐颗读数的复算，无新合并区间。〔[C04] [C05] [C20] [C21]〕

| 模型与场景数 | 允许弃权 | U1−D | U32−U1 | Uall−U32 | Uall−D |
|---|---|---:|---:|---:|---:|
| AutoBot，2,046 | 否 | −1.084 | +33.422 | +9.828 | +42.166 |
| AutoBot，2,046 | 是 | −0.285 | +32.576 | +9.828 | +42.119 |
| Wayformer，1,121 | 否 | −0.225 | +22.114 | +7.316 | +29.205 |
| Wayformer，1,121 | 是 | +0.167 | +21.709 | +7.316 | +29.192 |

**一个候选时，优势没有稳定出现。** 不允许弃权，六个 U1−D 点值都为负，AutoBot 三颗及 Wayformer 08 的 95% 带全负。允许弃权，六条带均含零。扩大候选范围的两步中，逐颗两个口径的原带均在零上。候选变多本就扩大事后择优范围，有意义的是增加了多少。不能把这个增加量解释为决策时可用的信息。〔[C04] [C05] [C08] [C20] [C21]〕

![两模型每颗的原始差值与区间](K2.png)

AutoBot 为 14 个槽位，Wayformer 为 31 个。32 名候选分别对应 448 和 992 种替换动作。两模型的支持不同，不能从这张图检验架构差异。也不能把这里的差值与全体场景上从 C 出发的 W2 相除作为兑现比例。〔[C08] [C09] [C10] [C20] [C21] [C26] [C27]〕

## 3　已经选定的动作能否迁移

Wayformer 的一个训练实例先看真实未来决定最好的原生替换。把该动作原样用于同场景的另一个训练实例，源端弃权记零。表中的分母为目的实例自己事后择优的平均改善，均按 5,858 个场景等权。决策时无法使用这种看过未来的源端选择。〔[C07] [C10] 内 wf16/item7.py 12、31–52、63–75、109–128 [C24] [C25]〕

| 源→目的 | 目的端自身上界 | 迁移改善及原 95% 带 | 改善与上界之比 |
|---|---:|---:|---:|
| 06→07 | 43.003 | 4.396 [1.853, 6.910] | 10.22% |
| 07→06 | 42.459 | 5.551 [3.175, 7.958] | 13.07% |
| 06→08 | 47.055 | 4.692 [1.867, 7.458] | 9.97% |
| 08→06 | 42.459 | 4.400 [1.885, 6.811] | 10.36% |
| 07→08 | 47.055 | 6.922 [4.068, 9.891] | 14.71% |
| 08→07 | 43.003 | 2.806 [0.104, 5.496] | 6.52% |

六条原 95% 带下端为正。按 98.75% 伴随带，08→07 变成 [−0.489, 6.174]。六个方向共用场景与三个模型实例，不能当作六次独立重复。这张表检验原生菜单的事后动作迁移，无法判定 S 和 N6 的逐窗赢家能否跨种子照搬。〔[C07] [C24] [C25]〕

在另一个已登记的问题里，原生单换菜单对匹配供体残差、反号残差、旋转残差的事后改善与原目标之比，先在每颗里相除再等权平均，AutoBot 为 0.791、0.693、0.138，Wayformer 为 0.732、0.635、0.154。两模型的供体比值均达到 0.5。它们与上表的动作迁移比例分母和问题不同，也不能解释为噪声份额。〔[C02] 12a [C07] [C10] 内 wf16/readers39/joint.py 53–61 [C24] [C25] [C28] 485〕

## 4　三秒终点给出另一种尺度

AutoBot 仍取原策略选定的轨迹，仅把评分换为第 30 帧的 Top-1 终点误差。逐颗括号为场景间标准误。原联合文件只有点值，未补造标准误或区间。〔[C06] [C12] 15–24、46–63 [C13] 49–65 [C14] 22、50–75 [C15] 9–16 [C22] [C23]〕

| 种子 | N6 对 C 的终点改善 | S 对 N6 的终点改善 |
|---|---:|---:|
| 06 | 30.688 (3.892) | 8.162 (3.481) |
| 07 | 31.566 (3.953) | 3.079 (3.402) |
| 08 | 48.952 (5.585) | 9.213 (5.145) |
| 原合并 | **37.069** | **6.818** |

合并终点与全程平均的点值同向。终点改善不能用全程平均的 Δ 判级，也不能单凭第 30 帧和全程平均断言收益沿时间单调增加。〔[C02] [C06] [C22] [C23]〕

## 复核范围

本机只核对原授权汇总、方法与来源。已核 K2 共 84 个字段、36 个相邻差恒等式，终点 17 个字段与两项联合点值，Wayformer 四组各 18 个直接对照与配对项、六组安慰剂比值和六个迁移方向。已核 Wayformer 附表口径与原主表 W1、W2、W4 逐颗及共同点值相符。未打开逐窗记录或重新抽样。以下各件供负责人内部追溯。

- [K2 逐颗原带与算术复核](COUNTS.txt) 〔[C20] [C21]〕
- [同信息修正、安慰剂及迁移复核](SUPPLEMENT.txt) 〔[C24] [C25]〕
- [原生终点及策略终点复核](ENDPOINTS.txt) 〔[C22] [C23]〕
- [K2 原区间图](K2.png) 〔[C26] [C27]〕

```claims
C01 | sha | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 281ae9341ae52be08c63a6c7be6043d0c03ecdf70a7a8b3ec708d94b6f8a3189
C02 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C03 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10414_10.4.42.241\stdout.txt | 8a39d132105ec0404fef79a1957b51ca3a3eec092ed0b61607609194a0531d21
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10415_10.4.42.241\stdout.txt | cde06e1186d696bffdcfe8f2c8b407344dedbd8299ea85f72306670074767dcd
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10416_10.4.42.241\stdout.txt | 704db1c71828746a8007426d3af8e6393630eaaf9b5fb9df923c017c7378c05f
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10417_10.4.42.241\stdout.txt | 9802d2d8fe583ad752cebc304d15bf998375a071a3c75ff0d18a3b719360883b
C08 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
C09 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C10 | sha | T5\cl1328_keyan10\wf\cpu28\wf24\WF21_tree.zip | eb3acc7df12c3aecb36641156a791922e5615cbbaa0489c70e029b717cd60871
C11 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
C12 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\endpoints.py | bcff38ef2089b4e9dfc3f381d7ff0116231f9d81c9b2dd6c49ebb736c50073b8
C13 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7
C14 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\scoring.py | 2b121c92a1979045b66646522fa6f2170fd6d62a777d334ac5ed7e196c850ea3
C15 | sha | T5\cl878_keyan2_ruling_womd_endpoint_outputs\RULING_CL878_WOMD_ENDPOINT_OUTPUTS_r2.md | 66f80656ae1e48414d0ece62094b92d650675a0c09fce48da48a6894d6de6e41
C16 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\k2_internal_01\project_k2.py | 6985c9c561707d11a5e0f75058639ebad557b60fc9b8ade1516201d55cc77c22
C17 | sha | T5\cl1328_wf_origin\k2\project_r2.sh | 64dd100a9ca62e7b7b6d16815f50ac945c4883c19d588b3993d8f5fb1ac94efd
C18 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\fde_internal_01\project_fde.py | 4c6ba0d275d1d27db46846f685dc43a1d5d246ebab12e4a6756be870d044f559
C19 | sha | T5\cl1328_wf_origin\supplement\project_r2.sh | 5dd51588fc2c58ae4be3755c424b7b7276e4f687646f9de3efea31d578301a3e
C20 | sha | T5\cl_mainline_meeting_20261223\verify_counts.py | dc071c98e699afea9e72bda0ec7ec36c7966a85e1cf2942cea708e649784820c
C21 | sha | T5\cl_mainline_meeting_20261223\COUNTS.txt | 898d3b982ac8848a79eb0e359a4c8d9013a03be9247f6821f283b21d7cc4f12d
C22 | sha | T5\cl_mainline_meeting_20261223\verify_endpoints.py | a9a80760bb5e7249404ac8f87ebca7c2eb8c810901e3fda45c23ef449b592d20
C23 | sha | T5\cl_mainline_meeting_20261223\ENDPOINTS.txt | 44c16b6e94c44e77bf13ff604676dd4c19b0db39758cb09c34106bf006e8e74f
C24 | sha | T5\cl_mainline_meeting_20261223\verify_supplement.py | a4a36768b5ae821f80205eda8a65bed5ce7398e6a35f0ee7955e74f07ea9f0bd
C25 | sha | T5\cl_mainline_meeting_20261223\SUPPLEMENT.txt | 78b4d9aa3ead0f26318004b6dd3fcd74462ce12932d9b00190f928410c0c7edc
C26 | sha | T5\cl_mainline_meeting_20261223\plot_counts.py | 4b22921944bdaabc3fd0db4d7e82b5be9e060ffaac57744917fd219cb87785b2
C27 | sha | T5\cl_mainline_meeting_20261223\K2.png | f8578abd5b490a7d6ecfc6cb171e055824390457d474155a370cd0cd35e0a045
C28 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
```
