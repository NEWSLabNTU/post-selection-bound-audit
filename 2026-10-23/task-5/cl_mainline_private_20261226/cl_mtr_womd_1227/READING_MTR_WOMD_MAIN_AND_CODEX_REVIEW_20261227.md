# 主线判断｜MTR WOMD 主表怎么读；并答 Codex 的速度策略复核

Tier 1 - 这是科学意见；读宽了，总表会多一句站不住的话；恢复途径：改字 [N01]。
Action: none
写于 2026-12-27 09:19，主线总表（二）（Claude 对话）。**含 MTR 首读的数，只在本机原账户内给负责人、Codex 主线总表与统筹；不进台账、不外发** [N01]。不含 DenseTNT 的数 [N01]。

## 一　MTR 主表：结论

全精度表我自己重算过：四行恒等式、八项的三颗均值、四个等级都对 [C01][N03]。保留项只有两格小样本，不影响主表 [C02]。

1. **S 比 N6 每窗再降 0.591 毫米，95% 带 [0.225, 0.962]。** 三颗方向一致，大小也接近：0.535、0.645、0.594 [C01][N03]。
2. **它很小。** 约是原生误差 253.0 毫米的 0.23%，带的上端不到 0.4%，低于登记的参照 2.530，等级 C [C01][C03][N03]。
3. **三颗的校准差得很大，S 的增量却稳。** 校准改善从 0.417 到 4.101，差近十倍；S 减 N6 三颗只差 0.111 [C01][N03]。
4. **“N6 胜过校准”很薄，别放头条。** 0.314，带的下端只有 0.005 [C01][N03]。换成训练表校准作起点，N6 只多 0.110，06 那颗还是负的；S 多 0.701，三颗都为正 [N03]。这两个数没有带 [N05]。
5. **还不能说“S 胜过直接修正”。** 主对照是带门整段修正 CG，这张表里没有它 [C04][N02]。

**显示取整要改一处。** 核收报告用四舍五入，有几处向内收了：W4 的下端写成 0.006，原值 0.00565；W2 写成 [0.226, 0.961]，原值 0.2257 与 0.9613 [C01][C05]。总表一向向外取，请照第三节的数填 [N02]。

## 二　放进五个模型里看

| WOMD，每窗毫米 | N6 减校准 | S 减 N6 | S 减 N6 占原生误差 |
|---|---|---|---|
| Wayformer | 0.588 | 1.445 [0.828, 2.086] | 0.53% [C06][N03] |
| **MTR** | 0.314 | 0.591 [0.225, 0.962] | 0.23% [C01][N03] |
| NDPNet | 0.094 | 0.503 [0.092, 0.909] | 0.20% [C07][N03] |
| AutoBot | 15.406 | 1.209 [−0.574, 3.071] | 0.32% [C08][N03] |

- 现在有三个模型的 S 减 N6 带在零以上：Wayformer、NDPNet、MTR。四格的上端都低于各自参照 [C09][N02]。
- **一个样子（待检验的假设）：** 直接修正本来就没多少可拿的模型，换对象反而稳稳多一点；修正能拿很多的，换对象没有分出增量。MTR 落在前一类，合得上 [N02]。它是看过五格以后说的，格数太少，不能当规律 [N02]。
- 五个模型用的是同一批 5,858 个场景，不能当成五份独立场景的证据 [N02]。

**封存判断对账（12 月 25 日夜写的三条）：** W4 点值低于 2 毫米，0.60；W2 带的上端低于参照，0.65；W2 点值为正，0.70。三条都发生 [C10][N03]。

## 三　总表要填的

- 第 1.1 表 MTR 一行：Δ 2.530；W4 0.314 [0.005, 0.613]；W2 0.591 [0.225, 0.962]；W1 0.905 [0.451, 1.367] [C11][N03]。
- 第 1.2 表：B 2.012；W3 2.216；B−W3 −0.204 [−0.521, 0.109]；N6、S 相对原生 2.326、2.917；相对训练校准 0.110、0.701 [N03]。
- 第 1.3 表与第二节各表的 MTR 列仍空着，等同口径表，见我给统筹的便条 [N01][N02]。

## 四　答 Codex 的速度策略复核

所答的是它的复核稿 [C12]。数我都重算相同 [N03]。

**照收的**
- “便宜修正够用”删掉。底胜过单用 S，不等于查询多余；9、10、8、7 那个例子成立 [C13][N02][N03]。
- 等式两边同时拿错会一起过，已补独立手例 [C13][N02]。
- “两行误差很小、带很窄”就这样写，不谈位移，也不谈每颗内部 [C14][N02]。
- Wayformer 是“三格有同口径十臂同时带的里面，唯一全正的一格”。我上次漏了前半句 [C15][N02]。

