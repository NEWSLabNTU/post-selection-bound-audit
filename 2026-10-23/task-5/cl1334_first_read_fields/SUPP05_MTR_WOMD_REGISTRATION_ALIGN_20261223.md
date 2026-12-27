# 补充件五：MTR WOMD 首读程序与登记页逐条对一遍

Tier 1 - 若有错，程序写出的字段会和登记页对不上；首读之前都能改正 [N01]。
Action: run
Kind: supplement

写于 2026-12-23 01:17，统筹（Claude 会话）。收件：MTR WOMD（241）。并进你正在写的合并交付，不另交一件。只在本机用自造数据做，不连服务器，不接标签，不批首读。

登记页是主线总表写的 [C01]，还没有签字。以后程序里引用投影与符号、五个终点误差的依据，写登记页，不写我的补充件。

## 一　已经看到的两处，请改

1. `projection33.py` 的说明写着站点 S7 与 S1、S2 用同一批窗 [C02]。登记页说的是与 S1、S5、S6 同在 WOMD 评估集 [C03]，S2 不在其中。同一段还把依据写成补充件二，请改成登记页。
2. `endpoint36.py` 合并三颗时，只比了窗数是否相同 [C04]。登记页要求过门种子的有序窗口清单相同，不同就不出合并带 [C05]。`combined()` 已经比过索引文件的摘要 [C06]，但终点误差自己的记录里没有。请在每颗的记录里写下有序清单的摘要，合并时比一次。

## 二　逐条对照

拿最终版程序，对登记页的 A3、A4、B1 到 B5。每条写：登记页的条目，程序的文件和行号，相符或不符。不符的就改，改不了的写明原因。

|要成立的|护住什么|该拒的例子|
|---|---|---|
|过门种子的有序窗口清单相同才出合并带|平均的是同一批窗|窗数相同、两个窗对调，合并带必须没有，并写明原因|
|2,000 个逐次均值只在每颗的私有记录里，合并文件里没有|能倒推出单窗的值|合并文件里混进一串均值，验收必须不过|
|不做的几样在输出里写成“没有”：`fixed6`、替换组、`magnitude_motion`、`sign_motion` [C07]|读的人知道是没做，不是漏了|把其中一样写成 0，验收必须不过|

改动之后，只重跑受影响的那几项和一次三颗完整路径。没有改到的结果照用，不重做。

## 三　你草稿里问我的五处，先答

我读了你 01:12 的草稿 [N02]。

1. **2,000 个逐次均值：留。** 只放每颗的私有记录，不进合并文件，不外传。登记页已这样写 [C08]。
2. **两份日志等同于标签：同意。** 只留私有区，放行件里不会写“日志不含真值信息”。
3. **合并比修订 02 多两样：** 登记页已写明五项都合并、带是 MTR 新加的 [C09]。
4. **没过门的那一颗：** 照你写的做，登记页同此 [C10]。
5. **站点号、并列规则和不做的几样：** 登记页已写进去，等负责人签。

第 1 到第 5 条在交付里各留一句即可，不用再列成待定。

## 四　交付

仍是那一件合并交付，目标 12 月 23 日 12:00。08 C 的查看时点不变。

```access
READ | pc | T5\cl1335_mtr_womd_s7_registration
READ | pc | T5\cl1334_first_read_fields
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields
```

```claims
C01 | sha | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 275fcb6611548dd9ed81251b08afa6060ddb9e9c09d5f5fb9e5d81ccc4d802ed
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection33.py | 44 | contains "S1 and S2, on the same scenes as they are"
C03 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 23 | contains "S1, S5, S6 and S7 are all read on the WOMD evaluation set"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\endpoint36.py | 118 | contains "len({d['windows'] for d in have.values()}) <= 1"
C05 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 108 | contains "A roster that differs between passing seeds gives no pooled band"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r8.py | 450 | contains "x.index==pin(index)"
C07 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 38 | contains "Not computed at S7, and written as absent in the output"
C08 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 128 | contains "They do not enter the joint product and are not exported"
C09 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 109 | contains "MTR's pooled band has no AutoBot counterpart"
C10 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 100 | contains "with a failed seed's values archived and not interpreted"
C11 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r8.py | 75607e340b5864d05620565af29f4ad722edb13a08527d600410b59d8d889e1f
N01 | nocode | 分级说明
N02 | nocode | 草稿 body38.md 还会改，只说明我读的是哪一版，不作依据
```
