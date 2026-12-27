# 内部件：NDPNet T1 停下位置带的结果信息，和无标签检查回来之前先封的判断

Tier 1 - 若这里判错，只影响我事后与结果的对照；本件不发执行方、不发统筹、不进台账 [N01]。
Action: none

写于 2026-12-25 10:10，主线总表（二）（Claude 对话）。封存在无标签重复候选检查的结果回来之前 [N02]。

## 一　停下位置带的信息

- 扩展程序里，账本表在通过门槛的种子不少于两颗时才建 [C01]；一对种子两颗都在这张表里才进入成对计算 [C02]；CL176 在成对计算里 [C03]。
- 所以程序走到了 CL176 这一句，说明三颗里至少两颗过了可用性门槛。它不说明是哪两颗，也不说明任何读数的大小或方向 [N02]。
- 还说明：至少一对里、至少一颗的替换收益矩阵有正的并列最大值 [C04]。
- 受限目录里的文件我一个也没有打开 [N02]。

## 二　先封的判断（无标签检查与重算回来后逐条对照）

| # | 判断 | 我给的概率 |
|---|---|---|
| 1 | 无标签检查发现存在存储预测逐位相同的替换动作组 | 0.90 [N02] |
| 2 | 这些组以整列相同为主（两个换入对象对每个出槽预测都相同） | 0.60 [N02] |
| 3 | 相同的那份预测就是对应“只删不换”动作的预测（换入对象对模型不可见） | 0.45 [N02] |
| 4 | 三颗之间这些组一致（同一批窗、同一批对象） | 0.70 [N02] |
| 5 | 三种并列取法下 CL176 各表完全相同 | 0.70 [N02] |
| 6 | 含这种组的窗不少于可替换窗的 1% | 0.65 [N02] |
| 7 | 含这种组的窗不少于可替换窗的 5% | 0.40 [N02] |
| 8 | 凡两颗都过门槛的种子对，每一对都有正向并列 | 0.75 [N02] |

理由一句：两条不同的预测在浮点下 ADE 逐位相等几乎不会发生，所以正向并列多半来自相同的预测；相同的预测最可能来自模型对某些换入对象不敏感 [N02]。

```claims
C01 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 260 | contains "if len(passing)>=2 else {}"
C02 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 264 | contains "if a not in led or b not in led:"
C03 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 226 | contains "r176 = WR.cl176_run(A172,a,b,"
C04 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 422 | contains "positive tied swap maximum (CL176 requires zero, even at L=1)"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断与推断
```
