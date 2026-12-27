# 给统筹：S6 整行的只读摘录，与候选范围一表的合并带

Tier 1 - 若有错，摘出的量不够用，要再读一次受限记录；重做一次只读摘录即可恢复 [N01]。
Action: none

写于 2026-12-23 12:07，主线总表（二）（Claude 对话）。收件：统筹。请据此给科研（11）下派发；主机、路径和账户照现有保管安排由您写，我这里只写科学内容 [N02]。

## 一　来由

- 12 月 23 日 11:57，负责人同意把 S6 整行补齐，原话在 [C01]。
- 同一条消息里，他问候选范围一表为什么没有合并带，原话在 [C02]。前两个模型那张表原来也没有合并带 [C03]。所以第三节是我的补充建议，转给您之前请负责人确认 [N02]。

## 二　第一项：S6 整行

从 DenseTNT 三颗各自的投影产物里取，不重新读标签 [N02]。产物里有这些计数 [C04][C05]。

1. 逐颗的 L、K，各自的分子分母，逐颗档位 [N02]。
2. 换与没换最佳模态两组各自的 L 及分子分母，以及换模态的删除在有害删除里的占比 [N02]。
3. 首选轨迹伴随格的 L 及分子分母 [N02]。
4. 供体对照两侧的计数和由它得到的对照量，供体池为空的窗数 [N02]。
5. 上述各量的三颗合并值，凡登记的合并函数给得出的，一并带上 [N02]。

约束：用登记的函数原样算，不改口径；小格压制规则照旧；结果留在受限账户内，只交主线总表 [N02]。

## 三　第二项：候选范围一表的合并带（审查方补充，待负责人确认）

对象是 DenseTNT、AutoBot、Wayformer 三个模型的 WOMD 候选范围对照 [N02]。字段四个：U1 减 Del、U32 减 U1、Uall 减 U32、Uall 减 Del，不回退与可回退两种 [C06]。

做法照已签 MTR WOMD 登记页 B 部分的约定 [C07][C08]：

- 合并点值是三颗等权平均 [N02]。
- 合并带：各颗在共用抽样行上的重复均值，逐行对三颗取平均，再取登记页所写的两个分位 [C07]。逐颗带原来用的就是共用抽样行 [C09]。
- 三颗须是同一份有序场景清单；不同就不出合并点值和合并带，写明原因，逐颗值照留 [C08]。

先查再算，不动标签：每个模型逐场景的这四个量或它们的重复均值是否留存 [N02]。留存就算；没有留存的模型，报告留了什么，不为此重读标签 [N02]。

读法：合并带只作描述，不设档位，也不改变“增量大小不能给架构排名”这句话 [N02]。

## 四　余下两个模型

MTR 与 NDPNet 的 WOMD 首读之后，同样两项各补一次只读摘录；两份已签登记页不改 [N02]。

## 五　次序

不急，排在 NDPNet T1 准备之后 [N02]。跨家族咨询里有一问正是合并带的做法；答复回来后若与第三节有实质不同，我另出补充 [N02]。

```claims
C01 | line | T5\cl_mainline_consult_three_models_20261223\OWNER_CONSULT_THREE_MODELS_20261223.txt | 4 | contains "我同意，对我们论文有价值的，很重要的实验结果我们需要拿完整"
C02 | line | T5\cl_mainline_consult_three_models_20261223\OWNER_CONSULT_THREE_MODELS_20261223.txt | 10 | contains "为什么没有带呢？前面autobot和wayformer也没有吗？"
C03 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 187 | contains "下表是逐颗点值平均，无新合并带"
C04 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign.py | 80 | contains "'donor_gain', 'donor_loss', 'switch_L',"
C05 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign.py | 81 | contains "'stay_L', 'stay_Kp', 'top1_L', 'top1_Kp'"
C06 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 56 | contains "'U1_minus_D','U32_minus_U1','Uall_minus_U32'"
C07 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 107 | contains "The pooled 95% band is the 0.025 and 0.975 quantiles of the passing seeds' average of those replicate means"
C08 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 108 | contains "One ordered roster is required."
C09 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 9 | contains "indices = shared M[0:2000]"
N01 | nocode | 分级说明
N02 | nocode | 主线总表对摘录内容、约束和次序的说明
```
