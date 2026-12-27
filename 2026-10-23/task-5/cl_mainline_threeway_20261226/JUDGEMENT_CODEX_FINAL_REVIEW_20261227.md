# 独立判断｜Codex 对第五版的终审：同意收口，低速那一句要改准

Tier 1 - 这是科学意见；判断错了，总表 4.4 会多一句读偏的话；恢复途径：改字 [N01]。
Action: none
写于 2026-12-27 01:09，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。所判的是 Codex 审阅稿第三版 [C01]。本件不含 DenseTNT 的数 [N01]。

## 一　结论

1. **第五版收口。** 两处小错另写改错页 01，不加项 [C02][C03][N01]。
2. **重复列那件事，我上一件说错了一句。** 我说要两件事同时发生才会出假差额；它的新例子里，主对照每一窗都不同于学生，旧规则照样多出 4/75，我重算相同 [C04][N03]。规则已经改掉，不影响第五版 [N02]。真数据上仍难碰到：两千行连续数据里重复一列，权重合计最多变 8e-9 [N03]。
3. **M1 这一项发现是对的，但最该写的那句它没写出来。** 见第二节 [N02]。
4. **出手次数的界收紧得对，** 主对照每次至少亏 12.527 毫米，我重算相同 [C05][N03]。到此为止，放附录，不再往下收 [N02]。

## 二　低速：不是“换个门就翻转”，是“低速最好不动”

Codex 的读法：方向不变，把门和步长换成 N6 的，S 对它的低速差从 +8.293 变成 −1.042，所以比较对象很要紧 [C06]。数对 [N03]。但把每条路都对着校准看，更简单 [N03]：

| 每窗，相对校准，毫米 | 主对照 | S | N6 | M1 |
|---|---|---|---|---|
| AutoBot 低三层 | −9.407 | −1.113 | −0.075 | −0.072 [N03] |
| NDPNet 低三层 | +0.009 | +1.112 | +0.015 | +0.014 [N03] |

- N6 和 M1 在低速几乎没动。所以 S 减 M1，差不多就是 S 对“什么都不做” [N02]。
- AutoBot 上，车几乎静止时，S 自己也是亏的，三个层的点值都为负，第一层的带在零以下 [C07][N03]。它对主对照领先 8.293，是少亏，不是多赚 [N02]。
- NDPNet 上，S 是真赚，三个层的带都在零以上 [C08][C09][C10]。
- “不动”就是登记里的校准 C，不用新立对照 [N02]。

**总表 4.4 建议用下面这段，代替它的草稿** [N02]：

> AutoBot 的 WOMD 最低三个速度层里，相对校准，带门整段修正每窗变差 9.407 毫米，S 变差 1.113 毫米，N6 与 M1 分别变差 0.075 与 0.072 毫米。S 对带门整段修正领先 8.293 毫米，来自少亏。NDPNet 的同样三层里，S 每窗改善 1.112 毫米，其余三条的改变都不到 0.02 毫米。两格的切点不同，都是看过结果后的描述 [N03]。

- **作用：** 第三项审计里，把“少亏”和“多赚”分开 [N02]。
- **会改什么：** 不把 AutoBot 的低速领先写成换对象的好处；NDPNet 的可以写 [N02]。
- **花费：** 已有的数。**不做会丢什么：** 读者从它的草稿里看不到 S 在低速自己也亏 [N02]。

## 三　统筹问的中段与高段

同意 v3 到 v6、v7 到 v9，另发便条 [N01]。它不是首读后才定的：Codex 的补页在 06 开标签前约六小时就是这样分的 [C11][C12][N02]。事先页漏写分界，是我的疏漏 [N02]。

两格按这个分界，每窗 S 减主对照 [N03]：AutoBot 中段 −6.133、高段 +7.458；NDPNet 中段 +0.040、高段 −0.014 [N03]。这个样子现在只在 AutoBot 上有 [N02]。

## 四　它说对、我照收的

- 第一问为正，也可能是学生不够强，不能写“候选有先验之外的新信息”；第五版已经这样写 [C13][N02]。
- Wayformer 是最能改变论文判断的一格：S 对最强固定修正的可替换窗差，带的下端仍为正 [C14][N02]。

## 五　没有核的

- 学生在真实数据上能学多像；第五版要算多久 [N05]。
- MTR 的主表与保留项名单，我还没有见到 [N05]。
- MTR 要不要也做五种组合，等看到主表再议，现在不提 [N02]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md 仍有效，与改错页 01 合读 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\student_review_20261227\FIVE_FITS_FINAL_SCIENCE_REVIEW_20261227_r3.md | 938998446356284119602cbd7e885273614a2354f2a752d996e140d995ef45c5
C02 | line | T5\cl_mainline_private_20261226\student_review_20261227\FIVE_FITS_FINAL_SCIENCE_REVIEW_20261227_r3.md | 7 | contains "建议按第五版收口"
C03 | line | T5\cl_mainline_private_20261226\student_review_20261227\FIVE_FITS_FINAL_SCIENCE_REVIEW_20261227_r3.md | 92 | contains "漏掉了实有收益而精度不足"
C04 | line | T5\cl_mainline_private_20261226\student_review_20261227\FIVE_FITS_FINAL_SCIENCE_REVIEW_20261227_r3.md | 74 | contains "4/75"
C05 | line | T5\cl_mainline_private_20261226\student_review_20261227\FIVE_FITS_FINAL_SCIENCE_REVIEW_20261227_r3.md | 38 | contains "至少 12.526 mm"
C06 | line | T5\cl_mainline_private_20261226\student_review_20261227\FIVE_FITS_FINAL_SCIENCE_REVIEW_20261227_r3.md | 9 | contains "+8.293 mm 变成 −1.042 mm"
C07 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 650 | contains "AutoBot v0"
C08 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 640 | contains "NDPNet v0"
C09 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 641 | contains "NDPNet v1"
C10 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 642 | contains "NDPNet v2"
C11 | line | T5\cl_mainline_private_20261226\ROUTE_AND_SPEED_20261226.md | 17 | contains "v3–v6"
C12 | line | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WOMD_FALLBACK_POSTJOINT_20261226.md | 9 | contains "06 在 20:32:27"
C13 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 58 | contains "不写“替换带来先验没有的信息”"
C14 | line | T5\cl_mainline_private_20261226\student_review_20261227\FIVE_FITS_FINAL_SCIENCE_REVIEW_20261227_r3.md | 106 | contains "投影带 [0.540, 3.006]"
N01 | nocode | 本件的定级、收件、与同批件的关系
N02 | nocode | 我的科学判断、自认的错与建议
N03 | nocode | 本轮 Claude Science 的复算与造数：run_xqb5bptravxgrvs5tmpbgshfxf；真实数字由所存二十行重算，造数单位任意
N05 | nocode | 没有核到的事
```
