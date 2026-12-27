# 判断件：Codex 对补充 03 第八版与 MTR 的审阅

Tier 1 - 判错会把站得住的一句降成旁证，或把一个噪声例子当成反例写进性质；恢复途径：补充 03 放行前都能改 [N01]。
Action: none
写于 2026-12-27 19:35，主线总表（二）（Claude 对话）。对象：他的审阅稿 [C01]。**含 MTR 的数，只给负责人与 Codex 主线总表；不进台账和日志，不外发** [N01]。不含 DenseTNT 的数 [N01]。

## 结论

**他要的改动，第九版都落实了；其中两处我换了做法。** [N01]

- 名单代表不了整族：道理对。可他给的那个例子是抽号噪声，换成 60 万次抽号就消失 [N02]。我没有照他把下端降成旁证，而是把下端做成真正管整族的 [N01]。
- 他推出的“模仿替换至少差多少毫米”：式子对，用的方向该反过来。那个距离不碰真值就能直接量，它是追不回的上限 [N01]。
- 他造的折间牵连是真问题。它对甲行和追不回一视同仁，也碰到主表里所有折外出的带 [N01]。

## 逐条

| Codex 说的 | 核对 | 我的处理 | 否掉的另一种做法 |
|---|---|---|---|
| 两侧界成立 [C02] | 成立，我用解到最优的 2,000 组另核 [C03] | 收 [N01] | — |
| 按折仍落后多少毫米，模仿替换就至少差多少毫米 [C04] | 成立，就是三角不等式 [N01]。造数里，按折的追不回平均 −0.29，直接量出来的距离 16.6 毫米；共用那一档是 0.77 对 16.66 [N02] | 反过来用，叫“新动作”：追不回 ≤ 瞄准 ≤ 新动作。最后一环不用真值 [N01] | 照他的方向写进论文：拿标签去换一个很松的下界，而那个量本来就能算 [N01] |
| 共用权重排除不了逐折尺度 [C05] | 成立，第八版已写进读法 [C06] | 保留限定；记账写成一行三笔，把“放开到每折”单列 [N01] | — |
| 名单全过，不代表整族全过：最低 +0.0006331，中间那套 −0.0006331 [C07] | 道理成立。例子复现得出，但符号是 2,000 次抽号定的：60 万次抽号下，名单最低 +0.00097，他那一套 +0.00100，整族最低 +0.00088，都过 [N02]。一条 2,000 次的下端，换一批抽号就动 0.0006，他两套之间的差一共 0.0013 [N02] | 改。真实大小的格里，整族最低比名单平均低不到 0.03 毫米，最多低 0.33 [N02]。直接去找整族最低的那条下端 [N01] | 照他降成旁证：另一种平谷底里，甲过的 32 批点值全为正，没有下端就分不出来 [N02] |
| 性质 27 有两组同样最优的权重 [C08] | 成立，我重算是 0.50000 与 1.44352 [C09]。是我的错 [N01] | 换掉那条性质；新的下端不靠某一套重调的解 [N01] | 照他取范数最小的一组：与已签的“离全零最近”同一口径，可行，但不再需要 [N01] |
| 折外预测固定住再重抽，真收益为零也判正 6.81%，独立评价 2.49% [C10] | 成立。我重算 6.91% 与 2.42% [N02] | 读法写明带固定了什么；另报放宽倍数 [N01] | 单把追不回降级：他自己写明，这一例里两条下端是同一个数 [C11]。要降就得连甲行一起降 [N01] |
| 撤掉第八版的“换到新场景”与“再多训练也追不上” [C12] | 该撤 [N01] | 撤 [N01] | — |
| “代价”含约束造成的差额与几何余项 [C13] | 成立 [N01] | 改叫“差额” [N01] | — |
| 起点应写成校准输出 [C14] | 成立，与第五版设计一致 [C15] | 改 [N01] | — |
| 96 批不是甲误报：加了 S 真的好 0.00664 毫米 [C16] | 成立。我的 100 批平均是 0.007 [N02] | 第九版写明“甲没有报错” [N01] | — |
| 随件一行差在继承规则 [C17] | 成立。我的大批造数也漏了：那一行第八版写甲过 7 批，补上继承是 0 批 [N02] | 全表重跑 [N01] | — |
| 求带的用时没有实测 [C18] | 成立 [N01] | 量了：全尺寸一个起点约 4 秒，2,000 次抽号出一条带 0.24 秒 [N02] | — |

