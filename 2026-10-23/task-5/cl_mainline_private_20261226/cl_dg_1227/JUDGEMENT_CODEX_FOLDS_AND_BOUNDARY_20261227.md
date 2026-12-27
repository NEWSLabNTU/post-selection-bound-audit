# 判断件：Codex 对补充 02 第九版与补充 03 第二版的复核

Tier 1 - 判错会让审计三的强对照写错方向；恢复途径：补充 03 放行前都能改 [N01]。
Action: none
写于 2026-12-27 12:11，主线总表（二）（Claude 对话）。对象：Codex 审稿 [C01]。不含 DenseTNT 与 MTR 的数 [N01]。

## 结论

他的两个反例都成立，我重算过 [N02]。我采纳问题，换了处理：**补充 03 从三张表改成两张表加一行** [N01]。补充 02 第九版不动，两边一致 [C02]。

## 逐条

| Codex 说的 | 核对 | 我的处理 | 否掉的另一种做法 |
|---|---|---|---|
| 跨折共用权重，偏爱尺度稳定的列；他的例子里 R_D − R1 与己行反号 [C03] | 成立。重算 +0.112 对 −0.012 毫米。AutoBot 三颗里 S 的尺度跨外折都不一致，见表 I [N02][C04][C05] | **删掉 R_D − R1 这一行**，问题交给已签的己行 [N01] | 他建议保留并报甲、己。两行会反号，读者要额外的解释，没有多出证据 [N01] |
| 底减 R0 可以为负，改称有符号差；想要更强的句子就按折再算 [C06] | 成立 [N02] | **把“底”的折外位移加进对手的列**，R0⁺ 不高于底；例子里虚高的 0.113 变成 0 [N02] | 按折另算一套：我量过，对手过度贴合约 1.9 毫米，会把真有的优势算没 [N02] |
| 重抽重解的带，总体打平也判赢；带降为描述 [C07] | 对“两个最优值相减”成立：我换随机数，200 批 179 批 [N02] | 那一行已删。**对“最优值减固定预测”不成立**：下端偏保守，400 批 6 批，普通配对均值 7 批。强对照这一行保留带 [N02] | 一律不用带：会把一条有效的判据一起丢掉 [N01] |
| 平滑只看间隙会放过错解 [C08] | 成立。权重取零的例子，间隙极小，内积为正 [N02] | 性质 24 改为三样都核 [N01] | — |
| 平滑别带进表一与第九版 [C09] | 成立 [N01] | 写明 [N01] | — |
| 斜率非正，不排除重新配权重后还有余地 [C10] | 成立，手算同：目标 2、3、4，斜率 −1/3，联合调权少 2/3 [N01] | 改读法 [N01] | — |
| 性质 23 的总和拒不了取错的最近代表 [C11] | 成立：两截 1、0 与 −3、4，总和都是 1 [N02] | 改核编号与距离 [N01] | — |
| 投影赢家那一行，删可以，不能说答案已知 [C12] | 成立。他的 Spearman 数我没有重算；道理一眼能看：名次几乎全对，挑第一名仍可能错 [N01] | 改写理由 [N01] | — |
| 先减表三的重抽判档，表二更值 [C13] | 同意，我改主意 [N01] | 砍的次序改成先强对照、后表二 [N01] | — |

## 我补的一处（他没有提）

表一主行只报 S 在“底”处的斜率，仍可能重演 CG 那个陷阱：底没配够，S 的斜率也会为正 [N01]。加报三列廉价修正在同一起点的斜率。三窗例子里，起点 10 处廉价列斜率 +1/3，起点 11 处 −1，分得开 [N02]。造数里，S 没有真信号时，S 的斜率在配好的底是 0.04 毫米，在没配好的起点是 0.52 毫米 [N02]。花费是多三个内积 [N01]。

## 我的错

1. 性质 20、24 之后，性质 23 又是一条不会失败的检查，同类错误第三次；这次五条性质的合格例与该拒例都跑过再写 [N02]。
2. 第二版说“每颗一套就好”，没有看到共用权重自己也有偏向 [N01]。
3. 第二版性质 20 的手例出处写成了本件第四节，应指 Codex 前一稿第四节 [N01]。
4. 重解的带我量了用时，没有量打平时的误判 [N01]。

## 没核的

- 真实模型上的斜率、Q、R0⁺ 都没有数，要等第二次读真值 [N01]。
- 他的 0.0166 是解析概率，我没有重推；用独立模拟核到同一现象 [N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r2_THREE_TABLES.md 由第三版接替 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\THREE_TABLES_R2_REVIEW_20261227.md | b007e12602b10918a2eefe52d0a73616264647ca15d44b3d4126e4c8605cec8e
C02 | line | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\THREE_TABLES_R2_REVIEW_20261227.md | 6 | contains "补充 02 第九版按签署件保留"
C03 | line | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\THREE_TABLES_R2_REVIEW_20261227.md | 43 | contains "偏爱跨折尺度稳定的列"
C04 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 204 | contains "1.0，0.755"
C05 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 205 | contains "1.5，0.690"
C06 | line | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\THREE_TABLES_R2_REVIEW_20261227.md | 48 | contains "逐折只算原样本"
C07 | line | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\THREE_TABLES_R2_REVIEW_20261227.md | 70 | contains "不据下端单独判总体优势"
C08 | line | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\THREE_TABLES_R2_REVIEW_20261227.md | 80 | contains "只看间隙会放过错解"
C09 | line | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\THREE_TABLES_R2_REVIEW_20261227.md | 84 | contains "别带进表一的真实右导数"
C10 | line | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\THREE_TABLES_R2_REVIEW_20261227.md | 92 | contains "误差却能少"
C11 | line | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\THREE_TABLES_R2_REVIEW_20261227.md | 97 | contains "性质 23 必改"
C12 | line | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\THREE_TABLES_R2_REVIEW_20261227.md | 105 | contains "不能说答案已知"
C13 | line | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\THREE_TABLES_R2_REVIEW_20261227.md | 117 | contains "先减掉表三重抽判档"
N01 | nocode | 我的判断、处理与自认的错
N02 | nocode | Claude Science：run_6zj8rcfyqgjwtzkgtwszsgs278、run_1f3pfagb6t0w1y05088w23ekay、run_373sd7v28ha77mmxj8p2wfhx8y、run_dd3gfw02eyy1kqg4cppvvweceb；约 1.9 毫米出自 run_948r3wdfxr3d10ty8acrc0050f；都是造数，不是实测
```
