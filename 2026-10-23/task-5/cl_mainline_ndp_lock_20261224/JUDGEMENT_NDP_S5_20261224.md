# 判读：NDPNet S5 正控（主线总表，内部）

Tier 3 - 若有错，负责人会依据错的正控判读决定要不要给首读例外；签字之前可以改正 [N01]。
Action: none

写于 2026-12-24 13:44，主线总表（二）（Claude 对话）。**本件含 S5 的判定标志，不进台账，不发统筹和执行方。** 没有幅度数值 [N02]。

## 一　结论

1. **工程上收齐了。** 三路退出码 0，107 组齐，收货和内容回执都过，T1 要用的字段对得上 [C01][C03]。
2. **照登记口径，正控没有通过。** 合同要求首读之前“正控获批” [C04]。恢复规则是登记好的 [C05]。读下来：纵向锚 P2 在 8 格全部恢复；横向锚 P1 没过 [C02][N03]。
3. **所以科学锁不能由我解除。** 与 DenseTNT 那次同型：那次是负责人明确给了一次限定例外才读的 [C06]。NDPNet 要读，同样要负责人明确说这一处例外 [N02]。

## 二　我读了什么

状态页没有任何判读，它自己写明“回执通过”不等于正控在科学上的结论 [C07]。回执程序只要求三项自证为真、24 个故障事件都是“对照收、变异拒” [C08][C09]；锚有没有恢复，它只抄进投影回执，不作要求 [C10][C11]。所以我打开了投影回执（25ddde0a…），只读其中的判定标志和状态栏，没有读幅度，没有打开 E9.json [C02][N03]。打开之前写了封存判断 [N04]。

## 三　标志

三颗加联合，各两个视图，共 8 格；每格三个锚 [C02][N03]。

| 锚 | 恢复（独立复算相同） | 打断后减弱 | 说明 |
|---|---|---|---|
| P2（原锚 300，纵向）[C12] | 8 格全部恢复 | 8 格里三对全部减弱，独立复算也减弱；打断后的筛查都没有再恢复 | 06 辅助视图带“梯级未定” [N03] |
| P1b（原锚 300，横向）[C12] | 只有 06 的两个视图恢复；07、08、联合共 6 格都没恢复 | 06 主视图三对都减弱；**06 辅助视图三对都没有减弱**，独立复算也没有 | 没恢复的各格带“梯级未定”；08 带“强锚没有升高” [N03] |
| P1a（原锚 100，横向）[C12] | 8 格都没恢复 | 不适用 | 各格带“梯级未定”或“方向反转待查” [N03] |

其余：24 个故障事件全部“对照收、变异拒” [C09]；两个有向端点的 W2 故障都被拒 [C13][N03]；107 行补表都齐，三颗都过了合成数据上的可用性门，联合成立 [N03]；24 个锚格全部带“超出经验筛查范围”的标志；归零未证、未认证这两个标志都是假 [C11][N03]。

## 四　对论文读数意味着什么

哪个锚对哪个读数，我照 DenseTNT 那次原主线总表的口径：P2 直接检验 W2，P1 关系到 W4 的解释 [N05]。

- **W2（换对象比同先验修正多出多少）有正控支持。** 这是核心命题第三问要的量 [N02]。
- **W4（同先验修正比校准多出多少）没有。** NDPNet 的 W4 如果小、或者带跨零，不能写成“没有收益”；整带为正时可以写“有”，不能据此说大小估得准 [N02]。
- 06 辅助视图 P1b“恢复了、打断后却不减弱”，是可能有泄漏或共用构造的信号。它出现在一颗、辅助视图、一个锚上；主视图没有这个现象 [N03]。DenseTNT 那次也有同类现象，原主线总表读过代码，写的是“未发现阻断，但不能断言打断已消除关联” [N05]。NDPNet 的读本 reader_r2.py 与 DenseTNT T1 用的那份摘要相同（前 12 位 520f92d4f31b，我比的）；那次复核点名的其余文件我没有逐个比 [N03]。

## 五　我的建议（例外归负责人本人批）

