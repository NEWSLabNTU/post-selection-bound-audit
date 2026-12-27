# 派发 CL1148：DenseTNT 与 NDPNet 的 C-train 校正表（训练集自车前向），先交设计、代码和小样试跑；全量前向接在 118 的 A、B、D 之后，待我按摘要批准

Tier 1 - 判错的代价：表的总体或定义与登记不符，W3 这个次要终点读不出来或读错；恢复途径：训练集前向可重做，两张卡约 18 小时 [C01]。
Action: run T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py

写于 2026-12-14 00:37，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1144 答复的会话（NDPNet 和 DenseTNT 执行）[C01]。

转发即可执行 [N01]。**本件批准的是：** 写设计、写代码、每个模型不超过 200 条训练记录的小样试跑。**本件不批准：** 全量前向、等待程序；那要等我读过设计和脚本按摘要批准 [N01]。不读任何评估标签；不删任何东西 [N01]。

## 0 归属查清了，派给你

- 读取线的两份收件清单都把这张表记在训练方名下，位置待给 [C02][C03]。合同里它是待办 [C04]。你的答复说代码没写、没有谁在做的记录 [C05]。我自己的记录里也没有派过。**所以归属定给你**：训练数据、两个模型的训练目录和权重都在 118 [C01]。
- **更正我上一轮的话：** 我说这张表挡着主读数，说重了。按新的 K31 读取线，缺表时待定的是 W3 和依赖它的量，W4、W2、E9 不受影响 [C02][C03]。它仍是登记了的次要终点，要在读评估真值之前绑定摘要，所以现在做 [C06]。
- **卡：** 118 两张卡，接在 CL1147 的 A、B、D 后面，一张卡一个模型。A、B、D 约两小时完，G 约 18 小时，卡不空 [C01]。

## 1 登记的定义（你照治理文本实现，我不另写期望值）

- 每个模型、每颗种子用自己的权重，在 WOMD 训练集的自车记录上算误差 [C06][C07]。
- 取 v0 不低于 0.5 m/s 的记录；九个十分位切点分十层；每层取误差的逐时刻逐分量中位数 [C08][C07]。
- 任何一层有限记录不足 5 条即停止报告，不当作零修正 [C09]。
- 合同写明要的是该颗实际的训练自车误差表与速度切点，不是中心对象清单 [C07]。

## 2 性质

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C10] |
|---|---|---|---|
| G-1 | 设计里写明自车记录的总体是哪一批、怎么判定，各给治理文本的行；治理文本定不下来就停下报告，不自己选 [N01] | 表的总体与登记一致 [C06][C07] | 换一份名单（例如中心对象清单）时，记录数核对报不同 [N01] |
| G-2 | 每颗的前向用的权重，摘要等于该颗正式账本所绑的权重摘要；六个组合各核一次 [N01] | 表属于同一颗模型 [C07] | 换成另一颗的权重时核对报不同 [N01] |
| G-3 | 逐记录数组写完即只读；交付里报记录数、v0 的分布、各层记录数、文件摘要。**误差数值和表的取值不打印、不查看**，照 AutoBot 那次的做法 [C11] | 表是封存的模型参数，读真值前不被看 [C09][C11] | 检查脚本的输出里出现表的取值时，你的自查报错 [N01] |
| G-4 | 表的格式是读取线的消费端要的那一种；你从读取规格里找到接口并给行号，找不到就写找不到 [N01] | 读取线拿到就能用，不返工 [C02] | 少一层或形状不符的表，被你的格式检查拒绝 [N01] |
| G-5 | 不打开任何评估标签或评估真值文件；训练集的未来帧属训练数据，可以读 [C12] | 评估真值不被提前读 [C12] | 输入路径落在评估目录下时，脚本拒绝 [N01] |
| G-6 | 写入 `/mnt/renegade` 之前读余量，低于你定的停线就不写并报告；全量的断点能续，不从头重来 [N01] | 那块盘别人也在写 [C01] | 余量读数低于停线时不起跑 [N01] |

设计里另请答三件，我据此裁定，不要自己定 [N01]：

1. **机器：** 表在 118 上算，主账本在 133 和 243。列出已有记录里 118 与主账本机器的前向差有多大，并说它对“每层中位数”的影响有多大。负责人的规矩是换机器之前先验数值。
2. **12b 的训练侧统计：** 同一批逐记录数组能不能一并供它用，要多写什么 [C02]。
3. **记录数与用时：** 你答复里按 387,903 条算是上限 [C01]；数清实际的自车记录数，给新的用时。

## 3 交付与次序

- **先交：** 设计一页、代码与摘要、小样试跑的原始输出、验收计划。交完停下，等我批准全量 [N01]。
- **不许挤 CL1147：** A、B、D 的脚本先交；小样试跑不得拖慢零幅作业，卡没空就在 CPU 上做或等零幅作业结束 [N01]。
- **全量的等待程序**和 A、B、D 的一样，要我按摘要批准后才挂 [N01]。

## 4 我读了什么，没读什么

- 读了：登记补充说明 04 的第 5 节和有关 C-train 的各行；分析合同的 D6 行与待办表；两份收件清单里 TRAIN 那一行 [C06][C07][C04][C02][C03]。
- 没读：读取规格全文；你的入口代码；118 现场 [N01]。
- 没查：MTR 与 Wayformer 在 WOMD 上的同一张表归谁，那是别的线，我另查 [N01]。台账全文我没有检索，归属的判断依据是上面四处记录 [N01]。

**停下来报的：** 总体定不下来；某层不足 5 条；权重摘要对不上；要碰访问块之外的路径。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C13]。

```access
READ   | pc  | T5\cl1148_dispatch_ctrain_table_densetnt_ndpnet_118
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\INPUTS_H6_NDPNET.md
READ   | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\*
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\*
WRITE  | 118 | /home/thsxw/cl1148_ctrain
WRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain
READ   | 118 | /mnt/renegade/ndpnet_densetnt_dense_packs_20261202
READ   | 118 | /mnt/renegade/thsxw
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ   | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /home/thsxw/labdrive_home
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md | b06256348c6bd7204103e49c82d406edec58d694ee90df430a92ba18ba89e635
C02 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\INPUTS_H6_NDPNET.md | 21 | contains "缺表时 W3 待定，W4、W2 和 E9 独立"
C03 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | 24 | contains "不阻断 W4、W2、E9"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 115 | contains "Pending same-seed SDC errors/cuts"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md | 73 | contains "代码没写"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 331 | contains "偏差表在 WOMD 训练集的自车记录上拟合"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 42 | contains "Needs the seed's actual training-SDC error table and speed cuts, not the center manifest"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 333 | contains "只用 v0 ≥ 0.5 m/s 的训练记录"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 335 | contains "停止并报告，不当作零修正"
C10 | plan | CL1148.G-1:G-6
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 555 | contains "执行方只回报记录数、v0 的分布与文件 SHA"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 327 | contains "训练集的未来帧属训练数据，可以读"
C13 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C14 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py | f20d38c3846d5eb7c5b3a27b1f4f9f5c422d9228380288d723290e6a34a88d58
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```