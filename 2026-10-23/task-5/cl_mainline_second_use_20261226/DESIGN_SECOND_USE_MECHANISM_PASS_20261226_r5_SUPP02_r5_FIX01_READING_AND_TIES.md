# 补充 02 第五版的改错页 01：含零怎么写，并列规则写全

Tier 3 - 机制读取是第二次用真值；读法写窄了，会把“没分出来”写成“多余”；恢复途径：放行之前都能改，本件不批读取 [N01]。
Action: none
写于 2026-12-27 01:10，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。第五版正文不动 [C01]，本件改它两处，与它合读 [N01]。**负责人同意第五版时，请连同本件一起同意** [N01]。没有加组合、问题或读取 [N01]。

## 一　第 59 行换成下面这段 [C02]

原句说第一问含零“有两种可能” [C02]。漏了三种，Codex 指出，对 [C03][N02]。改为 [N02]：

> 第一问的配对带含零：本次没有分出再查本窗的净收益，照报点值和带的上下端。原因可能是便宜修正已把好处拿回来；候选里有新东西，但对平均误差没有用；窗数不够；不同的窗一赚一赔抵掉；样本有限，拟合有误差。这一项分不开，所以不写“查询多余”“学生等效”或“信息无用” [N02]。

另加一句：带是把权重固定后重抽的，没有算进重新训练和事后选分组的波动 [C04][N02]。

## 二　“继承”那一行的规则写全 [C06]

- **底自己有并列时，** 以全零权重为出发点 [C05][N02]。
- **“训练误差降了多少”，** 用外折以外全部可替换窗的平均误差算，两个速度组按窗数合在一起 [C05][N02]。
- **不超过 1e-6 毫米就逐项继承，** 新加的一路记零；超过，取最优，并列时取离出发点最近的 [C05][N02]。
- 1e-6 毫米是数值容差，不是论文里“差不多一样”的界线 [C05][N02]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md 本件改它两处，其余仍有效 [N01]

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 338591f39bff233c72062533f2ab0645792b55e96cd248b08572e98e1c0784ce
C02 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 59 | contains "第一问含零有两种可能"
C03 | line | T5\cl_mainline_private_20261226\student_review_20261227\FIVE_FITS_FINAL_SCIENCE_REVIEW_20261227_r3.md | 92 | contains "漏掉了实有收益而精度不足"
C04 | line | T5\cl_mainline_private_20261226\student_review_20261227\FIVE_FITS_FINAL_SCIENCE_REVIEW_20261227_r3.md | 92 | contains "权重固定的重抽也未计入"
C05 | line | T5\cl_mainline_private_20261226\student_review_20261227\FIVE_FITS_FINAL_SCIENCE_REVIEW_20261227_r3.md | 77 | contains "以零向量为参照"
C06 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 32 | contains "原样继承"
N01 | nocode | 本件的定级、收件、与第五版的关系
N02 | nocode | 读法、规则与我的科学判断
```