**决定和做法。** 与 DenseTNT 同样处置：负责人明确给 NDPNet 这一次首读一个限定例外；原指标、阈值、一次性范围全部保留 [N02]。附两条：

1. 读之前，科研（11）在本机把 DenseTNT 那次复核点名的文件与 NDPNet 读本包里的同名文件逐个比摘要，不同的列出来交我读。不碰标签，不上服务器 [N02]。
2. 论文披露：这次例外、P1 未通过、24 格标志保留；NDPNet 的 W4 小效应不作“没有”的证据 [N02]。

**理由。** 两个新模型用同一条规则，论文才好写成一句话 [N02]。P2 这条路是干净的，而 W2 正是这两个模型最要回答的量 [N03]。P1 在两个模型上都不过，更像是这个植入与同先验修正的构造不对路：修正在每个速度层只沿一个轴走，横向植入不在这个轴上时按构造恢复不了。这是推断，没有验证 [N02]。

**风险，和什么会让我改主意。** 第 1 条若比出共用构造有问题，就停，不读 [N02]。例外用到第二个模型，审稿人会问正控为什么两次都没过；答法是上面的披露加上“只依据整带为正或整带为负的读数立论” [N02]。

**备选一个。** 改 P1 的植入设计重跑 S5。这一次 S5 用了约 38 小时 [C14]，再加设计和复核；属于看过结果之后改正控，也要披露；12 月 29 日之前大概率来不及 [N02]。我不选它。

## 六　与封存判断对照

封存件 SJ_NDP_S5_FLAGS_20261224.md（ffdcc3f3…）[N04]。六条里：P2 全部恢复（我给 0.65）成立；P1 主视图全部恢复（0.35）不成立；出现“未解决”整格（0.20）没有；两个 W2 故障都被拒（0.55）成立；打断后仍不减弱至少一格（0.45）成立；最后的判读落在我给 0.50 的那一档 [N03]。

```claims
C01 | sha | T5\cl1329_keyan11\STATUS_S5_MAINLINE_20261224.md | fea871283c98e6e09c6f7e42b6928da029212eb6bc7cb810e77b1ed5f34c5fff
C02 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\restricted_pc\S5_PROJECTION.json | 25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471
C03 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 4 | contains "T1_FIELDS match=True rows_107=True events_24=True"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 76 | contains "require the positive control approved for that access stage"
C05 | line | T5\cl1303_keyan10_mainlines\womd\K6.tsv | 4 | contains "同配对"
C06 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 115 | contains "DenseTNT 正控按负责人单次例外接受，未认证"
C07 | line | T5\cl1329_keyan11\STATUS_S5_MAINLINE_20261224.md | 31 | contains "都不等于正控在科学上的结论"
C08 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 76 | contains "need(s['proof'] == dict(oracle_agrees=True, cv_both=True, faults_covered=True))"
C09 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 105 | contains "pos == 'control_accepted' and neg == 'mutation_rejected'"
C10 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 132 | contains "flags.append((name, a['recovered'], a['independent']['recovery'],"
C11 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 140 | contains "diagnostics=result, zero_proven=False, certified=False, release=False)"
C12 | line | T5\cl1303_keyan10_mainlines\womd\K6.tsv | 3 | contains "原锚P1a=100、P1b=300、P2=300，P1横向"
C13 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 115 | contains "need(d['W2_fault'] in ('not_separated', 'rejected'))"
C14 | line | T5\cl1329_keyan11\STATUS_S5_MAINLINE_20261224.md | 17 | contains "由退出记录的 start_ns、end_ns 换算"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断与建议
N03 | nocode | 我读投影回执的判定标志和状态栏所得，或我的比对；没有读幅度数值
N04 | nocode | 封存判断在单独目录，摘要 ffdcc3f36288cafa4403d71c73a80b3f5877496e438f00ce230e4dcfd80a34f6，路径不写在这里
N05 | nocode | 出处是 T5\cl1330_keyan10\t1 下负责人例外记录与受托验收记录里原主线总表的话；我没有另从 S5 的设计原文核这一对应
```
