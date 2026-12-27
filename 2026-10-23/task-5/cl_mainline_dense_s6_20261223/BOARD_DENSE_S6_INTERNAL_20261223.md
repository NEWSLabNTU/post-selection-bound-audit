# 内部补充：DenseTNT 的 S6 投影与符号读数，以及候选范围一表的 DenseTNT 行

Tier 1 - 若有错，内部总表里 DenseTNT 的两处读数会写错；改本件即可改正。
Action: none
Kind: supplement

写于 2026-12-23 11:48，主线总表（二）（Claude 对话）。**只限内部：本件的数值不外发，不进台账，不进给执行方的派发** [N02]。

MTR WOMD 登记页已于 12 月 23 日 11:33 签署 [C90]，签后我才打开这份合并读取结果 [C91][N02]。打开之前我另存了读前判断，摘要 83a6dcb9…，在 `cl_mainline_sj_20261223` 目录 [N02]。数值由 Claude Science 在本机从原件读出并复算 [N03]。

## 一　S6 的读数

- 状态 complete，登记句的子句是“reached 0.80”，即最高档 [C92][N08]。
- 三颗合并的 L 为 0.872 [C01]，带的两端为 0.866 [C02] 与 0.878 [C03]。
- K 为 0.910 [C04]，带的两端为 0.906 [C05] 与 0.914 [C06]。
- 这份文件里没有逐颗的 L、换与没换模态两组、供体对照和 p [N04]。

## 二　怎么读

- 它支持论文里投影与符号那张表的一行：在 WOMD 评估集上，DenseTNT 这个架构的 L 也到了最高档 [N05]。句子照登记的模板写，L 取上面的点值 [N05]。
- S6 与 S1 读的是同一个评估集，是同一批场景上的两个预测器，不是两次独立重复；两处分开读，不合并 [N05]。
- L 说的是方向：有害的删除里，位移在误差方向上的投影为负的占多少 [N05]。它不说幅度 [N05]。
- K 与 L 共用亏损那一半，不算第二份证据 [N05]。
- 文件没有印种子档位不一致的限定语；逐颗的 L 我没有见到，三颗是否同档是推断 [N04]。

## 三　读前判断的结算

- 我给“最高档”的概率 0.60 [C94][N11]，结果落在最高档，记一次命中 [N02]。
- 另外三条（没换的一组、换了的一组、换模态的占比）这份文件判不了 [N04]。

## 四　候选范围一表的 DenseTNT 行

- 这是总表（四）第 5.1 节那张表的 DenseTNT 一行 [C95]。那张表原有 Wayformer 与 AutoBot 两个模型 [N05]。
- 字段的算法在 DenseTNT 首读上机包的统计核心里 [C96][C97][C98]：只取换入候选不少于 32 名的窗 [C99]；Del 是最优删除，U1 是各候选列事后最优的平均，U32 是抽 32 名再择优、重复 100 次的平均，Uall 是全部候选里最优 [C100][N05]。
- 不回退是原值，可回退是把负值截到零 [C101]。
- 每颗 1,121 窗，三颗各自成带，没有合并带 [N04]。三颗平均是我算的 [N03]。
- 不回退，三颗平均：U1 减 Del 为 −0.028，U32 减 U1 为 17.288，Uall 减 U32 为 6.672，Uall 减 Del 为 23.933 [N06]。
- 可回退，三颗平均：U1 减 Del 为 0.133，U32 减 U1 为 17.063，Uall 减 U32 为 6.672，Uall 减 Del 为 23.868 [N07]。
- 以下逐颗点值的顺序是种子 20261006、20261007、20261008 [N04]。
- 不回退，U1 减 Del：−0.535 [C07]、0.268 [C08]、0.184 [C09]。
- 可回退，U1 减 Del：−0.364 [C10]、0.356 [C11]、0.406 [C12]。
- 不回退，U32 减 U1：15.727 [C13]、16.503 [C14]、19.633 [C15]。
- 可回退，U32 减 U1：15.445 [C16]、16.337 [C17]、19.406 [C18]。
- Uall 减 U32，两种口径同值：5.395 [C19]、6.951 [C20]、7.670 [C21]。
- 读法一：只换入一名随机候选、事后再挑换出位，相对最优删除的差，六条逐颗的带都含零 [N03]。把候选扩大到 32 名、再扩大到全部，两步的逐颗带都在零以上 [N03]。
- 读法二：这与 Wayformer、AutoBot 两行是同一个样子，单列没有稳定的优势，允许事后多挑才出现大的差额 [C102][N05]。前两格已经有这个现象，这里是第三个架构上再见到，不是新发现 [N05]。
- 读法三：三行的支持、每列动作数和权重各不相同，增量的大小不能拿来给架构排名 [C102][N05]。
- 读法四：总表（四）写另两格“不回退时六个点全负” [C102]。这里三颗的点一负两正，所以那一句不能写成三个架构都成立 [N05]。

