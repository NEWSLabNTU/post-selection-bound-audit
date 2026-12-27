# 证据清单：NDPNet WOMD 首读（主线总表的复核）

Tier 3 - 若有错，读完才发现缺一个量，而这个量读过就没有了；首读批示之前可以改正 [N01]。
Action: none

写于 2026-12-24 13:53，主线总表（二）（Claude 对话）。逐行的表用科研（11）的证据清单草稿 02 和 03，两稿全文我读了；草稿 01 我只读了两稿没有改的那几行 [C01][C02][C03]。本件只写我对“读完就拿不到”的几项和读后要用的量的判断 [N02]。

## 一　草稿里写“拿不到”的四项

| 草稿的号 | 是什么 | 我的判断 |
|---|---|---|
| 第 19 号 | 逐窗的 N6 门控分数与阈值 [C04] | **现在拿得到。** 负责人 12 月 23 日同意多存逐窗的量之后，工具包加了一件专门记它们：N6 带符号的投影、门槛、N6 和 S 各自所选拟合的残差 [C05][C06]。条件见走查第三节第 2 步 [N02] |
| 第 20 号 | 逐窗的真值轨迹 [C07] | 设计上不写盘。登记和论文要的其他误差是终点误差，五项聚合值本次运行会留下 [C08]。不缺 [N02] |
| 第 21 号 | 策略对照的逐窗决策 [C09] | 现有登记只用汇总。读后的分档表也不用它 [N02]。不缺 |
| 第 2 号 | 外层出错时错误的类型 [C10] | 工程排错用，不是读数。不缺 [N02] |

## 二　读后要用的量，本次运行留不留

| 读后要做的 | 要用什么 | 留在哪里 |
|---|---|---|
| 负责人 12 月 23 日定的速度分档表、按 N6 投影分档的表 | 逐窗的 W4、W2、出手标志；N6 投影；自车第 20 帧的速度 | 每颗的逐动作私有文件 [C11]；逐窗的量 [C06]；速度在无标签输入里，读后按窗号补 [C12] |
| 候选范围的合并带（负责人要求后面的模型也要有） | 每窗每个动作的误差 | 逐动作私有文件留着每个动作的平均位移误差 [C13]。合并带的程序 NDPNet 这边还没有，读后在受限端做，不再读标签 [N03] |
| 投影与符号这一站的各行 | 合并文件里的投影一栏 | 本次运行会留下 [C14] |
| 跨颗迁移 | 每颗每窗的动作键和每个动作的误差 | 留下；计算程序还没写 [C13] |

## 三　判断

没有一项是“登记或读后分析要、而本次运行不留”的 [N02]。两处提醒：受限目录里的逐动作文件在读后各项算完之前不能删 [C13]；逐窗的量那一件出错时不报错，所以起跑前要先数一次演练里的非空行数 [N02]。

```claims
C01 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT02_20261223.md | f60bcfd1a9db52c61e2b8595e75efb22ff2d2b9264e57dd73a9c1671b069d5bd
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT03_20261224.md | 833b0115cb9cc50d53873c051c54b9422f1ff229e70bca75bb0c96db9fb81473
C03 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT01_20261223.md | 21 | contains "出手分解要的逐窗 J(C)、J(S)、J(N6)"
C04 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT01_20261223.md | 32 | contains "逐窗 N6 门控分数与阈值"
C05 | line | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 4 | contains "首读每颗多存三个逐窗的量：要"
C06 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 6 | contains "N6_projection  the signed inner product"
C07 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT01_20261223.md | 33 | contains "逐窗的真值轨迹"
C08 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT02_20261223.md | 27 | contains "五项聚合，写在 restricted/endpoint_aggregates/ 下"
C09 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT01_20261223.md | 34 | contains "策略对照的逐窗决策"
C10 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT01_20261223.md | 15 | contains "外层出错只把类型留在内存"
C11 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT01_20261223.md | 22 | contains "逐窗出手标志"
C12 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT03_20261224.md | 24 | contains "speed 是第 20 帧的速度"
C13 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT02_20261223.md | 34 | contains "241 受限目录的 actions.jsonl 在算完之前不能删"
C14 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT02_20261223.md | 36 | contains "本次运行会留下（joint.json 的 extension.projection）"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断与建议
N03 | nocode | 我的推断，依据是 DenseTNT 的合并带也是读后从已存的逐动作误差做的；NDPNet 这边没有另核
```
