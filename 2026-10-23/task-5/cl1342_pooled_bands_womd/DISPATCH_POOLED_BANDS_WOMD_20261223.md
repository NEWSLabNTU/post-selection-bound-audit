# 派发：WOMD 候选范围表，三个模型各补合并带

Tier 1 - 若有错，论文第二张表的合并带不对；重算一次即可恢复 [N01]。
Action: run

写于 2026-12-23 20:55，统筹（Claude 会话）。收件：科研（11）。先调用 research-core。

负责人已同意补 [C01]。做法照主线总表说明的第三节 [C02]。**不读标签，不前向，不改任何原产物。**

今晚的补充二第三节写了合并带“先不做” [C10]，那一句到此作废，以本件为准。

## 一　算什么

AutoBot、Wayformer、DenseTNT 三个模型，WOMD，三颗种子，候选不少于 32 个的那些窗 [C03]。

- 四个差：U1 减 Del，U32 减 U1，Uall 减 U32，Uall 减 Del [C04]。不回退、可回退两种都要。
- 合并点值：三颗等权平均。
- 合并的 95% 带：每颗在共用抽样行上的重复均值 [C05]，逐行对三颗取平均，再取 0.025 和 0.975 两个分位 [C06]。
- 三颗的有序窗清单必须是同一份。不同就不出合并点值和合并带，写明原因，逐颗的照留。

## 二　先查有没有存，再算

1. 先在本机的记录和代码里查，各模型逐窗存了什么；再到 241 上只读核对。
2. AutoBot 的读取程序把每个动作的收益写进了 `actions.csv` [C07]，照理能重算。DenseTNT 的私有行里有这一组量 [C08]。Wayformer 存没存，我没有查到。
3. 只存了每个动作的误差或收益的，用登记的那个函数从它重算，窗序号照原来的，U32 的抽取才会一样。
4. **没有存够的模型，报告它留了什么，到此为止，不为此重读标签。** 其余模型照做，不等它。

## 三　要成立的

|要成立的|护住什么|该拒的例子|
|---|---|---|
|用同一份逐窗数，先重算出每颗原来的点值和 95% 带，与已存的相符，才算合并|数据、窗、抽样行都对|把一颗的窗打乱次序，必须停|
|合并带是先逐行平均三颗，再取分位|不是三条带的端点平均|改成端点平均，验收不过|
|U1 减 Del、U32 减 U1、Uall 减 U32 三个合并点值加起来，等于 Uall 减 Del|四个差来自同一批窗|换掉一个差的支持窗，必须停|
|DenseTNT 的数值不出受限账户|保管边界|总报或台账里出现，验收不过|

先在自造数据上收、拒各试一次，再发一次。停了就报，不自动再发。

## 四　交什么，什么时候

- 数值只交主线总表，DenseTNT 的走受限账户那条路。交我的只有状态、摘要、窗数，和哪个模型没有存够。
- 合并带只作描述，不设档位，不拿来给架构排名 [C02]。
- 次序：排在 S6 整行摘录之后，可以和它在同一次进受限账户时一起取。普通工程问题自己解决，事后记录。
- MTR 和 NDPNet 首读之后也要补同样的合并带，到时另发。

```access
READ | pc | T5\cl_mainline_dense_s6_20261223
READ | pc | T5\cl1342_pooled_bands_womd
READ | pc | T5\cl1338_ndp_t1_prep
READ | pc | T5\cl436_womd_reader_implementation
READ | pc | T5\cl1328_keyan10
READ | pc | T5\cl1329_keyan11
READ | pc | T5\cl1335_mtr_womd_s7_registration
WRITE | pc | T5\cl1329_keyan11
```

```claims
C01 | sha | T5\cl1342_pooled_bands_womd\OWNER_POOLED_BANDS_20261223.txt | 8807bb74250c5200dd1fe2e773849333bf7d40d5674178390a210579daa35ea0
C02 | sha | T5\cl_mainline_dense_s6_20261223\NOTE_TO_COORDINATOR_S6_ROW_AND_POOLED_BANDS_20261223.md | 0e09adcd2f180ada0be00b9a653e5486040f3c12d2f3aa56d37280424326acd6
C03 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 44 | contains "if D.shape[1]<32:return {}"
C04 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 56 | contains "'U1_minus_D','U32_minus_U1','Uall_minus_U32'"
C05 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 9 | contains "indices = shared M[0:2000]"
C06 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 107 | contains "The pooled 95% band is the 0.025 and 0.975 quantiles"
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 316 | contains "original/actions.csv"
C08 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 177 | contains "public["alignment"]"
C09 | exec | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
C10 | line | T5\cl1338_ndp_t1_prep\SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md | 44 | contains "**先不做**"
N01 | nocode | 分级说明
```