## 五　可加性的几项（照记录原样）

- 定义在同一份统计核心：对每个窗的增益矩阵做行加列的可加拟合，取 R² [C103][N05]。
- R² 的逐颗均值：0.941 [C22]、0.947 [C23]、0.954 [C24]。
- R² 高于 0.9 的窗占比 [N09]：0.822 [C25]、0.834 [C26]、0.866 [C27]。
- 留出格 R² 的逐颗均值：0.39 [C28]、0.89 [C29]、0.86 [C30]。
- 每颗 3,141 窗 [N03]。两种 R² 的中位数三颗都高于 0.99 [N10]。种子 20261006 的留出格均值低而带很宽，中位数却同另两颗一样高，说明均值被少数窗拉低 [N03]。
- 这几项只照录，不与 AutoBot 开发集的数字比高低：数据集、模型和菜单都不同 [N05]。

## 六　还缺的

- 论文那张表要印 S6 一整行，还缺逐颗的 L 与档位、换与没换两组、供体对照 [N04]。
- 逐颗的投影产物里有换与没换两组和供体两侧的计数 [C104]。执行方总报告第 7 版说三颗各自的投影都已完成，这是执行方自报，我未核 [C105][N04]。
- 所以这些量要另做一次只读摘录才能拿到，做法同这次合并读取，不重新读标签 [N05]。这一步本件不定，另行请示 [N05]。
- 支撑数 L 一栏三颗为 4,702、5,197、5,362，K 一栏为 5,709、5,824、5,824 [N03]。它们数的单位我没有回程序核，未核 [N04]。
- 统计核心这份副本的摘要与上机包清单一致 [C96][C97]。运行时实际加载的是否这一份，只有执行方的启动记录能证，我未核 [N04]。

