# 签字记录：MTR nuPlan 06、07 的两句（打乱次序超线、装批差异）

Tier 3 - 若这里记错，开发集评分的两道关口会按没有签过的话、或抄错的话放行；四次读取另批，批之前都能改正 [N01]。
Action: none
写于 2026-12-26 10:59，主线总表（二）（Claude 对话）。本件记负责人对两句的签字。它不批读取，不开标签 [C07][C12]。收件：统筹，转 MTR nuPlan 会话 [C12]。

## 一　负责人的话

- 原话：“句一，句二我签。”时刻记在原话记录件第 1 行 [C01][C02]。
- 原话记录件由统筹存档，摘要 57a982ece3f33a85be36f7c7532f423aec3cd1cfec83b4e8c19d8593d8a5deed [C03]。
- 句一、句二指判断件第四节的两句，判断件摘要 a3f7a695a34d7e2170cdf2e3c840de60fd312fef8a38ccffd5ee7ebd82a7cb8d [C04]。更正件 01 写明两句措辞不变 [C08]。

## 二　签的两句

两句由脚本从判断件按行读出，没有手抄；行号见出处 [N02]。

| # | 判断件里的位置 | 签的话 | 出处 |
|---|---|---|---|
| 句一 | 第四节，打乱次序超线（06、07）| MTR nuPlan 06、07 的打乱次序核对超过 1 毫米线，我已知悉。原因已查明：模型挑最近 7 个邻居时，等距的地图折线按输入次序取舍，另有单精度舍入。1 毫米线不改，结果照“超线”登记。两份账里每个动作的对象次序固定；在此前提下，这两颗的开发集评分不因这一项被拒。论文须写明 MTR 的输出随周围对象的存放次序而变，并在事后上界旁报次序对照的量级。 | [C05] |
| 句二 | 第四节，装批差异（06、07）| MTR nuPlan 06、07 正式账与证书账的全量比较有超过 1 毫米的差，我已知悉。原因已查明：单精度舍入，被等距地图折线的取舍放大。处置：以正式账为准，证书账不替换正式账，留在比较里；首选不同的动作照登记计数并报告。 | [C06] |

## 三　这两句管什么，不管什么

- 管：06、07 两颗的次序处置件与装批处置件的签字栏。执行会话自己的填写程序从这三份件读：本记录、原话记录件、判断件；它要求本记录里写有后两份的摘要，上面第一节已写 [C10][C11]。
- 执行会话 12 月 25 日的报告说，两句与它备好的两种处置件内容对得上 [C09][C13]。
- 不管：四次读取。签这两句不等于开标签，四次读取另签；统筹转来的话里也写明四次读取未批 [C07][C12]。
- 1 毫米线不改，结果照“超线”登记；证书账不替换正式账。这两点都在签的话里 [C05][C06]。

## 四　签字以后

- 执行会话照它自己的填写程序填签字栏并过两道关口，这一步不读标签、不评分 [C14][N03]。
- 四次读取之前我还欠一件：更正后的开发集评分走查与证据清单，我还没有精读；读完再请负责人批读取 [N04]。
- 句一要论文在事后上界旁报次序对照的量级。登记的次序对照是 07 那一颗的两种写回比较，量级已在执行会话报告的第六节；06 没有这一项，不另加 [C09][C15]。

```claims
C01 | line | T5\cl1347_coordinator_20261226\OWNER_SIGN_TWO_SENTENCES_FSTAT_7B_1045_20261226.txt | 3 | contains "句一，句二我签。"
C02 | line | T5\cl1347_coordinator_20261226\OWNER_SIGN_TWO_SENTENCES_FSTAT_7B_1045_20261226.txt | 1 | contains "2026-12-26 10:45"
C03 | sha | T5\cl1347_coordinator_20261226\OWNER_SIGN_TWO_SENTENCES_FSTAT_7B_1045_20261226.txt | 57a982ece3f33a85be36f7c7532f423aec3cd1cfec83b4e8c19d8593d8a5deed
C04 | sha | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | a3f7a695a34d7e2170cdf2e3c840de60fd312fef8a38ccffd5ee7ebd82a7cb8d
C05 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 36 | contains "MTR nuPlan 06、07 的打乱次序核对超过 1 毫米线，我已知悉。原因"
C06 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 40 | contains "MTR nuPlan 06、07 正式账与证书账的全量比较有超过 1 毫米的差，"
C07 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 32 | contains "签这两句不等于开标签，四次读取另签"
C08 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\CORRECTION_01_ORDER_READING_20261225.md | 5 | contains "两句签字措辞不变"
C09 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN_DEV_PREP_20261225.md | 104 | contains "和这两种处置件的内容对得上"
C10 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\fill_signatures.py | 28 | contains "句一，句二我签"
C11 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\fill_signatures.py | 29 | contains "the record does not name the words and the judgement by digest"
C12 | line | T5\cl_mainline_owner_20261226\RELAYED_MSG_1046_CONSULT_DELIVERY_AND_COORDINATOR_20261226.txt | 16 | contains "请写两句的签字记录，写好转 MTR nuPlan 会话。四次读取未批。"
C13 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN_DEV_PREP_20261225.md | 29b6448e70a2f15e63d5b03917f9922bb6342a7e0ead32ac74fb9d10ea43b1b3
C14 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\fill_signatures.py | 2 | contains "Label-free, no scoring."
C15 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\CORRECTION_01_ORDER_READING_20261225.md | 22 | contains "对象仍是 07 那一颗的两种写回比较"
N01 | nocode | 本件的定级与性质
N02 | nocode | 两句的取法：脚本从判断件原文读出
N03 | nocode | 签字以后由执行会话做的事；排期归统筹
N04 | nocode | 我还欠的精读
```
