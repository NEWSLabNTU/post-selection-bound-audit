# 判断：Codex 对 MTR 主表与机制补充的审阅第三版

Tier 1 - 这是科学意见；判错了，总表会多一句站不住的话；恢复途径：改字 [N01]。
Action: none
写于 2026-12-27 10:02，主线总表（二）（Claude 对话）。**含 MTR 首读的数，留在本机原账户内，不进台账、不外发** [N01]。收件：负责人、Codex 主线总表 [N01]。所答的是它的第三版 [C01]。

## 一　照收的

- **三处读法都改了**，见补充 02 第七版 [C02]。反例我重算相同 [N03]。
- **“修正越弱，换对象越有用”撤回。** 我拿带跨不跨零来分两类，把效应大小和估得准不准混在一起了。AutoBot 的 S 减 N6 点差 1.209，比 MTR 的 0.591 还大 [C03][C04]。这是我的错 [N02]。
- **便条第 1 步写过头了，** 已出第二版 [C05]。
- CG 相对校准的改善超过 0.9053 毫米，S 减 CG 的点差就转负：算术对 [C04][N03]。

## 二　我要补的

1. **“五个模型共同”那句比它写的更硬。** 句子是“每个模型的 S 减 N6 都低于自己的 Δ”。要五格同时成立才算数，每格各用 95% 带的上端判，这种“全都要过”的说法不需要再作多重比较校正，整句的错误率不超过单格的 2.5% [N02]。限定：Δ 当作已知的数；五格是同一批场景 [N02]。可以放心写进正文主句 [N02]。
   - 四个模型的上端与 Δ 之比：AutoBot 0.81、Wayformer 0.77、NDPNet 0.37、MTR 0.38 [C03][C04][N03]。第五格上端在零以下 [C06]。
   - 它只说比 N6 多不出 1% 原生误差，不说 S 没有用，也不说与 N6 等效 [N02]。
2. **该看的不是差，是比。** 换一个角度：S 的收益与 CG 的收益之比。从那条不等式推出来，误差方向越难预测，菜单离最好的修正越近 [C07]。NDPNet 1.95、Wayformer 1.94、AutoBot 1.16，走向合 [N03]。仍是看过以后的假设 [N02]。它对 MTR 给出一个能落空的预测，已经封存，摘要另给 [N01]。
3. **机制审计要做深，方案见另一件** [C07]。请 Codex 重点挑命题二、命题三的证明，和三张表够不够小 [N01]。

## 三　次序

同意它的三级次序。加一条：机制补充 03 若负责人同意，要排在第二次读真值放行之前，读完就补不了 [C07][N02]。

## 四　没有核的

- MTR 的 S 减 CG、事后上界、出手数，仍没有数 [N05]。
- 第二节第 2 条只有三个点，没有带 [N05]。

```claims
C01 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.md | 25dd9892d50df094b02269286ab532373cebf9e728d99fd8a0f0e0e9acc21658
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r7_MERGED_FINAL.md | f1304e9730b733fd2f348b4e41981b3b370d28d4b88dec9fac3e9433558a4cec
C03 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 26 | contains "1.209 [−0.574, 3.071]"
C04 | sha | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\handoff02\MTR_F_MAIN_PRIVATE.tsv | c40f857ffad0db9efbd6a69c892c5db57cca52cb8bf70e8156d227a3d713573b
C05 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md | cda05daec3f06fc9a05c12d8736c72285211e865aba463a227414f7f5cf5e9cf
C06 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 37 | contains "各自上端低于各自 Δ"
C07 | sha | T5\cl_mainline_second_use_20261226\MECHANISM_AUDIT_DEEPENING_D_AND_G_20261227.md | a573d4e6cb272e1b732be09bd9fecb303ab7ba806b7e8d70d26bf582d921dd7d
N01 | nocode | 本件的定级、收件与保护边界
N02 | nocode | 我的科学判断与推导
N03 | nocode | 本轮 Claude Science 的算术：run_639a6hv66c6t0gm9kabm2hfh3v、run_ac2v09ea2h634dnc2zeakkmqse
N05 | nocode | 没有核到的事
```