```claims
C01 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "L":\{"band":\{"band":\[[0-9.,]+\],"na":0,"valid":1000\},"point":(0\.\d+) | 0.872 | point | registered:joint-three-seed
C02 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "L":\{"band":\{"band":\[(0\.\d+), | 0.866 | lower | registered:joint-three-seed
C03 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "L":\{"band":\{"band":\[0\.\d+,(0\.\d+)\] | 0.878 | upper | registered:joint-three-seed
C04 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "K":\{"band":\{"band":\[[0-9.,]+\],"na":0,"valid":1000\},"point":(0\.\d+) | 0.910 | point | registered:joint-three-seed
C05 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "K":\{"band":\{"band":\[(0\.\d+), | 0.906 | lower | registered:joint-three-seed
C06 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "K":\{"band":\{"band":\[0\.\d+,(0\.\d+)\] | 0.914 | upper | registered:joint-three-seed
C07 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"alignment_raw_U1_minus_D":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | −0.535 | point | registered:per-seed
C08 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"alignment_raw_U1_minus_D":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.268 | point | registered:per-seed
C09 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"alignment_raw_U1_minus_D":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.184 | point | registered:per-seed
C10 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"alignment_abstain_U1_minus_D":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | −0.364 | point | registered:per-seed
C11 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"alignment_abstain_U1_minus_D":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.356 | point | registered:per-seed
C12 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"alignment_abstain_U1_minus_D":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.406 | point | registered:per-seed
C13 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"alignment_raw_U32_minus_U1":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 15.727 | point | registered:per-seed
C14 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"alignment_raw_U32_minus_U1":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 16.503 | point | registered:per-seed
C15 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"alignment_raw_U32_minus_U1":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 19.633 | point | registered:per-seed
C16 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"alignment_abstain_U32_minus_U1":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 15.445 | point | registered:per-seed
C17 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"alignment_abstain_U32_minus_U1":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 16.337 | point | registered:per-seed
C18 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"alignment_abstain_U32_minus_U1":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 19.406 | point | registered:per-seed
C19 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"alignment_raw_Uall_minus_U32":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 5.395 | point | registered:per-seed
C20 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"alignment_raw_Uall_minus_U32":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 6.951 | point | registered:per-seed
C21 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"alignment_raw_Uall_minus_U32":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 7.670 | point | registered:per-seed
C22 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.941 | point | registered:per-seed
C23 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.947 | point | registered:per-seed
C24 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.954 | point | registered:per-seed
C25 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"R2_above_09":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.822 | point | registered:per-seed
C26 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"R2_above_09":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.834 | point | registered:per-seed
C27 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"R2_above_09":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.866 | point | registered:per-seed
C28 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"holdout_R2":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.39 | point | registered:per-seed
C29 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"holdout_R2":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.89 | point | registered:per-seed
C30 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"holdout_R2":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.86 | point | registered:per-seed
C90 | sha | T5\cl1340_signatures_womd_pages\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md | 082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b
C91 | sha | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | c5ae8315cd71ee46f5eb8361aea72a979803add555c261ed44beabbddbc7945e
C92 | line | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | contains ""sentence_B_clause":"reached 0.80","status":"complete""
C94 | sealed | 83a6dcb9c8f449c9ea3e4095df12875ce27ca3239df129919c98902f5687978e | 0.60
C95 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 187 | contains "U1 对所有列求精确平均"
C96 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
C97 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\LAYOUT.tsv | 58 | contains "ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c"
C98 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\extract_code.py | 1 | contains "the exact bytes placed on 241"
C99 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 44 | contains "if D.shape[1]<32:return {}"
C100 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 52 | contains "vals=[float(transform(deletions.max())),math.fsum(transform(colmax).tolist())/len(colmax),"
C101 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 50 | contains "for suffix,clamp in [('raw',False),('abstain',True)]:"
C102 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 196 | contains "不回退时，一列对删除的六个点全负"
C103 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 26 | contains "values=dict(R2=fit['R2'],R2_above_09="
C104 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign.py | 80 | contains "'donor_gain', 'donor_loss', 'switch_L',"
C105 | line | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222_r7.md | 51 | contains "三颗各自的投影都完成了"
N02 | nocode | 作者对保管规则、约定和自己读前判断的说明
N03 | nocode | Claude Science run_dc0ajyvh858ary4vyqdeg3c81q（本机，2026-12-23）及同日在本机用只读脚本从原件读出并复算的输出，不在 T5 内
N04 | nocode | 作者对这份文件里有什么、没有什么，以及自己读了什么、没读什么的说明
N05 | nocode | 作者的读法、范围说明和对代码的转述
N06 | nonvalue | −0.028,17.288,6.672,23.933 | 三颗逐颗均值的算术平均，由 N03 那次运行算出，原件里没有这四个数
N07 | nonvalue | 0.133,17.063,6.672,23.868 | 三颗逐颗均值的算术平均，由 N03 那次运行算出，原件里没有这四个数
N08 | nonvalue | 0.80 | 登记子句原文里的档位阈值，不是读数
N09 | nonvalue | 0.9 | 字段定义里的阈值，不是读数
N11 | nonvalue | 0.60 | 读前判断里的主观概率，摘要见 C94，不是读数
N10 | nonvalue | 0.99 | 对六个中位数给的一个下界，六个值由 N03 那次运行读出，都在这个数以上
```