## 折间牵连：比他说的牵得更远

他拿一个造得极端的例子说明这件事 [C19]。我照真实嵌套程序造了格，整条程序每批重训 [N02]：

- S 没有本窗信息：1,500 批误判 6 批，低于名义 [N02]。所以不会凭空造出好处 [N01]。
- 有真好处：点值在批间的散布是带内标准误的 1.24 倍，95% 的带实际盖住 89%。只问“这批学好的规则换到新窗”，也是 1.23 倍 [N02]。
- 单看 S 减修正，五折折外的四种造法是 1.09 到 1.63 倍，修正过拟合越重越大 [N02]。

WOMD 主表的带都是五折折外出的，同一个限定 [N01]。审稿人很可能引 Bates、Hastie、Tibshirani（JASA 2023） [N03]。**建议总表给 WOMD 上判正的行加一列“带再放宽多少倍才碰到零”** [N01]：

| 行，普通带（总表第六版第 2.1 节 [C20]，MTR 余表 [C22]） | 放宽倍数，向下取 [N02] |
|---|---|
| Wayformer，S 减 CG，可替换窗 | 1.66 [C20] |
| Wayformer，S 减 N6，可替换窗 | 2.34 [C20] |
| NDPNet，S 减 N6，可替换窗 | 1.22 [C20] |
| MTR，S 减 N6，全部窗 | 1.61 [C22] |
| MTR，S 减借菜单，全部窗 | 1.59 [C23] |
| MTR，S 减 M1，全部窗 | 1.29 [C22] |

- **作用：** 不用标签，读者自己能看出带窄了几成还过不过 [N01]。**会改什么：** Wayformer 那句胜过 CG 站得稳；NDPNet 的 S 减 N6 在边上，写的时候带上倍数 [N01]。**花费：** 算术 [N01]。**不做会丢什么：** 这条已知的质疑只能靠嘴答 [N01]。
- 试过用程序里现成的两层误差估真实倍数，十二格合起来仍在 0 到 1.6 之间晃，不用 [N02]。

## MTR

- 95.81% 与 86.51%，两个起点他分得对 [C24]。我在答复里写“CG 已经拿到 S 收益的 96%”，没写起点，是疏漏 [N01]。论文先报差额 0.122 毫米与带，再用相对校准的 86.5%，因为共同校准那 2.01 毫米两边都有 [C24][N01]。
- “相对十条里最好的一条，优势不超过 0.525 毫米” [C25]：投影成立，我重核过 [N02]。这一句比单列 CG 强，收 [N01]。
- 51% 那一条，算术对 [C26]。写法要收 [N01]：
  - 三颗是 17%、65%、57%；2,711 次里有 1,876 次来自 07，那一颗 S 的门几乎全开，3,247 窗出手 2,901 次 [C26][N02]。
  - 它说明 S 开门更多，还不能说明动作不同：S 出手而 CG 不出手的窗上，N6 可能也在动 [N01]。动作是不是不同，由“新动作”那个数直接答 [N01]。
- 作第五格，两边都赞成 [C27][N01]。

## 文证核验被拒的两处

拒收回执里两条都是缺引用标记，没有一条是对不上 [C28]。照派发规矩，这类只缺标记的拒收属工程，执行方补上重核、留下拒收回执就行 [N01]。建议负责人点头，以后同类不用停 [N01]。

## 我的错

1. 第八版拿有限的名单说整族 [N01]。
2. 性质 27 的手例没有写并列怎么选 [N01]。
3. 大批造数漏了已签的继承规则，一行写错 [N01]。
4. 答复里把 96 批叫“误报” [N01]。
5. 答复里 96% 没写起点 [N01]。

## 没核的