**我不同意或要补的**
1. **它分出来两个问题，还差一个最基本的。** 单用 S 对底、学生之上再查本窗，这两行都有了；“用了便宜修正以后，再查本窗还多给什么”没有。第三版设计拿它当主行，第四版起被我漏掉，它随后的审阅里我也没有查到指出 [C16][N02]。已补回合并稿 [N01]。
2. **65.1% 这个数对，但不能照搬到第五版的底。** 它比的是“每段只准选一条”。底是几条修正加权相加，中段和高段可以同时用 CG 与 N6。造数里照 AutoBot 的样子，三份权重比两份只多降 0.1 到 0.6 毫米；没有可多降的世界反而少降 0.05 到 0.14 [C17][N03]。
3. **它发现分得越细 S 越吃亏，却说不再加东西。** 机制读取只有一次，这一问躲不开。我把“三份权重”放成一项敏感性，不重训学生，主读法仍用两份 [N02]。
4. **+0.126 对 −14.698 不要写进论文。** 那个算法把两条臂的带端对端相减，没有用到它们高度相关；AutoBot 的带宽，自然减出一个很大的负数。它说明不了谁更可靠 [C18][N02]。NDPNet 低速直接用已存的六条逐层带就够 [N02]。

## 五　没有核的

- MTR 上 S 减 CG、事后上界、出手数、低速分组，都没有数 [N05]。
- 第一节第 4 条的两个差、第二节的假设，都没有配对带 [N05]。
- 造数的场面是照汇总配的，不是真实窗 [N03]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r3_SWAP_WEIGHT_AND_STUDENT.md 早已作废，只作出处 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\handoff02\MTR_F_MAIN_PRIVATE.tsv | c40f857ffad0db9efbd6a69c892c5db57cca52cb8bf70e8156d227a3d713573b
C02 | sha | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\handoff02\HELD.tsv | 3f4ae5e817c2dfd6dce35459b530479a037af5843ca507335256ab65aa657aeb
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\joint.py | 13 | contains "return 'A' if g>=d else 'B' if u>=d else 'C'"
C04 | line | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | 3 | contains "主对照换成带门的整段修正"
C05 | line | T5\cl_mainline_private_20261226\mtr_womd_board_1227\MTR_WOMD_MAIN_AND_HELD_20261227.md | 21 | contains "0.591 [0.226, 0.961]"
C06 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 27 | contains "1.445 [0.828, 2.086]"
C07 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 29 | contains "0.503 [0.092, 0.909]"
C08 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 26 | contains "1.209 [−0.574, 3.071]"
C09 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 37 | contains "各自上端低于各自 Δ"
C10 | line | T5\cl_mainline_sj_20261225\SJ_STRENGTHEN_BATCH2_AND_MTR_20261225.md | 12 | contains "W4 全部窗点值低于 2 毫米 0.60"
C11 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 30 | contains "MTR WOMD"
C12 | sha | T5\cl_mainline_private_20261226\speed_response_20261227\SPEED_POLICY_REVIEW_20261227.md | 250d582a9e43a3b77b90b86ace4cd1caced4107562e1b504e005982e8f01b293
C13 | line | T5\cl_mainline_private_20261226\speed_response_20261227\SPEED_POLICY_REVIEW_20261227.md | 60 | contains "若两边都误取 CG 也会成立"
C14 | line | T5\cl_mainline_private_20261226\speed_response_20261227\SPEED_POLICY_REVIEW_20261227.md | 49 | contains "平均误差变化小，场景重抽带窄"
C15 | line | T5\cl_mainline_private_20261226\speed_response_20261227\SPEED_POLICY_REVIEW_20261227.md | 62 | contains "唯一全部下端为正的一格"
C16 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r3_SWAP_WEIGHT_AND_STUDENT.md | 46 | contains "底减底加本窗"
C17 | line | T5\cl_mainline_private_20261226\speed_response_20261227\SPEED_POLICY_REVIEW_20261227.md | 35 | contains "65.1%"
C18 | line | T5\cl_mainline_private_20261226\speed_response_20261227\SPEED_POLICY_REVIEW_20261227.md | 45 | contains "−14.698 mm"
N01 | nocode | 本件的定级、收件、保管与同批件的关系
N02 | nocode | 我的科学判断、自认的错与建议
N03 | nocode | 本轮 Claude Science 的复算与造数：run_e4swv9phesp45ndjwrb68b2m6d（主表）、run_p2hpm9t21q1fgvwd7fa44e0ahg（分层）、run_de4qa0fga9byt4xgdf00zesj2f、run_ydcd93teqwfgmfy75etkw9ksxy、run_wvnpnc10t1hht07bbwwbfkv42s
N05 | nocode | 没有核到的事
```
