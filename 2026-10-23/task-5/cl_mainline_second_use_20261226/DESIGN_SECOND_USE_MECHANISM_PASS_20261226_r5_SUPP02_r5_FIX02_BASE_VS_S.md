# 补充 02 第五版的改错页 02：补一行读法，便宜修正对单用的 S

Tier 3 - 机制读取是第二次用真值；漏了这一行，审稿人最可能问的那一句仍然答不上来；恢复途径：放行之前都能改，本件不批读取 [N01]。
Action: none
写于 2026-12-27 01:55，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。与第五版正文、改错页 01 合读，那两件不动 [C01][C02][N01]。**没有加组合、拟合或读取，用的都是第五版已经要存的逐窗误差** [C03][N01]。负责人同意才生效 [N01]。

## 一　漏了什么（我的错）

第五版写了做这件事的理由：审稿人问“把你的修正在低速关掉，S 还领先吗” [C04]。可读法表五行里，没有一行直接拿“底”比单用的 S [C05][N02]。底，就是不查候选、按速度分两份权重的便宜修正 [C06]。

这一轮的数说明它要紧 [N02]：
- 总表里“S 胜过十条修正”，比的都是一条修正用到底 [C07]。Wayformer 是十条同时带都在零以上的那一格 [C08]。
- 若给每个速度层各挑一条最好的便宜修正（看过结果再挑），AutoBot 全体上 S 从领先变成落后 3.276 毫米 [C09][N03]。这个数偏向对手；粗算改成只用训练折来挑，仍落后 2.6 到 2.8 毫米 [N03]。粗算是按所存的带造噪声得到的，不是实测 [N03]。
- Wayformer 没有分速度层的表 [C10]，所以同样的问题在它身上现在答不了 [N02]。

## 二　补的这一行，接在读法表五行后面

| 问什么 | 看哪个差 | 可以写的 [N02] |
|---|---|---|
| 按速度分权重的便宜修正，赶不赶得上单用的 S | 底，减去，单用 S | 带在零以上：单用 S 更准，领先的不只是单条固定修正。含零：没有分出，报点值和两端。零以下：不查候选的这套修正更准；这一格写 S 时，写明它胜过的是单条固定修正 |

- 符号沿原表，正数表示后者更准 [C11][N02]。
- 四格都报；可替换窗为准，与原表相同 [N02]。
- 底多学了几份权重，用的信息和训练窗与 S 相同，所以比得公平；论文里写明它多了这几份权重 [N02]。

## 三　第一问和这一行，另按三段报

v0–v2、v3–v6、v7–v9 各报窗数、每窗均值和带 [N02]。**只作描述，不配读法；权重仍是两份，不改成三份** [N02]。

用处：Codex 这一轮指出 AutoBot 高三层、NDPNet 低三层最值得解释 [C12]。便宜修正按速度配好以后，那两处还剩不剩，看这几行就知道 [N02]。

## 四　核对用的一条等式

逐窗都要成立 [N04]：（底减单用 S）=（底减底加学生）+（底加学生减合用）−（单用 S 减合用）。右边三项原表已经要报 [C05][N04]。该失败的例子：把底换成带门整段修正，或把第三项的符号写反 [N04]。

## 五　它值不值

- **作用：** 第三项审计里“改变输入对象还能多给什么”，对手从一条固定修正，换成一套按速度配好的修正 [N02]。
- **会改什么：** Wayformer 上带若在零以上，正面结论更硬；AutoBot 上若在零以下，就写便宜修正够用 [N02]。
- **花费：** 多报一行和一张分段表，不多拟合，不多读真值 [C03][N02]。
- **不做会丢什么：** 误差已经存了却没有事先写读法，事后再补就成了看过结果的说法 [N02]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md 仍有效，本件补它一行读法 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md 仍有效，与本件并用 [N01]

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 338591f39bff233c72062533f2ab0645792b55e96cd248b08572e98e1c0784ce
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md | e90bf999a9de1a74882c9bdebe1b6aa0ebb699685c1b512a9101d991a729089e
C03 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 35 | contains "逐窗存五份误差，连同 CG(F0)、单用 S 的误差"
C04 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 69 | contains "把你的修正在低速关掉"
C05 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 56 | contains "原来的单用 S 减去合用"
C06 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 30 | contains "最低三个速度层一份，其余七层一份"
C07 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 116 | contains "它不能约束逐窗动态选择"
C08 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 114 | contains "1.773 [0.540, 3.006]"
C09 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\records\layer_choice.txt | 60 | contains "resid=-3.275744250"
C10 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 49 | contains "没出表"
C11 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 48 | contains "正数表示后者更准"
C12 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\SPEED_AND_CALIBRATION_REVIEW_20261227.md | 46 | contains "两处正差是最值得解释的样本现象"
N01 | nocode | 本件的定级、收件、与正文和改错页 01 的关系
N02 | nocode | 要补的读法、分段报法与我的科学判断
N03 | nocode | 本轮 Claude Science 的复算与粗算：run_k7292bg1pg9k58et0ne6r9mpk8、run_vjejzf3pfgqqrek2pnt8z3z31t；粗算假定各层的带近似正态、两臂相关取 0.5 与 0.7
N04 | nocode | 由定义推出的恒等式与它的该失败例子
```