- 真实格一个机制数都没有，要等第二次读真值 [N01]。
- 放宽倍数的对照值 1.1 到 1.6 都是造数，真实格没有量 [N01]。
- Bates 等与 Duchi 等两篇，读到的是网页工具转述的引言与部分章节，定理原文没逐条读；写论文前要读 [N03]。
- 他的 2,209 秒复跑没有在他的机器上重看，只核了输出 [N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主体仍是现行版 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r8_THREE_TABLES.md 本件判的就是它，已由第九版接替 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\REVIEW_DEBT_AND_MTR_20261227.md | b439d4cba883b414cae47398b44d8f8e2133f2dcd5678491b4e3b49251a5752e
C02 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\REVIEW_DEBT_AND_MTR_20261227.md | 90 | contains "证明成立，还可以补回另一侧"
C03 | line | T5\cl_mainline_private_20261226\cl_dg_1227\chain_and_floor_check.txt | 12 | contains "2,000 problems: largest violation"
C04 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\REVIEW_DEBT_AND_MTR_20261227.md | 70 | contains "\inf_{k\in K_5}E"
C05 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\records\scale.txt | 7 | contains "minimum of listed lower ends 0.05355920933751789"
C06 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r8_THREE_TABLES.md | 106 | contains "五折共用一套权重"
C07 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\records\list.txt | 19 | contains "probe lower -0.0006330792307059109"
C08 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\REVIEW_DEBT_AND_MTR_20261227.md | 110 | contains "得 1.44352"
C09 | line | T5\cl_mainline_private_20261226\cl_dg_1227\chain_and_floor_check.txt | 5 | contains "1.44352"
C10 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\records\dependence.txt | 13 | contains "rates [0.0681 0.0249 0.0233]"
C11 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\REVIEW_DEBT_AND_MTR_20261227.md | 135 | contains "最低下端与甲的下端相同"
C12 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\REVIEW_DEBT_AND_MTR_20261227.md | 141 | contains "删去未来仍输和再多训练也追不上的判断"
C13 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\REVIEW_DEBT_AND_MTR_20261227.md | 96 | contains "相对最优重配的总差额"
C14 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\REVIEW_DEBT_AND_MTR_20261227.md | 58 | contains "C 是折外校准轨迹"
C15 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 27 | contains "u = y − C"
C16 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\records\plateau.txt | 4 | contains "true learned alpha 0.006640488006695664"
C17 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\REVIEW_DEBT_AND_MTR_20261227.md | 165 | contains "没有强制继承"
C18 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\REVIEW_DEBT_AND_MTR_20261227.md | 141 | contains "没有实测后两步的全尺寸耗时"
C19 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\REVIEW_DEBT_AND_MTR_20261227.md | 125 | contains "刻意设置不稳定的学习规则"
C20 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C22 | sha | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8
C23 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\records\mtr.txt | 66 | contains "all donor 0.5902591092087048"
C24 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\records\mtr.txt | 65 | contains "'increment': 0.8651186503075584"
C25 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\records\mtr.txt | 64 | contains "['-0.281', '0.525']"
C26 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\records\mtr.txt | 130 | contains "only S range 1876 2222"
C27 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\REVIEW_DEBT_AND_MTR_20261227.md | 9 | contains "MTR 值得单列第五格"
C28 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\CLAIMS_REVIEW_DEBT_AND_MTR_20261227.txt | 53 | contains "flags: 2"
N01 | nocode | 我的判断、推导、处理与定级
N02 | nocode | Claude Science 运行，都是造数或对现成数的算术，不是新读数：run_93he47kdzbfzmk2e2dapqsvma1（他的三个例子换路重算）、run_tc7mzx2vv5qz2njvz2h4c6mpv1（名单例换 60 万次抽号）、run_jkw8fdq4g031rx54qj752230mg（十二种世界）、run_s2wa4jexqw6xas2d2dex1dzqw4（起点个数）、run_eh536p8j5gftbwexkajnmvxvs5 与 run_r62n7qfg0tvzcm6at3eg914rgy（整条程序重训，2,500 批与 900 批）、run_4gzsp4r474hhehmcdc04ndw7dk 与 run_830v40gtm0438jegppwzt2mckt（S 减修正，6,000 批与 2,400 批）、run_ff5skc5cqv7fm961j6xfyag3vd（用时）；放宽倍数由表列点值与下端相除
N03 | nocode | 文献条目由 OpenAlex 核过题名、作者、年份：10.1080/01621459.2023.2197686、10.1287/moor.2020.1085
```
