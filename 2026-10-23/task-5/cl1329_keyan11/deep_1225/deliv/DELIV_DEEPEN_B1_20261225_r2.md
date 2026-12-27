# 给主线总表（二）（经统筹）：校准位移均值记“不可得”；做深第一批甲至戊（事后描述）；DenseTNT 的数只交主线总表（二）

Tier 1 - 若这里有错，丢的是主线总表（二）几张事后描述表；全部可在 241 已存记录上重算，不读标签、不碰留出 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-25 19:11，台北时间。依据：便条 8b58f774 [C01]；负责人同意这两件、排期听统筹 [C02][C03]；统筹排在尺子表之后 [C04]。全部是“事后描述，非登记结果” [C06]。本轮没用工作流和多代理 [N02]。

## 一、新的结果

1. **校准位移 ρ：NDPNet、DenseTNT 都“不可得”。** 记录里没有外折校准表，也没有逐窗校准首选，到此为止（第二节）[C07][C12][C13][C14]。
2. **甲 1：四个模型的场景清单逐个相同。** 四模型三颗共 12 份记录，5,858 个键的集合与次序都相同，不同的个数是 0 [C17][C18][C19][C20][C21]。
3. **甲 2：** NDPNet、DenseTNT、Wayformer 的可替换窗是同一组 3,247 个，AutoBot 是 4,972 个；两两交集和四模型交集都是 3,247，AutoBot 的可替换窗包住了那一组 [C500][C504][C508][C512][C522]。
4. **甲 3：不可替换窗上 N6、S 相对 C 的增量不为零的窗数，三格都是 0**（沿用尺子表；注入一个非零后都报出 1）[C24][C25][C26][C27][C28][C29][C30][C31][C32]。
5. **甲 4：** 四模型共同可替换窗上 W2 的场景配对带：NDPNet [0.166, 1.638]，AutoBot [-0.119, 4.816]，Wayformer [1.496, 3.757] mm [C525][C529][C533]。AutoBot 三种支持的点值不同（共同支持 2.324，本模型可替换窗 1.424）；另两格本模型可替换窗就是共同支持 [C529]。
6. **乙：少数几个代表就够到绝大部分事后上界。** 可替换窗上代表集上界占全菜单上界的比例，代表数 8 时 NDPNet 0.988、AutoBot 0.988、Wayformer 0.982 [C548][C577][C606]；覆盖半径的中位数从代表数 1 时的 119.7、104.6、112.3 mm 降到 16 时的 3.6、7.2、5.1 mm [C537][C566][C595][C549][C578][C607]。降到 5 mm 所需代表数的中位数是 12、25、17 [C623][C626][C629]。上界不等式三格都没有违反，单位比值最大 0.999999、0.999998、0.999953 [C632][C636][C640]。
7. **丙：三颗共用一个动作，平均拿到分开最优的 0.772（NDPNet）、0.821（AutoBot）、0.733（Wayformer）** [C644][C647][C650]。把来源颗的赢家搬到目标颗，目标颗上界的平均比例：照搬 0.175、0.414、0.108，位移搬运 0.386、0.462、0.307，路径搬运 0.598、0.618、0.632 [C645][C648][C651]。共同最优大于分开最优的窗三格都是 0 [C644][C647][C650]。
8. **丁：十列里最小的差，NDPNet 是 S − CG(F0) 0.291，带 [-0.084, 0.618]；AutoBot 是 S − M1 0.689，带 [-1.132, 2.474]；Wayformer 是 S − CG(F0) 0.983，带 [0.381, 1.566] mm** [C700][C701][C702]。
9. **戊：** NDPNet |N6 投影| 最高一档对 W2 全部窗均值 0.503 mm 的加权贡献是 0.375 mm [C707][C525]；N6 出手率从最低档 0.058 升到最高档 0.338，S 出手率从 0.277 升到 0.652 [C703][C707]。便条说分数同时决定出手，这张表不作机制检验 [C105]。
10. **DenseTNT：乙停在便条的核对上，按便条停下、记“不可得”；原因在数据，不在读取程序。** 只用记录的几项（甲 4、丁，丙的共同最优、分开最优和照搬）算完，丙过了自己的核对 [C64][C66][C63]。只读诊断里，流里挑的 Top-1 与记录存的 top1 在 DenseTNT 每个查过的动作上都相同；改用记录的 top1 后，被标的窗照样被标 [C114]。另一方面，同一个动作的六个模式里，有的两个模式存的误差之差大于这两条轨迹之间的平均距离 [C114][C107]。如果误差是在这六条轨迹上算的，这在三角不等式下不会发生，所以记录里存的误差与流里这几条轨迹对不上。同一诊断查 NDPNet，各项都是 0 [C113]。乙的 DenseTNT 部分全部作废；丙的位移搬运、路径搬运是按流里的轨迹挑动作的 [C115][C116][C118]，也不作数。数在取回的文件里，只交主线总表（二）（第三节）。

### 表（三颗都过门；单位 mm，比值无单位）

DenseTNT 不在下面各表里：同一程序在 241 上算了它的甲 4、乙、丙、丁，写进 0700 文件夹里的 0600 文件，标准输出只有摘要与字节数 [N03]，取回见第三节。

#### 甲 2　可替换窗与交集（窗数）

| 模型 | 全部窗 | 本模型可替换窗 | 出处 |
|---|---|---|---|
| NDPNet | 5858 | 3247（三颗同一组） | [C503][C500][C501][C502] |
| DenseTNT | 5858 | 3247（三颗同一组） | [C507][C504][C505][C506] |
| AutoBot | 5858 | 4972（三颗同一组） | [C511][C508][C509][C510] |
| Wayformer | 5858 | 3247（三颗同一组） | [C515][C512][C513][C514] |

两两交集：NDPNet 与 DenseTNT 3247 [C516]；NDPNet 与 AutoBot 3247 [C517]；NDPNet 与 Wayformer 3247 [C518]；DenseTNT 与 AutoBot 3247 [C519]；DenseTNT 与 Wayformer 3247 [C520]；AutoBot 与 Wayformer 3247 [C521]。四模型交集 3247 [C522]。

#### 甲 4　三种支持上的点值（mm，三颗通过的种子先平均）

| 模型 | 量 | 全部窗 | 本模型可替换窗 | 四模型共同可替换窗 | 共同支持场景配对带 A95 | 出处 |
|---|---|---|---|---|---|---|
| NDPNet | H | 36.440 | 65.743 | 65.743 | [62.662, 68.924] | [C523] |
| NDPNet | W4 | 0.094 | 0.169 | 0.169 | [-0.330, 0.657] | [C524] |
| NDPNet | W2 | 0.503 | 0.908 | 0.908 | [0.166, 1.638] | [C525] |
| NDPNet | W1 | 0.597 | 1.076 | 1.076 | [0.306, 1.852] | [C526] |
| AutoBot | H | 75.106 | 88.489 | 90.482 | [86.018, 95.163] | [C527] |
| AutoBot | W4 | 15.406 | 18.151 | 18.321 | [15.029, 21.591] | [C528] |
| AutoBot | W2 | 1.209 | 1.424 | 2.324 | [-0.119, 4.816] | [C529] |
| AutoBot | W1 | 16.615 | 19.575 | 20.645 | [17.421, 23.885] | [C530] |
| Wayformer | H | 44.172 | 79.693 | 79.693 | [75.799, 83.695] | [C531] |
| Wayformer | W4 | 0.588 | 1.060 | 1.060 | [0.368, 1.740] | [C532] |
| Wayformer | W2 | 1.445 | 2.607 | 2.607 | [1.496, 3.757] | [C533] |
| Wayformer | W1 | 2.033 | 3.667 | 3.667 | [2.245, 5.105] | [C534] |

#### 乙　有效菜单大小：覆盖半径（mm，三颗合并，逐窗分布）

**NDPNet。** 可替换窗上全菜单事后上界均值 65.747 mm，只用替换动作的上界均值 65.743 mm [C535]；全部窗上全菜单事后上界均值 65.978 mm [C536]。

| 代表数 k | 可替换窗 n | 均值 | q50 | q90 | 全部窗 均值 | q50 | q90 | 代表集上界 ÷ 全菜单上界（可替换窗） | 出处 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9741 | 200.1 | 119.7 | 466.4 | 202.2 | 117.6 | 480.2 | 0.000 | [C537][C538][C539] |
| 2 | 9741 | 72.6 | 44.6 | 170.2 | 67.5 | 41.5 | 157.7 | 0.663 | [C540][C541][C542] |
| 4 | 9741 | 27.6 | 18.8 | 62.5 | 22.8 | 15.2 | 51.7 | 0.935 | [C543][C544][C545] |
| 8 | 9741 | 11.8 | 7.9 | 27.9 | 8.3 | 4.8 | 20.7 | 0.988 | [C546][C547][C548] |
| 16 | 9741 | 5.6 | 3.6 | 13.5 | 3.3 | 1.1 | 9.9 | 0.996 | [C549][C550][C551] |
| 32 | 9741 | 2.9 | 1.7 | 7.2 | 1.6 | 0.1 | 5.2 | 0.999 | [C552][C553][C554] |
| 64 | 9741 | 1.5 | 0.8 | 4.0 | 0.8 | 0.0 | 2.9 | 0.999 | [C555][C556][C557] |
| 128 | 9741 | 0.8 | 0.4 | 2.2 | 0.5 | 0.0 | 1.6 | 1.000 | [C558][C559][C560] |
| 256 | 9741 | 0.4 | 0.1 | 1.2 | 0.2 | 0.0 | 0.8 | 1.000 | [C561][C562][C563] |

**AutoBot。** 可替换窗上全菜单事后上界均值 88.687 mm，只用替换动作的上界均值 88.489 mm [C564]；全部窗上全菜单事后上界均值 87.428 mm [C565]。

| 代表数 k | 可替换窗 n | 均值 | q50 | q90 | 全部窗 均值 | q50 | q90 | 代表集上界 ÷ 全菜单上界（可替换窗） | 出处 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14916 | 204.0 | 104.6 | 532.4 | 203.4 | 101.1 | 529.4 | 0.000 | [C566][C567][C568] |
| 2 | 14916 | 81.3 | 50.5 | 204.8 | 76.9 | 46.9 | 193.7 | 0.703 | [C569][C570][C571] |
| 4 | 14916 | 35.2 | 26.3 | 84.1 | 32.1 | 22.0 | 78.3 | 0.941 | [C572][C573][C574] |
| 8 | 14916 | 16.9 | 13.5 | 40.2 | 14.8 | 9.9 | 37.5 | 0.988 | [C575][C576][C577] |
| 16 | 14916 | 8.7 | 7.2 | 20.3 | 7.4 | 5.1 | 19.2 | 0.996 | [C578][C579][C580] |
| 32 | 14916 | 4.7 | 4.0 | 11.0 | 4.0 | 2.6 | 10.4 | 0.999 | [C581][C582][C583] |
| 64 | 14916 | 2.6 | 2.1 | 6.2 | 2.2 | 1.1 | 5.9 | 1.000 | [C584][C585][C586] |
| 128 | 14916 | 1.3 | 0.7 | 3.6 | 1.1 | 0.1 | 3.4 | 1.000 | [C587][C588][C589] |
| 256 | 14916 | 0.6 | 0.0 | 1.9 | 0.5 | 0.0 | 1.8 | 1.000 | [C590][C591][C592] |

**Wayformer。** 可替换窗上全菜单事后上界均值 79.776 mm，只用替换动作的上界均值 79.693 mm [C593]；全部窗上全菜单事后上界均值 74.980 mm [C594]。

| 代表数 k | 可替换窗 n | 均值 | q50 | q90 | 全部窗 均值 | q50 | q90 | 代表集上界 ÷ 全菜单上界（可替换窗） | 出处 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9741 | 212.8 | 112.3 | 509.9 | 203.3 | 105.0 | 491.2 | 0.000 | [C595][C596][C597] |
| 2 | 9741 | 85.7 | 50.0 | 201.6 | 73.5 | 41.3 | 174.5 | 0.675 | [C598][C599][C600] |
| 4 | 9741 | 36.1 | 22.0 | 82.5 | 27.2 | 15.7 | 63.5 | 0.931 | [C601][C602][C603] |
| 8 | 9741 | 16.6 | 10.0 | 38.2 | 11.0 | 5.7 | 27.8 | 0.982 | [C604][C605][C606] |
| 16 | 9741 | 8.2 | 5.1 | 18.9 | 4.8 | 2.0 | 13.6 | 0.995 | [C607][C608][C609] |
| 32 | 9741 | 4.2 | 2.6 | 9.6 | 2.3 | 0.6 | 6.9 | 0.998 | [C610][C611][C612] |
| 64 | 9741 | 2.1 | 1.4 | 5.1 | 1.2 | 0.3 | 3.6 | 0.999 | [C613][C614][C615] |
| 128 | 9741 | 1.1 | 0.7 | 2.6 | 0.6 | 0.0 | 1.9 | 1.000 | [C616][C617][C618] |
| 256 | 9741 | 0.5 | 0.3 | 1.3 | 0.3 | 0.0 | 0.9 | 1.000 | [C619][C620][C621] |

**到 1、5、10 mm 所需代表数（可替换窗，三颗合并）。均值与分位只在不超过 256 的窗×颗上算；超过 256 的另列个数。**

| 模型 | 门槛 mm | 窗×颗 | 不超过 256 | 超过 256 | 均值 | q25 | q50 | q75 | q90 | 出处 |
|---|---|---|---|---|---|---|---|---|---|---|
| NDPNet | 1 | 9741 | 8359 | 1382 | 66.9 | 14.0 | 39.0 | 109.0 | 177.0 | [C622] |
| NDPNet | 5 | 9741 | 9730 | 11 | 20.7 | 6.0 | 12.0 | 27.0 | 49.0 | [C623] |
| NDPNet | 10 | 9741 | 9741 | 0 | 10.4 | 4.0 | 7.0 | 13.0 | 23.0 | [C624] |
| AutoBot | 1 | 14916 | 11125 | 3791 | 76.1 | 1.0 | 50.0 | 140.0 | 202.0 | [C625] |
| AutoBot | 5 | 14916 | 14873 | 43 | 34.5 | 1.0 | 25.0 | 52.0 | 84.0 | [C626] |
| AutoBot | 10 | 14916 | 14913 | 3 | 15.5 | 1.0 | 12.0 | 23.0 | 36.0 | [C627] |
| Wayformer | 1 | 9741 | 8139 | 1602 | 87.6 | 36.0 | 68.0 | 128.0 | 191.0 | [C628] |
| Wayformer | 5 | 9741 | 9727 | 14 | 27.5 | 9.0 | 17.0 | 36.0 | 65.0 | [C629] |
| Wayformer | 10 | 9741 | 9737 | 4 | 13.7 | 4.0 | 9.0 | 17.0 | 31.0 | [C630] |

**零距离步（重复位移）与两项检查。**

| 模型 | 支持 | 含零距离步的窗×颗 | 零距离步数 | 窗×颗 | 上界不等式违反（全部窗×颗） | 单位比值最大 / 中位（全部窗×颗） | 出处 |
|---|---|---|---|---|---|---|---|
| NDPNet | 可替换窗 | 41 | 80 | 9741 | 0 | 0.999999 / 0.991795 | [C631][C632] |
| NDPNet | 全部窗 | 54 | 93 | 17574 | 0 | 0.999999 / 0.991795 | [C633][C634] |
| AutoBot | 可替换窗 | 0 | 0 | 14916 | 0 | 0.999998 / 0.991041 | [C635][C636] |
| AutoBot | 全部窗 | 0 | 0 | 17574 | 0 | 0.999998 / 0.991041 | [C637][C638] |
| Wayformer | 可替换窗 | 0 | 0 | 9741 | 0 | 0.999953 / 0.972190 | [C639][C640] |
| Wayformer | 全部窗 | 0 | 0 | 17574 | 0 | 0.999953 / 0.972190 | [C641][C642] |

#### 丙　三颗共同最优与分开最优；跨颗搬运（mm）

| 模型 | 有效窗（其中可替换） | 共同最优均值 | 分开最优均值 | 共同 ÷ 分开 | 共同大于分开的窗 | 照搬比（六对平均） | 位移搬运比 | 路径搬运比 | 出处 |
|---|---|---|---|---|---|---|---|---|---|
| NDPNet | 5858（3247） | 28.121 | 36.440 | 0.772 | 0 | 0.175 | 0.386 | 0.598 | [C643][C644][C645] |
| AutoBot | 5858（4972） | 61.681 | 75.106 | 0.821 | 0 | 0.414 | 0.462 | 0.618 | [C646][C647][C648] |
| Wayformer | 5858（3247） | 32.372 | 44.172 | 0.733 | 0 | 0.108 | 0.307 | 0.632 | [C649][C650][C651] |

| 模型 | 源→目标 | 目标上界均值 | 照搬：增益均值 / 比 | 位移搬运：增益均值 / 比 | 路径搬运：增益均值 / 比 | 出处 |
|---|---|---|---|---|---|---|
| NDPNet | 06→07 | 35.364 | 6.364 / 0.180 | 14.705 / 0.416 | 20.923 / 0.592 | [C652] |
| NDPNet | 06→08 | 37.330 | 7.266 / 0.195 | 14.726 / 0.394 | 23.276 / 0.624 | [C653] |
| NDPNet | 07→06 | 36.627 | 6.649 / 0.182 | 13.861 / 0.378 | 21.684 / 0.592 | [C654] |
| NDPNet | 07→08 | 37.330 | 5.735 / 0.154 | 13.334 / 0.357 | 22.882 / 0.613 | [C655] |
| NDPNet | 08→06 | 36.627 | 6.252 / 0.171 | 14.036 / 0.383 | 22.035 / 0.602 | [C656] |
| NDPNet | 08→07 | 35.364 | 6.085 / 0.172 | 13.678 / 0.387 | 19.982 / 0.565 | [C657] |
| AutoBot | 06→07 | 66.275 | 26.906 / 0.406 | 29.426 / 0.444 | 38.356 / 0.579 | [C658] |
| AutoBot | 06→08 | 86.701 | 44.140 / 0.509 | 45.215 / 0.522 | 62.647 / 0.723 | [C659] |
| AutoBot | 07→06 | 72.341 | 29.889 / 0.413 | 32.652 / 0.451 | 40.521 / 0.560 | [C660] |
| AutoBot | 07→08 | 86.701 | 28.561 / 0.329 | 31.104 / 0.359 | 55.457 / 0.640 | [C661] |
| AutoBot | 08→06 | 72.341 | 36.973 / 0.511 | 41.589 / 0.575 | 46.013 / 0.636 | [C662] |
| AutoBot | 08→07 | 66.275 | 20.977 / 0.317 | 27.972 / 0.422 | 37.969 / 0.573 | [C663] |
| Wayformer | 06→07 | 43.003 | 4.396 / 0.102 | 13.087 / 0.304 | 26.089 / 0.607 | [C664] |
| Wayformer | 06→08 | 47.055 | 4.692 / 0.100 | 14.090 / 0.299 | 29.326 / 0.623 | [C665] |
| Wayformer | 07→06 | 42.459 | 5.551 / 0.131 | 13.377 / 0.315 | 27.300 / 0.643 | [C666] |
| Wayformer | 07→08 | 47.055 | 6.922 / 0.147 | 13.622 / 0.289 | 30.435 / 0.647 | [C667] |
| Wayformer | 08→06 | 42.459 | 4.400 / 0.104 | 13.603 / 0.320 | 27.405 / 0.645 | [C668] |
| Wayformer | 08→07 | 43.003 | 2.806 / 0.065 | 13.473 / 0.313 | 27.067 / 0.629 | [C669] |

#### 丁　S 减十条直接校正（mm，全部窗，逐场景先对通过的种子平均；同时 95% 带，最大统计量）

| 校正 | NDPNet 点值 [带] | AutoBot 点值 [带] | Wayformer 点值 [带] | 出处 |
|---|---|---|---|---|
| S − N1(F0) | 0.477 [0.030, 0.923] | 6.928 [4.685, 9.171] | 1.142 [0.414, 1.870] | [C670][C671][C672] |
| S − N2(F0) | 0.477 [0.030, 0.923] | 6.925 [4.682, 9.168] | 1.140 [0.412, 1.868] | [C673][C674][C675] |
| S − N3(F0) | 0.488 [0.041, 0.935] | 6.992 [4.748, 9.236] | 1.150 [0.422, 1.878] | [C676][C677][C678] |
| S − N4(F0) | 0.480 [0.033, 0.927] | 6.939 [4.697, 9.182] | 1.157 [0.429, 1.884] | [C679][C680][C681] |
| S − N5(F0) | 0.370 [-0.074, 0.814] | 7.178 [4.934, 9.421] | 1.158 [0.468, 1.847] | [C682][C683][C684] |
| S − N6(F0) | 0.503 [0.020, 0.986] | 1.209 [-1.071, 3.489] | 1.445 [0.718, 2.172] | [C685][C686][C687] |
| S − N6-1se | 0.482 [0.007, 0.958] | 1.726 [-0.521, 3.973] | 1.568 [0.818, 2.318] | [C688][C689][C690] |
| S − C(F0) | 0.315 [-0.105, 0.735] | 7.768 [5.497, 10.040] | 1.117 [0.403, 1.830] | [C691][C692][C693] |
| S − CG(F0) | 0.291 [-0.132, 0.714] | 2.309 [-1.144, 5.763] | 0.983 [0.299, 1.666] | [C694][C695][C696] |
| S − M1 | 0.476 [-0.004, 0.956] | 0.689 [-1.566, 2.943] | 1.247 [0.524, 1.970] | [C697][C698][C699] |
| 十列中最小的差 [A95] | 0.291（CG(F0)）[-0.084, 0.618] | 0.689（M1）[-1.132, 2.474] | 0.983（CG(F0)）[0.381, 1.566] | [C700][C701][C702] |

#### 戊　NDPNet：按 |N6 有符号投影| 五等分（有值窗，三颗平均，点值）

| 档 | 每颗窗数 | W2 档内均值 mm | 对 W2 全部窗均值的加权贡献 mm | N6 出手率 | S 出手率 | 出处 |
|---|---|---|---|---|---|---|
| q1 | 650 | 0.278 | 0.031 | 0.058 | 0.277 | [C703] |
| q2 | 650 | 0.064 | 0.007 | 0.118 | 0.328 | [C704] |
| q3 | 649 | 0.514 | 0.057 | 0.143 | 0.405 | [C705] |
| q4 | 649 | 0.298 | 0.033 | 0.196 | 0.520 | [C706] |
| q5 | 649 | 3.386 | 0.375 | 0.338 | 0.652 | [C707] |

逐颗核对：06 有值窗 3247、支持外 0.0、五档加支持外等于 W2 均值 yes [C708]；07 有值窗 3247、支持外 0.0、五档加支持外等于 W2 均值 yes [C709]；08 有值窗 3247、支持外 0.0、五档加支持外等于 W2 均值 yes [C710]。

### 支持、分母与权重（便条第四节 [C08]）

- **甲 1、2**：键比对用第 0 步只读盘点，四模型三颗共 12 份记录 [C17][C18][C19][C20][C21]；交集是逐窗键集合的交 [N04]。
- **甲 3**：沿用尺子表 r3 表二第 1 组（同一批记录、同一定义：不可替换窗上各臂相对校准的增量），没有重算 [C33][N05]。
- **甲 4**：每窗先对三颗取平均，再对支持内的窗等权平均；“全部窗”分母 5,858，“本模型可替换窗”分母为表中个数，“四模型共同可替换窗”分母 3,247。带是共同支持上的登记场景重抽（PCG64 种子 20261115，20,000 行），A95 线性分位 [N06]。
- **乙**：每窗菜单是不动、全部删除动作、全部替换动作的 Top-1 相对不动的位移（O 类对照不算动作，与响应表同一菜单 [C36]）；距离是 30 帧平均欧氏距离，mm。分布的单位是“窗×颗”（三颗合并，每颗每窗一个数，等权），只报均值与 10、25、50、75、90 分位 [N07]。事后上界用记录里存的逐动作原生误差，对“窗×颗”等权平均；“只用替换动作的上界”就是表一的 H [N07]。
- **丙**：有效窗是三颗都过门、物理动作键逐个相同的窗；每窗等权。共同最优、分开最优的菜单是不动加全部替换动作（与 H 同一菜单）。搬运比是六个有序对各自“目标颗增益均值 ÷ 目标颗上界均值”，再对六对等权平均；来源颗弃权（赢家增益不为正）的窗按 0 计 [N08]。
- **丁**：全部 5,858 窗，逐场景先对通过的三颗平均，再算 S 减十条直接修正；同时带用同一张重抽表的学生化最大统计量；“十列中最小的差”的带是每次重抽里十列最小值的 A95 [N09]。
- **戊**：NDPNet 每颗分开做：有值窗是可替换、N6 投影有限且不为零的窗；按投影绝对值的秩五等分（同值按规范位置）；贡献是档内 W2 之和除以 5,858；表中是三颗的平均 [N10]。

## 二、校准位移 ρ：两模型都记“不可得”

便条要求记录里没有外折校准表或逐窗校准首选时报“不可得”，到此为止 [C07]。NDPNet、DenseTNT 共用的 `cl298_core.py`（86a21dc8）里，外折 C-med 校正量在第 174 行算出，第 175 行只用它算增益，第 177 行就删掉，返回值只带增益 [C09][C10][C11][C12][C13]；种子记录的键里没有校准表，也没有校准后的轨迹 [C14]。所以 E[ρ] 两模型三颗都不可得；没有重新拟合，也没有拿 C_eval 或 B 代替。便条的该失败例子（C 取成 P）无 C 可取，没有运行 [N11]。

## 三、起止、卡点与取回

- **起止（实测，241 的钟，台北时间；由运行自己记的纳秒戳换算 [C60]）：** 18:09:34 起跑，18:44:18 结束，共 34.7 分钟 [C49][C59]。rec 到 18:12:02 [C50]；NDPNet 分块 18:12:02–18:19:35 [C51][C52]；DenseTNT 18:19:36–18:29:50，停 [C53][C54]；AutoBot 18:29:51–18:31:48 [C55][C56]；Wayformer 18:31:49–18:44:14 [C57][C58]。
- **跑的是什么：** 脚本 deep_run_01.sh（aa91044e）把 deep_02（72d391a8）原样嵌入，241 上核过摘要再跑；只用我的 8 个核，nice 19，I/O 尽力类最低级 [C92][C96][C97]。
- **卡点 1：DenseTNT 乙停在便条的核对上。** 8 块都报代表集上界不等式违反，单位核对也没过；同一读取程序下 NDPNet 违反 0、最大单位比值 0.999999 [C64][C66][C74][C632]。容差没有放宽，口径没有改。
- **只读诊断（真实执行，只打计数，结果只写进运行文件夹的 admin 记录）：** `deep_diag_01.py`（80e864d6）由 `diag_run_01.sh`（26edbaa4）放进 241 上 deep_02 的同一文件夹，核过摘要后在我的核上低优先级跑 [C106][C126][C127]；它按摘要载入 deep_02，用它的文件守卫和窗口检查 [C119][C120]。每颗查两组窗：运行标出的窗，加上规范次序里每第 29 个窗作对照；NDPNet 用同一读取程序，作阳性对照 [C111]。每个动作查三项：流的 Top-1 与记录 top1 是否不同 [C108]；任两个模式存的误差之差是否大于两条轨迹的平均距离加 0.001 mm [C109][C107]；action_ade 是否等于 mode_ade[top1] [C121]。再用记录的 top1 重算一遍窗口检查 [C110]。该失败的例子：把 NDPNet 一个对照窗里某个模式的轨迹换成另一个模式的轨迹，查出来了 [C112]。
- **诊断的结论：** 两种原因里，“读取程序挑错了 Top-1”被排除（对不上的不是 Top-1 的选法）；“流里的轨迹不是当初算误差用的那批”在 DenseTNT 两组窗、三颗上都出现，在 NDPNet 上没有出现 [C114][C113]。所以没有修读取程序，也没有重跑 DenseTNT。为什么对不上（比如另一次推理、存储时的变换），这次没有查，不归因。查出的这类不一致只是下限：六条轨迹一起偏、模式之间的差仍在距离以内的情况，这项查不出来 [N19]。
- **诊断计数的去向：** DenseTNT 的诊断计数（被标窗数、动作数、对不上的动作数）打到了标准输出，在本机 ssh 记录 `l241\diag_read_01_call03.txt`（seed 06）和 `l241\diag_read_01_call04.txt`（三颗）里，读取脚本是 `diag_read_01.sh` [C122][C128]；它们是核对用的计数，不是甲至戊的结果值，正文不写这些数 [N20]。
- **卡点 2：第一次起跑停在空闲检查**，见第八节 6。
- **诊断起止（实测，241 的钟）：** 18:36:01 起，19:06:25 结束，rc 0；打开记录里真值字样路径 0 [C137][C138][C136][C135]。
- **DenseTNT 取回（真实执行，一次）：** 诊断有了结论、确定不重跑之后，`receive_deep_dt.py`（f070ac62）在 19:09:32–19:09:33 取回两个文件（ssh 记录第 12029 号），两个摘要都等于运行自己打的 DT_FILE 行，放进本机只有本人可读的 `dt_custody\DenseTNT-deep-r1\` [C129][C132][C133][C134][C141][C98][C99][C130][C131]。这个新事件文件夹就是一次性锁，事件文件夹在，取回程序就拒跑 [C139][C140]。两个文件的内容我没有打开 [N21]。
- **取回文件怎么读：** `rec.txt` 的甲 4、丁只用记录，可用；`merge_densetnt.txt` 里 B_ 开头的行（乙）作废；C_PAIR、C_AVG 两类行里位移搬运（dp）、路径搬运（pa）的列不作数；C_WINDOWS、C_COMMON 和照搬（id）的列可用。依据是流只在分块读取里读 [C123][C124][C125]，共同最优与照搬只用记录的增益 [C117][C118]，两种搬运按流里的轨迹挑动作 [C115][C116] [N22]。

## 四、剩余时间

无。本件算完了 [N12]。

## 五、下一步

交主线总表（二）判读（便条：经统筹转，判读归主线 [N13]）。我这边不再追加运行。

## 六、请主线判读的一处口径

便条丙 1 写“在动作上取最大（含不动）”，丙 2 的位移搬运、路径搬运写“目标颗里……最近的动作”，没写含不动 [N17]。我的读法：最优的菜单是不动加替换动作（与 H 同一菜单），两种搬运只在替换动作里选；删除动作两处都不在内 [C47][C37]。另一种读法（搬运也可选不动）是 deep_01 的写法，没有在真数据上算 [C39]。若主线要另一种读法，同一批记录上重算一次即可，不读标签。

## 七、验收计划逐行

计划补件 01（62e33125，第一次运行之前记下）逐行；“真实执行”指 241 上这一次运行 [C16]。本机逐行核对 69 项通过 58 项，不过的 11 项都是 DenseTNT 的这一处停 [C85][C86]。

| 行 | 性质 | 241 上的结果 | 该失败的例子 | 出处 |
|---|---|---|---|---|
| P1 | 乙：全菜单上界减代表集上界在 0 与覆盖半径之间 | NDPNet、AutoBot、Wayformer 共 20 块违反都是 0；DenseTNT 8 块都有违反，按便条停 | 自检 B3 报出 | [C65][C64][C66][C80] |
| P2 | 乙：重复位移那一步距离为零并计数 | NDPNet 可替换窗 41 个窗×颗、80 步；AutoBot、Wayformer 0 | 自检 B2 报出 | [C631][C635][C639][C79] |
| P3 | 由逐动作误差算的替换上界逐窗等于记录的 H | 28 块不符都是 0 | — | [C62] |
| P4 | 单位：收益绝对值除以位移，最大值在 0.5 到 1.001 | 三格 ok；DenseTNT FAIL | 自检 B5 报出 | [C73][C74][C81] |
| P5 | 丙：共同最优不大于分开最优 | 28 块都是 0 | 自检 C1 报出 | [C63][C82] |
| P6 | 丁：S 等于某条修正时那一列为零 | 自检通过 | 自检 D1 报出 | [C76] |
| P7 | 重抽矩阵等于登记的那一个 | 摘要等于 NDPNet 三颗记录里的 | — | [C75] |
| P8 | 每次重抽的均值按登记口径 | 自检通过 | — | [C77][C78] |
| P9 | 戊：五档加支持外等于 W2 均值 | 三颗都是 yes | 自检 E2 报出 | [C708][C709][C710][C83] |
| P10 | DenseTNT 的数不上标准输出 | 本机核对通过；两个文件 0600，摘要与运行打的一致 | — | [C87][C88][C89] |
| P11 | 只开点名的文件，带真值字样的路径一律拒 | 33 次调用的探针 99 次都被拒；打出的 24 行打开记录里真值字样路径都是 0（DenseTNT 的 9 次调用停在这一行之前）；没有 ERROR | — | [C68][C69][C70][C71] |
| P12 | 窗按键对齐、规范次序 | 次序与键的检查没有停；9 处 STOP 都是 DenseTNT 的上界检查和随之的合并 | — | [C72][C66][C67] |
| X1 | 逐窗 TSV 只留在 241 | 28 个块文件都是 0600，三层文件夹 700 | — | [C91][C90] |
| X2 | 分布不报最大最小 | 乙的分布照办；戊的档沿是例外，见第八节 2 | — | [C95][C94] |

## 八、披露

1. **丙的搬运改过一次口径，在真数据之前。** 程序第一版 deep_01（cde7eb01）让位移搬运、路径搬运也可以选不动 [C35][C39]；本机夹具测试跑过一次后我读输出发现这一点，改成第二版 deep_02（72d391a8），两种搬运只在替换动作里选 [C34][C37][C38]，夹具测试再跑 6/6 通过 [C40][C41]。241 上跑的是 deep_02。deep_01 原样保留，没有在 241 上跑过。
2. **戊的分档行带出了档的上下沿，这违反我自己的计划 X2。** 程序在 241 上 `rec.txt` 里给每档打了 |N6 投影| 的最小、最大值（单个窗的值）[N14]。这个文件留在 241 的 0700 文件夹里。读回时第 02 版读取脚本在 241 上先删掉这个字段再打印 [N14]；第 01 版读取脚本还在本机等待时我发现了，停掉了它，它没有发出去 [N14]。本机和 ssh 记录里没有档沿的数。
3. **两项检查本身是单个窗的值。** 乙的“上界不等式最大超出”和“单位比值最大”是计划 P1、P4 点名的检查量，照计划打了 [C16][N15]。
4. **第 0 步的本机测试 run01 在主计划写成之前跑过一次**，主计划里已写明 [C15]。
5. **甲 3 没有重算**，沿用尺子表 r3 表二第 1 组 [C33]。
6. **第一次起跑在空闲检查处停下**（我的 8 个核 5 秒空闲 0.528–0.748，门槛 0.80），什么也没写 [C42][C43][C46]；随后只读看了一次占用，10 秒采样里我的 8 个核都在 0.90 以上（最低是 17 号核 0.909）[C44]，原脚本原样再发一次，空闲检查通过 [C45]。占用的原因没有查明，不归因。
7. **DenseTNT 的诊断计数进了本机 ssh 记录**，见第三节；尺子表那次的教训是 DenseTNT 的输出只进文件，这次诊断没有照办 [N20]。
8. **出表程序跑了三版，交的是第三版。** 第一版把单位比值只留 4 位小数，显示成 1.0000，看不出它低于 1.001 的门槛；第二版改成 6 位，但“所需代表数”表的分隔行少一格；第三版补上，并加了表格形状检查（对第二版的表报错，对第三版通过）[C103][C104]。三版的数和出处行逐字相同，前两版的表没有交出 [N23]。

## 九、文件

都在 `T5\cl1329_keyan11\deep_1225\` 下。

| 角色 | 文件 | 摘要 | 出处 |
|---|---|---|---|
| 验收计划（第 0 步与 ρ） | `ACCEPTANCE_PLAN_DEEPEN_B1_20261225.md` | b31d4121 | [C15] |
| 验收计划补件 01 | `ACCEPTANCE_PLAN_DEEPEN_B1_20261225_supp01.md` | 62e33125 | [C16] |
| 241 上跑的程序 | `deep_02.py` | 72d391a8 | [C34] |
| 第一版（只跑过夹具） | `deep_01.py` | cde7eb01 | [C35] |
| 夹具测试 | `test_deep_02.py`，输出 `test_deep_02_run01.txt` 6/6 | 37f63935 | [C41][C40] |
| 241 起跑脚本 | `l241\deep_run_01.sh` | aa91044e | [C92] |
| 读取脚本（去档沿） | `l241\deep_read_02.sh` | 4498e7bf | [C93] |
| 最终读取（表的数都从这里来） | `l241\deep_read_02_call03.txt` | 34f5fe49 | [C48] |
| 本机逐行核对 | `deep_check_01.py`，输出 `deep_check_01_on_call03.txt` | 9393a568 | [C85][C86] |
| 出表程序与表格形状检查 | `deliv\build_tables_03.py`、`deliv\check_tables_01.py` | bff3abd3、b47067b3 | [C103][C104] |
| DenseTNT 只读诊断 | `deep_diag_01.py`；放置与启动 `l241\diag_run_01.sh` | 80e864d6、26edbaa4 | [C106][C126] |
| 诊断读取 | `l241\diag_read_01.sh`，三颗的输出 `l241\diag_read_01_call04.txt` | 39a31a3f、2874903c | [C128][C122] |
| DenseTNT 取回 | `dt_custody\receive_deep_dt.py`，取回的两个文件在 `dt_custody\DenseTNT-deep-r1\` | f070ac62；ceb741de、e7bcf9bf | [C129][C130][C131] |

SUPERSEDED-OK ACCEPTANCE_PLAN_DEEPEN_B1_20261225.md 补件 01 只加乙至戊的行，不替代主计划；第 0 步与 ρ 的行在主计划里 [C15][C16]

241 上的文件夹 `/home/thsxw/cl1329_deep_1225`（700）原样留着，逐窗表在里面；删不删要负责人的话 [N18]。

```claims
C01 | sha | T5\cl_mainline_round_20261225_pm\NOTE_TO_KEYAN11_RHO_AND_DEEPEN_BATCH1_20261225.md | 8b58f7744443d29e19546239e665968cefde272775ab932ae87f8290cf58d255
C02 | sha | T5\cl1329_keyan11\ORDER_OWNER_TONGCHOU_PRIMARY_ROWS_20261225.md | 88543cb980c44ea5ce17b225c045a93c075ee63900dce399ef2b8eec4e2670cf
C03 | line | T5\cl1329_keyan11\ORDER_OWNER_TONGCHOU_PRIMARY_ROWS_20261225.md | 5 | contains "校准位移均值和做深第一批我已同意，都不读标签，排期听统筹的。"
C04 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ITEM2_RULER_ORDER_20261225.md | 16 | contains "做完接着排：尺子表，然后校准位移与做深第一批。"
C05 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ITEM2_RULER_ORDER_20261225.md | 11 | contains "DenseTNT 的数值只交它，不进台账。"
C06 | line | T5\cl_mainline_round_20261225_pm\NOTE_TO_KEYAN11_RHO_AND_DEEPEN_BATCH1_20261225.md | 9 | contains "全部标“事后描述，非登记结果”"
C07 | line | T5\cl_mainline_round_20261225_pm\NOTE_TO_KEYAN11_RHO_AND_DEEPEN_BATCH1_20261225.md | 20 | contains "记录里没有外折校准表或逐窗校准首选时，报“不可得”，到此为止"
C08 | line | T5\cl_mainline_round_20261225_pm\NOTE_TO_KEYAN11_RHO_AND_DEEPEN_BATCH1_20261225.md | 56 | contains "验收计划由你写，摘要在第一次运行前记下"
C09 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 86a21dc86c56e60a3065a674b97ef1758e834a86cc1b1b23cbd851f6accc9707
C10 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 174 | contains "Etil = np.stack([tables[frozenset({int(fold[k])})][k] for k in range(n)])"
C11 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 175 | contains "Gc = Q.corr_gain(E, Etil)"
C12 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 177 | contains "del tables, Etil"
C13 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 443 | contains "return SimpleNamespace(baseline=Gc, external=ext_gain, totals=TOT, increments=INC, acted=ACT, per_fold=PF,"
C14 | line | T5\cl1329_keyan11\ndp_t1\walk\tree_noadd2\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 239 | contains "return dict(model=name,seed=seed,census=census,scenes=scenes,summary=stats,gate=gate,placebos=report,"
C15 | sha | T5\cl1329_keyan11\deep_1225\ACCEPTANCE_PLAN_DEEPEN_B1_20261225.md | b31d4121b0496b1c35d8cae0e24e7bbc7b4ae2104c5634affa124f735a769c16
C16 | sha | T5\cl1329_keyan11\deep_1225\ACCEPTANCE_PLAN_DEEPEN_B1_20261225_supp01.md | 62e33125a8405a697dfa0deb49de53942aecc1ce5a1289df3a6ed84490262507
C17 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1227 | contains "IDS NDP_k06.id n=5858 distinct=5858 set=d17eee363ad0de51 order=1c6343c6a135806e"
C18 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1233 | contains "IDS DT_k06.id n=5858 distinct=5858 set=d17eee363ad0de51 order=1c6343c6a135806e"
C19 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1239 | contains "IDS AB_k06.window_id n=5858 distinct=5858 set=d17eee363ad0de51 order=1c6343c6a135806e"
C20 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1248 | contains "IDS WF_k06.b7_0 n=5858 distinct=5858 set=d17eee363ad0de51 order=1c6343c6a135806e"
C21 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1260 | contains "SAMESET NDP_k06.id NDP_k07.id NDP_k08.id DT_k06.id DT_k07.id DT_k08.id AB_k06.window_id AB_k07.window_id AB_k08.window_id"
C22 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1295 | contains "RC 0"
C23 | sha | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | d8581f8840d13476d31ba04f124446fec10df0a765ec5565b957d3804febb7e3
C24 | output | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | regex ^G1 NDP  | exactly 81
C25 | output | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | regex ^G1 NDP .* [1-9][0-9]*$ | exactly 0
C26 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 181 | contains "MUTANT1 NDP DETECTED"
C27 | output | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | regex ^G1 AB  | exactly 81
C28 | output | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | regex ^G1 AB .* [1-9][0-9]*$ | exactly 0
C29 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 360 | contains "MUTANT1 AB DETECTED"
C30 | output | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | regex ^G1 WF  | exactly 42
C31 | output | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | regex ^G1 WF .* [1-9][0-9]*$ | exactly 0
C32 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 500 | contains "MUTANT1 WF DETECTED"
C33 | sha | T5\cl1329_keyan11\ruler_1225\deliv\MAINLINE_RULER_SHEET_20261225_r3.md | a494ab8112ef2bd7df71f3528368a0cc2938c568940d30f136936e9ed0256b1c
C34 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C35 | sha | T5\cl1329_keyan11\deep_1225\deep_01.py | cde7eb01b77aca4cb52e4416626ec902865758ecc4b8b8fc9b411ec90efaa903
C36 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 22 | contains "(O controls are not actions of the note), as in the response table"
C37 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 47 | contains "Version 02 (2026-12-25): deep_01 let both transports also pick 不动; 02 picks among the R actions"
C38 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 596 | contains "bd, bp = int(R[int(np.argmin(dd))]), int(R[int(np.argmin(dp))])"
C39 | line | T5\cl1329_keyan11\deep_1225\deep_01.py | 595 | contains "bd, bp = int(menu[int(np.argmin(dd))]), int(menu[int(np.argmin(dp))])"
C40 | line | T5\cl1329_keyan11\deep_1225\test_deep_02_run01.txt | 7 | contains "TESTS 6/6 PASS"
C41 | sha | T5\cl1329_keyan11\deep_1225\test_deep_02.py | 37f63935f7394ec7e4d6ffd14694b0fa30c950eb2dd4d2b70feb203c034c195d
C42 | line | T5\cl1329_keyan11\deep_1225\l241\deep_run_01_call01.txt | 14 | contains "STOP fewer than 4 idle cores of mine"
C43 | line | T5\cl1329_keyan11\deep_1225\l241\deep_run_01_call01.txt | 9 | contains "IDLE 16 0.528"
C46 | line | T5\cl1329_keyan11\deep_1225\l241\deep_run_01_call01.txt | 12 | contains "IDLE 21 0.748"
C44 | line | T5\cl1329_keyan11\deep_1225\l241\core_look_01_call01.txt | 11 | contains "IDLE10 17 0.909"
C47 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 34 | contains "menu = 不动 plus the R actions (the registered menu of H and of the copy)."
C45 | line | T5\cl1329_keyan11\deep_1225\l241\deep_run_01_call02.txt | 14 | contains "CPUS 8,11,15,16,17,18,21,22 NC 8"
N01 | nocode | 本件的定级：事后描述表，可在已存记录上重算
N02 | nocode | 本轮工作方式的自述
N03 | nocode | DenseTNT 的数只进 0600 文件，见第七节 P10 行的核对
N04 | nocode | 交集的定义：逐窗键集合的交
N05 | nocode | 甲 3 沿用尺子表，没有重算
N06 | nocode | 甲 4 的权重与分母，程序设计见验收计划补件 01
N07 | nocode | 乙的菜单、距离、分布单位与上界的权重，程序设计见验收计划补件 01
N08 | nocode | 丙的有效窗、菜单与比值的权重，程序设计见验收计划补件 01
N09 | nocode | 丁的支持与带的算法，程序设计见验收计划补件 01
N10 | nocode | 戊的有值窗、分档与贡献的定义，程序设计见验收计划补件 01
N11 | nocode | ρ 的该失败例子无从运行
N12 | nocode | 剩余时间：无
N13 | nocode | 便条第四节：经统筹转，判读归主线
N14 | nocode | 戊分档行带出档沿一事的经过，读取脚本 02 的改动与读取脚本 01 的停止
N15 | nocode | 两项检查量是单个窗的值，计划 P1、P4 点名
N17 | nocode | 便条丙 1、丙 2 的措辞比较
C48 | sha | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 34f5fe497fe12cc4e63e25f1e32cc34ada0b40d80246b9d53ca44d02d6da23d4
C49 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 52 | contains "ADMIN start_ns 1798193374620710619"
C50 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 49 | contains "ADMIN rec_end_ns 1798193522922344741"
C51 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 38 | contains "ADMIN led_NDPNet_start_ns 1798193522923513292"
C52 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 37 | contains "ADMIN led_NDPNet_end_ns 1798193975433184245"
C53 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 28 | contains "ADMIN led_DenseTNT_start_ns 1798193976841965561"
C54 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 27 | contains "ADMIN led_DenseTNT_end_ns 1798194590605919469"
C55 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 18 | contains "ADMIN led_AutoBot_start_ns 1798194591509736849"
C56 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 17 | contains "ADMIN led_AutoBot_end_ns 1798194708442381428"
C57 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 44 | contains "ADMIN led_Wayformer_start_ns 1798194709650388479"
C58 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 43 | contains "ADMIN led_Wayformer_end_ns 1798195454580483024"
C59 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 4 | contains "ADMIN end_ns 1798195458662940322"
C60 | sha | T5\cl1329_keyan11\deep_1225\deliv\admin_times_01.py | d864f18dc0415d750ecc55e4f017ed19a2bf30a6a891f43ea1d6f9e77557892c
C61 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^LED  | exactly 28
C62 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^LED .* H_mismatch=0  | exactly 28
C63 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^LED .* common_gt_separate=0  | exactly 28
C64 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^LED DenseTNT .* bound_violations=[1-9] | exactly 8
C65 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^LED [NAW][a-zA-Z]+ .* bound_violations=0  | exactly 20
C66 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^STOP representative bound violated$ | exactly 8
C67 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^STOP merge checks$ | exactly 1
C68 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^PROBE refused$ | exactly 99
C69 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^OPEN_CHECK opened=[0-9]+ truth_word_paths=0$ | exactly 24
C70 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^OPEN_CHECK | exactly 24
C71 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^ERROR | exactly 0
C72 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^STOP | exactly 9
C73 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^MERGE .* unit=ok$ | exactly 3
C74 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^MERGE DenseTNT .* unit=FAIL$ | exactly 1
C75 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 314 | contains "equal_to_ndpnet_records=yes"
C76 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 292 | contains "SELFTEST PASS D1 must-fail case of the note: S equal to one correction gives that column point 0"
C77 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 294 | contains "SELFTEST PASS D3 draw means equal the direct resample means"
C78 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 296 | contains "SELFTEST PASS D5 support by NaN equals the resample mean over the support"
C79 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 285 | contains "SELFTEST PASS B2 must fail: a copied action gives a zero farthest distance that is counted"
C80 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 286 | contains "SELFTEST PASS B3 must fail: errors inconsistent with the trajectories break the representative bound"
C81 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 288 | contains "SELFTEST PASS B5 must fail: errors in metres give a unit ratio far below 0.5"
C82 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 289 | contains "SELFTEST PASS C1 must-fail case of the note: three identical seeds give transport ratio 1 and common = separate"
C83 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 298 | contains "SELFTEST PASS E2 must fail: dropping a bin breaks the sum"
C84 | output | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | regex ^SELFTEST 15/15 PASS$ | exactly 34
C85 | sha | T5\cl1329_keyan11\deep_1225\deep_check_01.py | 9393a568106d4fefdb7bead2fda2574d74d44f1e5bcc4b351c2c1fda11fb295d
C86 | line | T5\cl1329_keyan11\deep_1225\deep_check_01_on_call03.txt | 70 | contains "RESULT FAIL 58/69"
C87 | line | T5\cl1329_keyan11\deep_1225\deep_check_01_on_call03.txt | 9 | contains "CHECK PASS rec no DenseTNT number on stdout"
C88 | line | T5\cl1329_keyan11\deep_1225\deep_check_01_on_call03.txt | 66 | contains "CHECK PASS DenseTNT rec file mode 600 and digest equal to DT_FILE"
C89 | line | T5\cl1329_keyan11\deep_1225\deep_check_01_on_call03.txt | 67 | contains "CHECK PASS DenseTNT merge_densetnt file mode 600 and digest equal to DT_FILE"
C90 | line | T5\cl1329_keyan11\deep_1225\deep_check_01_on_call03.txt | 68 | contains "CHECK PASS folders mode 700"
C91 | line | T5\cl1329_keyan11\deep_1225\deep_check_01_on_call03.txt | 69 | contains "CHECK PASS chunks 28 files, all mode 600"
C92 | sha | T5\cl1329_keyan11\deep_1225\l241\deep_run_01.sh | aa91044e8d2f6d533a20f1dbcec7fb34dc04482507c6c3ff9a8b92415f357083
C93 | sha | T5\cl1329_keyan11\deep_1225\l241\deep_read_02.sh | 4498e7bf6d8e21eb4fed07bfe1d72d66def012b26effe054c478a1e60f77cf6b
C94 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02.sh | 23 | contains "sed -E 's/ absproj=[^ ]+//'"
C95 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 497 | contains "q%d n=%d absproj=%s,%s W2_mean=%s"
C96 | line | T5\cl1329_keyan11\deep_1225\l241\deep_run_01_call02.txt | 15 | contains "PROGRAM 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
C97 | line | T5\cl1329_keyan11\deep_1225\l241\deep_run_01_call02.txt | 17 | contains "best-effort: prio 7"
C98 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 384 | contains "DT_FILE rec 1887 ceb741de7811234a92262ccd9df80696f35a02a9edeb489e480ff9f8a87bee19"
C99 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 974 | contains "DT_FILE merge_densetnt 27648 e7bcf9bf40e65fd6d95808c1f82a89d27120262c49ead0d96f8415182657140b"
C100 | line | T5\cl1329_keyan11\deep_1225\deep_check_01_on_call03.txt | 53 | contains "CHECK PASS NDPNet MERGE clean"
C101 | line | T5\cl1329_keyan11\deep_1225\deep_check_01_on_call03.txt | 57 | contains "CHECK PASS AutoBot MERGE clean"
C102 | line | T5\cl1329_keyan11\deep_1225\deep_check_01_on_call03.txt | 61 | contains "CHECK PASS Wayformer MERGE clean"
C103 | sha | T5\cl1329_keyan11\deep_1225\deliv\build_tables_03.py | bff3abd3e02ae987f52e2239eec87c6dc2872aebeddeb1f7a3841fdc189df0cb
C104 | sha | T5\cl1329_keyan11\deep_1225\deliv\check_tables_01.py | b47067b31135e87376a6ee4590b41a611b417538568ca9496a58a814d17f0011
C105 | line | T5\cl_mainline_round_20261225_pm\NOTE_TO_KEYAN11_RHO_AND_DEEPEN_BATCH1_20261225.md | 52 | contains "分数同时决定出手，这张表不作机制检验"
N18 | nocode | 241 上文件夹留着；服务器删除要负责人点名主机与路径
C106 | sha | T5\cl1329_keyan11\deep_1225\deep_diag_01.py | 80e864d6b829f00714a817e51ec91e38de3d5ce019074349daf33be4b22efdd9
C107 | line | T5\cl1329_keyan11\deep_1225\deep_diag_01.py | 69 | contains "if abs(float(ma[p]) - float(ma[q])) > d + TOL:"
C108 | line | T5\cl1329_keyan11\deep_1225\deep_diag_01.py | 85 | contains "c['topdiff'] += int(top != t1)"
C109 | line | T5\cl1329_keyan11\deep_1225\deep_diag_01.py | 68 | contains "d = 1000.0 * float(np.sqrt(((xy[p] - xy[q]) ** 2).sum(-1)).mean())"
C110 | line | T5\cl1329_keyan11\deep_1225\deep_diag_01.py | 93 | contains "b_rec = D.window_b(np.stack(P_rec), np.array(e), kinds)"
C111 | line | T5\cl1329_keyan11\deep_1225\deep_diag_01.py | 115 | contains "control = set(range(0, len(canon), 29))"
C112 | output | T5\cl1329_keyan11\deep_1225\l241\diag_read_01_call04.txt | regex ^DIAG_MUSTFAIL .* detected=yes$ | exactly 1
C113 | output | T5\cl1329_keyan11\deep_1225\l241\diag_read_01_call04.txt | regex ^DIAG NDPNet .* topdiff=0 intra=0 selfcons=0 windows_topdiff=0 windows_intra=0 flag_with_stream_top=0 flag_with_record_top1=0$ | exactly 6
C114 | output | T5\cl1329_keyan11\deep_1225\l241\diag_read_01_call04.txt | regex ^DIAG DenseTNT 2026100[678] [a-z]+ listed=[0-9]+ windows=[0-9]+ actions=[0-9]+ topdiff=0 intra=[1-9][0-9]* selfcons=0 windows_topdiff=0 windows_intra=[1-9][0-9]* flag_with_stream_top=([0-9]+) flag_with_record_top1=\1$ | exactly 6
C115 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 594 | contains "dd = 1000.0 * np.sqrt((((Pt[R] - Pt[0]) - dsrc) ** 2).sum(-1)).mean(-1)"
C116 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 595 | contains "dp = 1000.0 * np.sqrt(((Pt[R] - Ps_[a]) ** 2).sum(-1)).mean(-1)"
C117 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 584 | contains "common = max(0.0, float(np.mean(np.stack([g[menu] for g in gs]), axis=0).max()))"
C118 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 597 | contains "pairs[s, t] = (float(gs[t][a]), float(gs[t][bd]), float(gs[t][bp]), H[t])"
C119 | line | T5\cl1329_keyan11\deep_1225\deep_diag_01.py | 34 | contains "assert hashlib.sha256(b).hexdigest() == DEEP_SHA, 'deep_02 digest'"
C120 | line | T5\cl1329_keyan11\deep_1225\deep_diag_01.py | 102 | contains "opened = D.guard(os.path.join(W, 'out'), cfg)"
C121 | line | T5\cl1329_keyan11\deep_1225\deep_diag_01.py | 87 | contains "c['selfcons'] += int(abs(float(ma[t1]) - float(d['action_ade'][i])) > 1e-8)"
C122 | sha | T5\cl1329_keyan11\deep_1225\l241\diag_read_01_call04.txt | 2874903c075023b47d31992c3bd91f0dba8885dfbb63dfd766fadf40a6f0f659
C123 | output | T5\cl1329_keyan11\deep_1225\deep_02.py | regex real_stream | exactly 1
C124 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 760 | contains "readers.append(t1_reader(model, seed, cfg, canon, mine))"
C125 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 749 | contains "def led_part(model, out, k, K, cfg):"
C126 | sha | T5\cl1329_keyan11\deep_1225\l241\diag_run_01.sh | 26edbaa4628c55ef940f4ddb802f9609eb616f6b780606f1da07e87ea5be6852
C127 | line | T5\cl1329_keyan11\deep_1225\l241\diag_run_01_call01.txt | 4 | contains "DIAG_PROGRAM 80e864d6b829f00714a817e51ec91e38de3d5ce019074349daf33be4b22efdd9"
C128 | sha | T5\cl1329_keyan11\deep_1225\l241\diag_read_01.sh | 39a31a3fd8c55a484bef9850a5d6a0278c51aaf71fca33a389c11084006a2fb9
C129 | sha | T5\cl1329_keyan11\deep_1225\dt_custody\receive_deep_dt.py | f070ac62a9b05f587e45ca356fc09c8524ffde7528eb9a5ee013ee92da81b70c
N19 | nocode | 诊断的检出范围：六条轨迹一起偏、模式之间的差仍在距离以内的情况查不出
N20 | nocode | DenseTNT 诊断计数在 ssh 记录里，正文不写
C130 | sha | T5\cl1329_keyan11\deep_1225\dt_custody\DenseTNT-deep-r1\rec.txt | ceb741de7811234a92262ccd9df80696f35a02a9edeb489e480ff9f8a87bee19
C131 | sha | T5\cl1329_keyan11\deep_1225\dt_custody\DenseTNT-deep-r1\merge_densetnt.txt | e7bcf9bf40e65fd6d95808c1f82a89d27120262c49ead0d96f8415182657140b
C132 | sha | T5\cl1329_keyan11\deep_1225\dt_custody\receive_live_run01.txt | df1c937202b3945039bb3a41ddab55f96b1d4e39356ba4b0443d9a2b60c61892
C133 | line | T5\cl1329_keyan11\deep_1225\dt_custody\receive_live_run01.txt | 1 | contains "{"n": 12029, "
C134 | line | T5\cl1329_keyan11\deep_1225\dt_custody\receive_live_run01.txt | 1 | contains ""start": "2026-12-25T19:09:32+08:00", "end": "2026-12-25T19:09:33+08:00", "rc": 0, "request_sha256": "cdf965764d2618928497aeeef36f8b2bc00463e809481e32afd8063eb48d0a35""
C135 | output | T5\cl1329_keyan11\deep_1225\l241\diag_read_01_call04.txt | regex ^OPEN_CHECK opened=[0-9]+ truth_word_paths=0$ | exactly 1
C136 | line | T5\cl1329_keyan11\deep_1225\l241\diag_read_01_call04.txt | 4 | contains "ADMIN diag_01.rc 0"
C137 | line | T5\cl1329_keyan11\deep_1225\l241\diag_read_01_call04.txt | 2 | contains "ADMIN diag_01.start_ns 1798194961616326444"
C138 | line | T5\cl1329_keyan11\deep_1225\l241\diag_read_01_call04.txt | 3 | contains "ADMIN diag_01.end_ns 1798196785802491481"
C139 | line | T5\cl1329_keyan11\deep_1225\dt_custody\receive_deep_dt.py | 41 | contains "EVENT = HERE / 'DenseTNT-deep-r1'"
C140 | line | T5\cl1329_keyan11\deep_1225\dt_custody\receive_deep_dt.py | 125 | contains "require(not os.path.lexists(EVENT))"
C141 | line | T5\cl1329_keyan11\deep_1225\dt_custody\receive_live_run01.txt | 1 | contains ""accepted": ["ceb741de7811234a92262ccd9df80696f35a02a9edeb489e480ff9f8a87bee19", "e7bcf9bf40e65fd6d95808c1f82a89d27120262c49ead0d96f8415182657140b"]"
N21 | nocode | 取回的两个文件我没有打开内容；取回程序只打摘要、字节数、时间
N22 | nocode | 取回文件里哪些行作废、哪些可用的说明，依据见同行的代码行
N23 | nocode | 出表程序三版的经过：claims 文件三版摘要相同（542c9194），表文件 01、02 留在 deliv 文件夹，未交出
C500 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1275 | contains "REPL NDP_k06.id n=3247 set=4c2e6000519cafc1"
C501 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1277 | contains "REPL NDP_k07.id n=3247 set=4c2e6000519cafc1"
C502 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1279 | contains "REPL NDP_k08.id n=3247 set=4c2e6000519cafc1"
C503 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 4 | contains "IDSRC NDP_k06 rows=5858"
C504 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1269 | contains "REPL DT_k06.id n=3247 set=4c2e6000519cafc1"
C505 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1271 | contains "REPL DT_k07.id n=3247 set=4c2e6000519cafc1"
C506 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1273 | contains "REPL DT_k08.id n=3247 set=4c2e6000519cafc1"
C507 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 10 | contains "IDSRC DT_k06 rows=5858"
C508 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1266 | contains "REPL AB_k06.window_id n=4972 set=ddc7f16957913155"
C509 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1267 | contains "REPL AB_k07.window_id n=4972 set=ddc7f16957913155"
C510 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1268 | contains "REPL AB_k08.window_id n=4972 set=ddc7f16957913155"
C511 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 514 | contains "IDSRC AB_k06 rows=5858"
C512 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1290 | contains "REPL WF_k06.b7_0 n=3247 set=4c2e6000519cafc1"
C513 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1291 | contains "REPL WF_k07.b7_0 n=3247 set=4c2e6000519cafc1"
C514 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 1292 | contains "REPL WF_k08.b7_0 n=3247 set=4c2e6000519cafc1"
C515 | line | T5\cl1329_keyan11\deep_1225\l241\inv_02_call01.txt | 762 | contains "IDSRC WF_k06 rows=5858"
C516 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 308 | contains "A_PAIR NDPNet DenseTNT both=3247"
C517 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 309 | contains "A_PAIR NDPNet AutoBot both=3247"
C518 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 310 | contains "A_PAIR NDPNet Wayformer both=3247"
C519 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 311 | contains "A_PAIR DenseTNT AutoBot both=3247"
C520 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 312 | contains "A_PAIR DenseTNT Wayformer both=3247"
C521 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 313 | contains "A_PAIR AutoBot Wayformer both=3247"
C522 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 307 | contains "A_COMMON n=3247"
C523 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 316 | contains "A_MEAN NDPNet H all=36.44045955380691 own=65.74321283221462 common=65.74321283221462 common_A95=62.66239243685321,68.92337994213656"
C524 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 317 | contains "A_MEAN NDPNet W4 all=0.09353359881349585 own=0.1687464803971232 common=0.1687464803971232 common_A95=-0.3294277856149507,0.6566934975278735"
C525 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 318 | contains "A_MEAN NDPNet W2 all=0.5030158272993407 own=0.9075043782936674 common=0.9075043782936674 common_A95=0.16655085185426183,1.637884555153138"
C526 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 319 | contains "A_MEAN NDPNet W1 all=0.5965494261128367 own=1.0762508586907904 common=1.0762508586907904 common_A95=0.30689919066775956,1.8516395863553168"
C527 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 331 | contains "A_MEAN AutoBot H all=75.10567529825612 own=88.48934953684319 common=90.48179754389726 common_A95=86.0180774971315,95.16269739508229"
C528 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 332 | contains "A_MEAN AutoBot W4 all=15.406134165012304 own=18.151475047997202 common=18.321000937143054 common_A95=15.02964571284101,21.59045015692707"
C529 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 333 | contains "A_MEAN AutoBot W2 all=1.2086175013469405 own=1.423990612005305 common=2.3244071401572257 common_A95=-0.1180707180820698,4.81535905157755"
C530 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 334 | contains "A_MEAN AutoBot W1 all=16.614751666359243 own=19.575465660002507 common=20.645408077300278 common_A95=17.42191741231395,23.884842825310937"
C531 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 346 | contains "A_MEAN Wayformer H all=44.17243481156207 own=79.69267727937499 common=79.69267727937499 common_A95=75.79983241390224,83.69415885614943"
C532 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 347 | contains "A_MEAN Wayformer W4 all=0.5875927554988514 own=1.0600918884238595 common=1.0600918884238595 common_A95=0.36871890457600576,1.7390845683404694"
C533 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 348 | contains "A_MEAN Wayformer W2 all=1.4450808865979718 own=2.6071092804714873 common=2.6071092804714873 common_A95=1.4965989595428422,3.7566953083885375"
C534 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 349 | contains "A_MEAN Wayformer W1 all=2.0326736420968228 own=3.6672011688953465 common=3.6672011688953465 common_A95=2.245485367188122,5.104089186339645"
C535 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 560 | contains "B_UB NDPNet repl pooled k=1 ub_rep_mean=0.0 ub_full_mean=65.74670256805665 ratio=0.0 ub_R_mean=65.74321283221461"
C536 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 472 | contains "B_UB NDPNet all pooled k=1 ub_rep_mean=0.0 ub_full_mean=65.97849400668717 ratio=0.0 ub_R_mean=36.44045955380691"
C537 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 547 | contains "B_RAD NDPNet repl pooled k=1 n=9741 mean=200.06406051588382 q10=10.044545642370812 q25=50.658345424927745 q50=119.66370861771344 q75=260.6672840298481 q90=466.37826464332016"
C538 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 459 | contains "B_RAD NDPNet all pooled k=1 n=17574 mean=202.21087406332836 q10=14.536210198007144 q25=49.5358781879572 q50=117.56606836116708 q75=261.03642866856876 q90=480.223185457696"
C539 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 560 | contains "B_UB NDPNet repl pooled k=1 ub_rep_mean=0.0 ub_full_mean=65.74670256805665 ratio=0.0 ub_R_mean=65.74321283221461"
C540 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 548 | contains "B_RAD NDPNet repl pooled k=2 n=9741 mean=72.63588941681319 q10=2.4828220990126404 q25=19.27207723323797 q50=44.554408340985475 q75=92.7306171323383 q90=170.2164431695998"
C541 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 460 | contains "B_RAD NDPNet all pooled k=2 n=17574 mean=67.48107591628651 q10=2.192669081094763 q25=18.381553439291952 q50=41.469619035695374 q75=84.82345470934644 q90=157.6739057755507"
C542 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 561 | contains "B_UB NDPNet repl pooled k=2 ub_rep_mean=43.61026530318109 ub_full_mean=65.74670256805665 ratio=0.6633072625663412 ub_R_mean=65.74321283221461"
C543 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 549 | contains "B_RAD NDPNet repl pooled k=4 n=9741 mean=27.60954164806268 q10=0.972874923539669 q25=7.724205597074447 q50=18.75491158102045 q75=36.19127180771901 q90=62.4606163738057"
C544 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 461 | contains "B_RAD NDPNet all pooled k=4 n=17574 mean=22.771094733571193 q10=0.6454894244453414 q25=6.487589088221448 q50=15.23668144328058 q75=29.43563063161238 q90=51.70759590264399"
C545 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 562 | contains "B_UB NDPNet repl pooled k=4 ub_rep_mean=61.48939542577268 ub_full_mean=65.74670256805665 ratio=0.9352468340465123 ub_R_mean=65.74321283221461"
C546 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 550 | contains "B_RAD NDPNet repl pooled k=8 n=9741 mean=11.819568048955654 q10=0.4430484144131564 q25=2.945948920347755 q50=7.892120302918906 q75=15.988012479351484 q90=27.879319044707643"
C547 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 462 | contains "B_RAD NDPNet all pooled k=8 n=17574 mean=8.296360549244259 q10=0.15596567179439227 q25=1.4370230205804968 q50=4.8404899062861375 q75=10.534969426548024 q90=20.7257436632161"
C548 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 563 | contains "B_UB NDPNet repl pooled k=8 ub_rep_mean=64.96661383588088 ub_full_mean=65.74670256805665 ratio=0.9881349375450689 ub_R_mean=65.74321283221461"
C549 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 551 | contains "B_RAD NDPNet repl pooled k=16 n=9741 mean=5.5865863104750995 q10=0.2206136874692769 q25=1.0293928809093558 q50=3.581344847543742 q75=7.897745201029925 q90=13.515417661965781"
C550 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 463 | contains "B_RAD NDPNet all pooled k=16 n=17574 mean=3.333313945093949 q10=0.0 q25=0.07194255406096607 q50=1.0711514248942131 q75=4.344896811646381 q90=9.875070398079238"
C551 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 564 | contains "B_UB NDPNet repl pooled k=16 ub_rep_mean=65.50376181084074 ub_full_mean=65.74670256805665 ratio=0.9963048982271859 ub_R_mean=65.74321283221461"
C552 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 552 | contains "B_RAD NDPNet repl pooled k=32 n=9741 mean=2.85309820806625 q10=0.07130903774649215 q25=0.25123144195620023 q50=1.7263474865238133 q75=4.239018940687964 q90=7.167037885271742"
C553 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 464 | contains "B_RAD NDPNet all pooled k=32 n=17574 mean=1.5814287950821297 q10=0.0 q25=0.0 q50=0.06987986400596244 q75=2.1389172897633633 q90=5.212802543451061"
C554 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 565 | contains "B_UB NDPNet repl pooled k=32 ub_rep_mean=65.65859337657946 ub_full_mean=65.74670256805665 ratio=0.9986598690423146 ub_R_mean=65.74321283221461"
C555 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 553 | contains "B_RAD NDPNet repl pooled k=64 n=9741 mean=1.5311777414032461 q10=0.021179816266873666 q25=0.09460305629895072 q50=0.8358885037995034 q75=2.2909448398314622 q90=4.018126385814442"
C556 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 465 | contains "B_RAD NDPNet all pooled k=64 n=17574 mean=0.8487084544787198 q10=0.0 q25=0.0 q50=0.01945036715936664 q75=1.0897351649429703 q90=2.868190454817576"
C557 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 566 | contains "B_UB NDPNet repl pooled k=64 ub_rep_mean=65.71074080868469 ub_full_mean=65.74670256805665 ratio=0.9994530256580589 ub_R_mean=65.74321283221461"
C558 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 554 | contains "B_RAD NDPNet repl pooled k=128 n=9741 mean=0.8193558774161374 q10=3.467237095134282e-05 q25=0.03222654294405812 q50=0.3691411864600048 q75=1.2563269518853786 q90=2.241010840734156"
C559 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 466 | contains "B_RAD NDPNet all pooled k=128 n=17574 mean=0.4541564585131782 q10=0.0 q25=0.0 q50=1.1438504941042322e-05 q75=0.510892840899442 q90=1.5870277686535188"
C560 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 567 | contains "B_UB NDPNet repl pooled k=128 ub_rep_mean=65.7336975758403 ub_full_mean=65.74670256805665 ratio=0.9998021955214729 ub_R_mean=65.74321283221461"
C561 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 555 | contains "B_RAD NDPNet repl pooled k=256 n=9741 mean=0.4165090993445641 q10=0.0 q25=0.0013887499076578947 q50=0.10056247754732824 q75=0.6249055931525798 q90=1.2330569904278574"
C562 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 467 | contains "B_RAD NDPNet all pooled k=256 n=17574 mean=0.2308646373458176 q10=0.0 q25=0.0 q50=0.0 q75=0.1844065848631707 q90=0.8459380202228229"
C563 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 568 | contains "B_UB NDPNet repl pooled k=256 ub_rep_mean=65.74315894200878 ub_full_mean=65.74670256805665 ratio=0.999946101843751 ub_R_mean=65.74321283221461"
C564 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 754 | contains "B_UB AutoBot repl pooled k=1 ub_rep_mean=0.0 ub_full_mean=88.68669942275925 ratio=0.0 ub_R_mean=88.48934953684319"
C565 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 666 | contains "B_UB AutoBot all pooled k=1 ub_rep_mean=0.0 ub_full_mean=87.4275011661341 ratio=0.0 ub_R_mean=75.10567529825612"
C566 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 741 | contains "B_RAD AutoBot repl pooled k=1 n=14916 mean=203.98398598007063 q10=0.34735491655375395 q25=1.3233307184205028 q50=104.60945647864443 q75=285.751102877284 q90=532.4349489189358"
C567 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 653 | contains "B_RAD AutoBot all pooled k=1 n=17574 mean=203.35883470960994 q10=0.36469367583261436 q25=2.176625344826835 q50=101.10210670796337 q75=277.88594263202873 q90=529.3696313246527"
C568 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 754 | contains "B_UB AutoBot repl pooled k=1 ub_rep_mean=0.0 ub_full_mean=88.68669942275925 ratio=0.0 ub_R_mean=88.48934953684319"
C569 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 742 | contains "B_RAD AutoBot repl pooled k=2 n=14916 mean=81.31044934512711 q10=0.178608265921664 q25=0.831511810037484 q50=50.51312502072526 q75=109.74153406985404 q90=204.76943259605417"
C570 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 654 | contains "B_RAD AutoBot all pooled k=2 n=17574 mean=76.91147848512422 q10=0.18220830980308358 q25=1.1345809798983035 q50=46.862822159916405 q75=102.35049994174149 q90=193.6521459337687"
C571 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 755 | contains "B_UB AutoBot repl pooled k=2 ub_rep_mean=62.35618634929393 ub_full_mean=88.68669942275925 ratio=0.7031064044006102 ub_R_mean=88.48934953684319"
C572 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 743 | contains "B_RAD AutoBot repl pooled k=4 n=14916 mean=35.22741565722425 q10=0.10002627514416385 q25=0.49803728375339107 q50=26.251700624293512 q75=51.177508033909106 q90=84.09053535056006"
C573 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 655 | contains "B_RAD AutoBot all pooled k=4 n=17574 mean=32.11627327163514 q10=0.09099648106297999 q25=0.5405021507666335 q50=22.033382261305377 q75=46.50572572920596 q90=78.264628653401"
C574 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 756 | contains "B_UB AutoBot repl pooled k=4 ub_rep_mean=83.46252697753032 ub_full_mean=88.68669942275925 ratio=0.9410940707092289 ub_R_mean=88.48934953684319"
C575 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 744 | contains "B_RAD AutoBot repl pooled k=8 n=14916 mean=16.92701223221512 q10=0.05641041208831182 q25=0.30291685235366805 q50=13.523575184454861 q75=25.683777571947484 q90=40.162168215593326"
C576 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 656 | contains "B_RAD AutoBot all pooled k=8 n=17574 mean=14.805404165732808 q10=0.035262009228224 q25=0.19863811241350954 q50=9.895763644812657 q75=22.95752706688281 q90=37.53973350698229"
C577 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 757 | contains "B_UB AutoBot repl pooled k=8 ub_rep_mean=87.62990775339404 ub_full_mean=88.68669942275925 ratio=0.9880839891861619 ub_R_mean=88.48934953684319"
C578 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 745 | contains "B_RAD AutoBot repl pooled k=16 n=14916 mean=8.69322232921147 q10=0.03307153576526838 q25=0.1825196510061709 q50=7.219855373857413 q75=13.510256889413762 q90=20.29307421990714"
C579 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 657 | contains "B_RAD AutoBot all pooled k=16 n=17574 mean=7.378405841727454 q10=0.0 q25=0.03786090534610123 q50=5.101122990851293 q75=12.173172798935346 q90=19.21349580997859"
C580 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 758 | contains "B_UB AutoBot repl pooled k=16 ub_rep_mean=88.36674568208684 ub_full_mean=88.68669942275925 ratio=0.9963923142618352 ub_R_mean=88.48934953684319"
C581 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 746 | contains "B_RAD AutoBot repl pooled k=32 n=14916 mean=4.718197418207213 q10=0.017130311114232306 q25=0.08964153349966916 q50=3.9908818832877753 q75=7.493632138413935 q90=10.988336942313513"
C582 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 658 | contains "B_RAD AutoBot all pooled k=32 n=17574 mean=4.004588180834118 q10=0.0 q25=0.019660382949732328 q50=2.6483930121609003 q75=6.786603879978378 q90=10.382583964197957"
C583 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 759 | contains "B_UB AutoBot repl pooled k=32 ub_rep_mean=88.57071253245446 ub_full_mean=88.68669942275925 ratio=0.9986921726588123 ub_R_mean=88.48934953684319"
C584 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 747 | contains "B_RAD AutoBot repl pooled k=64 n=14916 mean=2.596424421271524 q10=0.006804420248733812 q25=0.03558248892701078 q50=2.0590239647097066 q75=4.242834009822333 q90=6.2369411406346"
C585 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 659 | contains "B_RAD AutoBot all pooled k=64 n=17574 mean=2.203725200164223 q10=0.0 q25=0.008330497323615505 q50=1.1128645815041471 q75=3.8119907441868928 q90=5.916808684404995"
C586 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 760 | contains "B_UB AutoBot repl pooled k=64 ub_rep_mean=88.64569228519699 ub_full_mean=88.68669942275925 ratio=0.9995376179536597 ub_R_mean=88.48934953684319"
C587 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 748 | contains "B_RAD AutoBot repl pooled k=128 n=14916 mean=1.337844076357533 q10=0.0 q25=0.006305323376383308 q50=0.7325039967472406 q75=2.290514749109142 q90=3.5648598330926253"
C588 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 660 | contains "B_RAD AutoBot all pooled k=128 n=17574 mean=1.1355002983355504 q10=0.0 q25=0.0 q50=0.06635063772521005 q75=2.007920973399936 q90=3.366918692898089"
C589 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 761 | contains "B_UB AutoBot repl pooled k=128 ub_rep_mean=88.67346278492543 ub_full_mean=88.68669942275925 ratio=0.9998507483318246 ub_R_mean=88.48934953684319"
C590 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 749 | contains "B_RAD AutoBot repl pooled k=256 n=14916 mean=0.5886803794525584 q10=0.0 q25=0.0 q50=0.013526950982475541 q75=1.0198655906145193 q90=1.8858982296624598"
C591 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 661 | contains "B_RAD AutoBot all pooled k=256 n=17574 mean=0.4996447331236123 q10=0.0 q25=0.0 q50=0.003021510702658004 q75=0.7919159783167498 q90=1.7592767517209575"
C592 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 762 | contains "B_UB AutoBot repl pooled k=256 ub_rep_mean=88.68315899808859 ub_full_mean=88.68669942275925 ratio=0.9999600794178416 ub_R_mean=88.48934953684319"
C593 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 948 | contains "B_UB Wayformer repl pooled k=1 ub_rep_mean=0.0 ub_full_mean=79.77631947938914 ratio=0.0 ub_R_mean=79.692677279375"
C594 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 860 | contains "B_UB Wayformer all pooled k=1 ub_rep_mean=0.0 ub_full_mean=74.98042188876789 ratio=0.0 ub_R_mean=44.17243481156208"
C595 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 935 | contains "B_RAD Wayformer repl pooled k=1 n=9741 mean=212.8409292154614 q10=18.661272978164494 q25=35.54451401948829 q50=112.32396293483873 q75=273.31529799833993 q90=509.9142969733653"
C596 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 847 | contains "B_RAD Wayformer all pooled k=1 n=17574 mean=203.31336736453153 q10=18.21133591687845 q25=36.158912332684174 q50=105.027262955445 q75=254.4067582944259 q90=491.20897269364957"
C597 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 948 | contains "B_UB Wayformer repl pooled k=1 ub_rep_mean=0.0 ub_full_mean=79.77631947938914 ratio=0.0 ub_R_mean=79.692677279375"
C598 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 936 | contains "B_RAD Wayformer repl pooled k=2 n=9741 mean=85.72090525021322 q10=10.93891376781762 q25=18.691630844850813 q50=49.98237939695585 q75=112.9457917829201 q90=201.58669865345595"
C599 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 848 | contains "B_RAD Wayformer all pooled k=2 n=17574 mean=73.52443265334601 q10=9.501179061413405 q25=17.12287282150021 q50=41.311531757974954 q75=93.3871724087369 q90=174.46980263218836"
C600 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 949 | contains "B_UB Wayformer repl pooled k=2 ub_rep_mean=53.879326928568446 ub_full_mean=79.77631947938914 ratio=0.6753799533518039 ub_R_mean=79.692677279375"
C601 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 937 | contains "B_RAD Wayformer repl pooled k=4 n=9741 mean=36.07217811532445 q10=5.771057547556338 q25=9.936672061601145 q50=21.996869686588006 q75=47.840362502802755 q90=82.53419184950644"
C602 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 849 | contains "B_RAD Wayformer all pooled k=4 n=17574 mean=27.222175735754266 q10=3.9544135573040555 q25=7.378409923992913 q50=15.66282514463878 q75=33.77822411182648 q90=63.50990767452832"
C603 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 950 | contains "B_UB Wayformer repl pooled k=4 ub_rep_mean=74.28650517628198 ub_full_mean=79.77631947938914 ratio=0.9311849137822721 ub_R_mean=79.692677279375"
C604 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 938 | contains "B_RAD Wayformer repl pooled k=8 n=9741 mean=16.55382546331503 q10=2.7717167773563087 q25=5.020792397155143 q50=10.033927325308516 q75=21.638314606283718 q90=38.236522082511954"
C605 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 850 | contains "B_RAD Wayformer all pooled k=8 n=17574 mean=10.959272923304203 q10=0.9207238428185158 q25=2.4419650365874173 q50=5.735171729585984 q75=12.74334941966662 q90=27.7840819446526"
C606 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 951 | contains "B_UB Wayformer repl pooled k=8 ub_rep_mean=78.36566147679574 ub_full_mean=79.77631947938914 ratio=0.9823173341187059 ub_R_mean=79.692677279375"
C607 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 939 | contains "B_RAD Wayformer repl pooled k=16 n=9741 mean=8.17922450708509 q10=1.3133513118797853 q25=2.5204156056913045 q50=5.094130661095295 q75=10.614222843334366 q90=18.887540538284345"
C608 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 851 | contains "B_RAD Wayformer all pooled k=16 n=17574 mean=4.831683232247748 q10=0.0 q25=0.3887146119096038 q50=1.9515859406565226 q75=5.855508352299871 q90=13.556714893648248"
C609 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 952 | contains "B_UB Wayformer repl pooled k=16 ub_rep_mean=79.3434611686899 ub_full_mean=79.77631947938914 ratio=0.9945741002652914 ub_R_mean=79.692677279375"
C610 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 940 | contains "B_RAD Wayformer repl pooled k=32 n=9741 mean=4.191225862385135 q10=0.6406561489143979 q25=1.2801544981645918 q50=2.630570600408533 q75=5.516322386917665 q90=9.634575572155784"
C611 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 852 | contains "B_RAD Wayformer all pooled k=32 n=17574 mean=2.323132532462365 q10=0.0 q25=0.0 q50=0.6321207231016972 q75=3.025780026829161 q90=6.898972619497358"
C612 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 953 | contains "B_UB Wayformer repl pooled k=32 ub_rep_mean=79.63433325194673 ub_full_mean=79.77631947938914 ratio=0.9982201958128802 ub_R_mean=79.692677279375"
C613 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 941 | contains "B_RAD Wayformer repl pooled k=64 n=9741 mean=2.1497907166297776 q10=0.2707856499765804 q25=0.6149915629863271 q50=1.351975474125802 q75=2.862515614149775 q90=5.050089396328877"
C614 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 853 | contains "B_RAD Wayformer all pooled k=64 n=17574 mean=1.1915961858820223 q10=0.0 q25=0.0 q50=0.2655234990371051 q75=1.561326231838656 q90=3.623606607599646"
C615 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 954 | contains "B_UB Wayformer repl pooled k=64 ub_rep_mean=79.73284995373336 ub_full_mean=79.77631947938914 ratio=0.9994551074060641 ub_R_mean=79.692677279375"
C616 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 942 | contains "B_RAD Wayformer repl pooled k=128 n=9741 mean=1.0809256743678637 q10=0.029426403730986764 q25=0.2547143038220127 q50=0.6564190032564902 q75=1.4787880035537044 q90=2.6331169146821436"
C617 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 854 | contains "B_RAD Wayformer all pooled k=128 n=17574 mean=0.5991406050994288 q10=0.0 q25=0.0 q50=0.021627405884316987 q75=0.7767746710381036 q90=1.8989932365177988"
C618 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 955 | contains "B_UB Wayformer repl pooled k=128 ub_rep_mean=79.76183777399842 ub_full_mean=79.77631947938914 ratio=0.999818471126705 ub_R_mean=79.692677279375"
C619 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 943 | contains "B_RAD Wayformer repl pooled k=256 n=9741 mean=0.5133782192940779 q10=0.0 q25=0.056370115251450074 q50=0.2817652051517451 q75=0.718413328409186 q90=1.3287470299365791"
C620 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 855 | contains "B_RAD Wayformer all pooled k=256 n=17574 mean=0.2845577121966322 q10=0.0 q25=0.0 q50=0.0 q75=0.3437567333635476 q90=0.9412304810093213"
C621 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 956 | contains "B_UB Wayformer repl pooled k=256 ub_rep_mean=79.77336060326788 ub_full_mean=79.77631947938914 ratio=0.999962910345569 ub_R_mean=79.692677279375"
C622 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 556 | contains "B_KNEED NDPNet repl pooled thr=1 over256=1382 n=8359 mean=66.87043904773299 q10=4.0 q25=14.0 q50=39.0 q75=109.0 q90=177.0"
C623 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 557 | contains "B_KNEED NDPNet repl pooled thr=5 over256=11 n=9730 mean=20.74912641315519 q10=2.0 q25=6.0 q50=12.0 q75=27.0 q90=49.0"
C624 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 558 | contains "B_KNEED NDPNet repl pooled thr=10 over256=0 n=9741 mean=10.366697464326045 q10=2.0 q25=4.0 q50=7.0 q75=13.0 q90=23.0"
C625 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 750 | contains "B_KNEED AutoBot repl pooled thr=1 over256=3791 n=11125 mean=76.05312359550562 q10=1.0 q25=1.0 q50=50.0 q75=140.0 q90=202.0"
C626 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 751 | contains "B_KNEED AutoBot repl pooled thr=5 over256=43 n=14873 mean=34.51475828682848 q10=1.0 q25=1.0 q50=25.0 q75=52.0 q90=84.0"
C627 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 752 | contains "B_KNEED AutoBot repl pooled thr=10 over256=3 n=14913 mean=15.544357272178637 q10=1.0 q25=1.0 q50=12.0 q75=23.0 q90=36.0"
C628 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 944 | contains "B_KNEED Wayformer repl pooled thr=1 over256=1602 n=8139 mean=87.55338493672441 q10=19.0 q25=36.0 q50=68.0 q75=128.0 q90=191.0"
C629 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 945 | contains "B_KNEED Wayformer repl pooled thr=5 over256=14 n=9727 mean=27.468695383982727 q10=5.0 q25=9.0 q50=17.0 q75=36.0 q90=65.0"
C630 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 946 | contains "B_KNEED Wayformer repl pooled thr=10 over256=4 n=9737 mean=13.67854575331211 q10=3.0 q25=4.0 q50=9.0 q75=17.0 q90=31.0"
C631 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 559 | contains "B_ZERO NDPNet repl pooled windows_with_zero_step=41 zero_steps=80 of=9741"
C632 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 392 | contains "B_CHECK NDPNet bound_violations=0 largest_excess_mm=-0.0 unit_ratio_max=0.9999986618254921 unit_ratio_q50=0.9917945158618713 unit=ok"
C633 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 471 | contains "B_ZERO NDPNet all pooled windows_with_zero_step=54 zero_steps=93 of=17574"
C634 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 392 | contains "B_CHECK NDPNet bound_violations=0 largest_excess_mm=-0.0 unit_ratio_max=0.9999986618254921 unit_ratio_q50=0.9917945158618713 unit=ok"
C635 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 753 | contains "B_ZERO AutoBot repl pooled windows_with_zero_step=0 zero_steps=0 of=14916"
C636 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 586 | contains "B_CHECK AutoBot bound_violations=0 largest_excess_mm=-0.0 unit_ratio_max=0.9999981092801216 unit_ratio_q50=0.9910411835595967 unit=ok"
C637 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 665 | contains "B_ZERO AutoBot all pooled windows_with_zero_step=0 zero_steps=0 of=17574"
C638 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 586 | contains "B_CHECK AutoBot bound_violations=0 largest_excess_mm=-0.0 unit_ratio_max=0.9999981092801216 unit_ratio_q50=0.9910411835595967 unit=ok"
C639 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 947 | contains "B_ZERO Wayformer repl pooled windows_with_zero_step=0 zero_steps=0 of=9741"
C640 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 780 | contains "B_CHECK Wayformer bound_violations=0 largest_excess_mm=-0.0 unit_ratio_max=0.9999530830375842 unit_ratio_q50=0.972190165373265 unit=ok"
C641 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 859 | contains "B_ZERO Wayformer all pooled windows_with_zero_step=0 zero_steps=0 of=17574"
C642 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 780 | contains "B_CHECK Wayformer bound_violations=0 largest_excess_mm=-0.0 unit_ratio_max=0.9999530830375842 unit_ratio_q50=0.972190165373265 unit=ok"
C643 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 569 | contains "C_WINDOWS NDPNet valid=5858 of=5858 valid_repl=3247"
C644 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 570 | contains "C_COMMON NDPNet common_mean=28.120786552470253 separate_mean=36.44045955380691 ratio=0.7716913259819879 common_gt_separate=0"
C645 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 577 | contains "C_AVG NDPNet pairs=6 id_ratio_mean=0.1754131804375514 dp_ratio_mean=0.3859900345605345 pa_ratio_mean=0.5977987251469556"
C646 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 763 | contains "C_WINDOWS AutoBot valid=5858 of=5858 valid_repl=4972"
C647 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 764 | contains "C_COMMON AutoBot common_mean=61.68090096252472 separate_mean=75.10567529825612 ratio=0.8212548614679308 common_gt_separate=0"
C648 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 771 | contains "C_AVG AutoBot pairs=6 id_ratio_mean=0.41421013418324115 dp_ratio_mean=0.46209693999671053 pa_ratio_mean=0.6183412429845543"
C649 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 957 | contains "C_WINDOWS Wayformer valid=5858 of=5858 valid_repl=3247"
C650 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 958 | contains "C_COMMON Wayformer common_mean=32.37212593023768 separate_mean=44.17243481156207 ratio=0.7328580837424049 common_gt_separate=0"
C651 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 965 | contains "C_AVG Wayformer pairs=6 id_ratio_mean=0.10810779790306214 dp_ratio_mean=0.3069963709276276 pa_ratio_mean=0.6324207349702387"
C652 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 571 | contains "C_PAIR NDPNet 06->07 H_t_mean=35.36407295714315 id_mean=6.363636000466097 id_ratio=0.1799463542612309 dp_mean=14.70458113857328 dp_ratio=0.415805644230895 pa_mean=20.92276260403416 pa_ratio=0.5916389390269028"
C653 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 572 | contains "C_PAIR NDPNet 06->08 H_t_mean=37.32982257421947 id_mean=7.265906517267303 id_ratio=0.1946407996668392 dp_mean=14.726409961714515 dp_ratio=0.3944945072384242 pa_mean=23.276261705602156 pa_ratio=0.6235299313122663"
C654 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 573 | contains "C_PAIR NDPNet 07->06 H_t_mean=36.62748313005811 id_mean=6.6488271367213265 id_ratio=0.1815256350842466 dp_mean=13.86073200200678 dp_ratio=0.3784243638250988 pa_mean=21.684171347835576 pa_ratio=0.5920191477759661"
C655 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 574 | contains "C_PAIR NDPNet 07->08 H_t_mean=37.32982257421947 id_mean=5.7347720704689635 id_ratio=0.1536244127350737 dp_mean=13.334408667821167 dp_ratio=0.3572052516807328 pa_mean=22.882080698711302 pa_ratio=0.6129705184967583"
C656 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 575 | contains "C_PAIR NDPNet 08->06 H_t_mean=36.62748313005811 id_mean=6.251864315568215 id_ratio=0.1706877945549489 dp_mean=14.03642907573838 dp_ratio=0.3832212283300316 pa_mean=22.035294392246687 pa_ratio=0.601605475156538"
C657 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 576 | contains "C_PAIR NDPNet 08->07 H_t_mean=35.36407295714315 id_mean=6.084533261300092 id_ratio=0.1720540863229693 dp_mean=13.678441914255895 dp_ratio=0.3867892120580246 pa_mean=19.981703407256255 pa_ratio=0.5650283391133026"
C658 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 765 | contains "C_PAIR AutoBot 06->07 H_t_mean=66.27524034730665 id_mean=26.90593074225271 id_ratio=0.4059725864629948 dp_mean=29.426017387970216 dp_ratio=0.44399714333387635 pa_mean=38.35642848560171 pa_ratio=0.5787444645179695"
C659 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 766 | contains "C_PAIR AutoBot 06->08 H_t_mean=86.70098667759504 id_mean=44.14003029484383 id_ratio=0.5091064356508683 dp_mean=45.21529856506196 dp_ratio=0.5215084660247163 pa_mean=62.64709565580932 pa_ratio=0.7225649679024745"
C660 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 767 | contains "C_PAIR AutoBot 07->06 H_t_mean=72.34079886986669 id_mean=29.888728742003128 id_ratio=0.41316558856047103 dp_mean=32.651753143998356 dp_ratio=0.4513601405305925 pa_mean=40.52101889676208 pa_ratio=0.5601406057134513"
C661 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 768 | contains "C_PAIR AutoBot 07->08 H_t_mean=86.70098667759504 id_mean=28.56056469195127 id_ratio=0.32941452901979246 dp_mean=31.10380798511888 dp_ratio=0.35874802787171295 pa_mean=55.45745899312376 pa_ratio=0.6396404599101855"
C662 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 769 | contains "C_PAIR AutoBot 08->06 H_t_mean=72.34079886986669 id_mean=36.972844816310605 id_ratio=0.5110925700837334 dp_mean=41.58891303449914 dp_ratio=0.5749025955507227 pa_mean=46.01270726185854 pa_ratio=0.636054729567342"
C663 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 770 | contains "C_PAIR AutoBot 08->07 H_t_mean=66.27524034730665 id_mean=20.976716364546764 id_ratio=0.31650909532158694 dp_mean=27.97247699071432 dp_ratio=0.42206526666864197 pa_mean=37.96923300836903 pa_ratio=0.5729022302959035"
C664 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 959 | contains "C_PAIR Wayformer 06->07 H_t_mean=43.002765923020384 id_mean=4.395634405795487 id_ratio=0.10221748093283464 dp_mean=13.086599570175471 dp_ratio=0.3043199498748965 pa_mean=26.089444263371913 pa_ratio=0.6066922371941109"
C665 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 960 | contains "C_PAIR Wayformer 06->08 H_t_mean=47.05528449206136 id_mean=4.692407268025843 id_ratio=0.09972115392942726 dp_mean=14.090368785379855 dp_ratio=0.29944285615268196 pa_mean=29.326127783397745 pa_ratio=0.6232270849057414"
C666 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 961 | contains "C_PAIR Wayformer 07->06 H_t_mean=42.459254019604465 id_mean=5.550773349363763 id_ratio=0.13073176808054227 dp_mean=13.376913518410985 dp_ratio=0.315052956706082 pa_mean=27.29951042365456 pa_ratio=0.6429578440320622"
C667 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 962 | contains "C_PAIR Wayformer 07->08 H_t_mean=47.05528449206136 id_mean=6.922276238238673 id_ratio=0.14710943336038107 dp_mean=13.621519752179562 dp_ratio=0.2894790648747992 pa_mean=30.434932226628302 pa_ratio=0.6467909514342208"
C668 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 963 | contains "C_PAIR Wayformer 08->06 H_t_mean=42.459254019604465 id_mean=4.399521603174252 id_ratio=0.10361749646244106 dp_mean=13.603383101897787 dp_ratio=0.3203867664659576 pa_mean=27.40498044593771 pa_ratio=0.6454418731258013"
C669 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 964 | contains "C_PAIR Wayformer 08->07 H_t_mean=43.002765923020384 id_mean=2.8059070250367935 id_ratio=0.06524945465274656 dp_mean=13.472621708493234 dp_ratio=0.31329663149134845 pa_mean=27.066560934399533 pa_ratio=0.6294144191294954"
C670 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 320 | contains "D_COL NDPNet S-N1(F0) point=0.4767759453124636 sim95=0.030709988705111824,0.9228419019198153 sd=0.19173738805832388"
C671 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 335 | contains "D_COL AutoBot S-N1(F0) point=6.927638869770506 sim95=4.685111698574229,9.170166040966784 sd=0.912830327836519"
C672 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 350 | contains "D_COL Wayformer S-N1(F0) point=1.1422163320589125 sim95=0.41493718848424854,1.8694954756335764 sd=0.31869051497890843"
C673 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 321 | contains "D_COL NDPNet S-N2(F0) point=0.4767759453124637 sim95=0.030709988705111935,0.9228419019198155 sd=0.19173738805832388"
C674 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 336 | contains "D_COL AutoBot S-N2(F0) point=6.924529481121478 sim95=4.682027210168471,9.167031752074486 sd=0.9128201920854259"
C675 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 351 | contains "D_COL Wayformer S-N2(F0) point=1.1397304240225667 sim95=0.41236858096733897,1.8670922670777945 sd=0.31872675352676477"
C676 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 322 | contains "D_COL NDPNet S-N3(F0) point=0.4879456314801781 sim95=0.04149390554998972,0.9343973574103666 sd=0.1919032074876215"
C677 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 337 | contains "D_COL AutoBot S-N3(F0) point=6.992043769557062 sim95=4.74898010137236,9.235107437741764 sd=0.9130487112425786"
C678 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 352 | contains "D_COL Wayformer S-N3(F0) point=1.1499270614615962 sim95=0.4221614357482829,1.8776926871749096 sd=0.3189036893077255"
C679 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 323 | contains "D_COL NDPNet S-N4(F0) point=0.47997031619639813 sim95=0.03374335032585973,0.9261972820669365 sd=0.19180659642340828"
C680 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 338 | contains "D_COL AutoBot S-N4(F0) point=6.939485027863867 sim95=4.697927199206337,9.181042856521398 sd=0.9124357527879776"
C681 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 353 | contains "D_COL Wayformer S-N4(F0) point=1.156840367975698 sim95=0.4297568045381053,1.8839239314132907 sd=0.31860481262493123"
C682 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 324 | contains "D_COL NDPNet S-N5(F0) point=0.3701435869277953 sim95=-0.07339104620055242,0.813678220056143 sd=0.1906493217196901"
C683 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 339 | contains "D_COL AutoBot S-N5(F0) point=7.1778026903931815 sim95=4.9349824465253125,9.42062293426105 sd=0.9129496243276943"
C684 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 354 | contains "D_COL Wayformer S-N5(F0) point=1.1575395808251374 sim95=0.46856507421219107,1.8465140874380839 sd=0.30190559190327965"
C685 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 325 | contains "D_COL NDPNet S-N6(F0) point=0.5030158272993407 sim95=0.02046397696699609,0.9855676776316853 sd=0.207420517111729"
C686 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 340 | contains "D_COL AutoBot S-N6(F0) point=1.2086175013469405 sim95=-1.0708255003318856,3.4880605030257668 sd=0.9278570753714289"
C687 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 355 | contains "D_COL Wayformer S-N6(F0) point=1.4450808865979718 sim95=0.7183083897592835,2.1718533834366602 sd=0.31846850461242543"
C688 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 326 | contains "D_COL NDPNet S-N6-1se point=0.4820597686600275 sim95=0.00704109639766709,0.9570784409223878 sd=0.2041824491410131"
C689 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 341 | contains "D_COL AutoBot S-N6-1se point=1.7258314038140112 sim95=-0.5203669493864889,3.9720297570145116 sd=0.9143246982573128"
C690 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 356 | contains "D_COL Wayformer S-N6-1se point=1.5682761351371182 sim95=0.818865439299642,2.317686830974594 sd=0.3283884636279668"
C691 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 327 | contains "D_COL NDPNet S-C(F0) point=0.31515403605683395 sim95=-0.10464508760449087,0.7349531597181588 sd=0.18044682919133384"
C692 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 342 | contains "D_COL AutoBot S-C(F0) point=7.768407679674927 sim95=5.497094558882324,10.03972080046753 sd=0.9245477723984421"
C693 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 357 | contains "D_COL Wayformer S-C(F0) point=1.1165434364036457 sim95=0.4033832604508174,1.829703612356474 sd=0.3125036456012753"
C694 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 328 | contains "D_COL NDPNet S-CG(F0) point=0.29079879624797866 sim95=-0.1318346771163731,0.7134322696123304 sd=0.1816651485919794"
C695 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 343 | contains "D_COL AutoBot S-CG(F0) point=2.3093938845071484 sim95=-1.1434290262903852,5.762216795304682 sd=1.4054864128773987"
C696 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 358 | contains "D_COL Wayformer S-CG(F0) point=0.9827708512578777 sim95=0.29962091243752775,1.6659207900782276 sd=0.2993532919703701"
C697 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 329 | contains "D_COL NDPNet S-M1 point=0.47597260600242647 sim95=-0.003472975193134664,0.9554181871979877 sd=0.20608531561950372"
C698 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 344 | contains "D_COL AutoBot S-M1 point=0.6886458108338422 sim95=-1.565346404543414,2.9426380262110987 sd=0.91749722336974"
C699 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 359 | contains "D_COL Wayformer S-M1 point=1.246749592007649 sim95=0.5240956241478956,1.9694035598674025 sd=0.31666378336770357"
C700 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 330 | contains "D_MIN NDPNet arm=CG(F0) point=0.29079879624797866 A95_of_min=-0.08306251342061596,0.6174231520463405 q=2.32644222978392"
C701 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 345 | contains "D_MIN AutoBot arm=M1 point=0.6886458108338422 A95_of_min=-1.1312019192693714,2.473637676809498 q=2.4566746993510247"
C702 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 360 | contains "D_MIN Wayformer arm=CG(F0) point=0.9827708512578777 A95_of_min=0.3817699329088611,1.5658361821757016 q=2.2820859404077236"
C703 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 379 | contains "E_MEAN NDPNet q1 seeds=3 n=650.0 W2_mean=0.2780414983033774 W2_contrib=0.03085130998586468 N6_rate=0.05846153846153846 S_rate=0.27692307692307694"
C704 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 380 | contains "E_MEAN NDPNet q2 seeds=3 n=650.0 W2_mean=0.06427213625467933 W2_contrib=0.007131595863014946 N6_rate=0.11846153846153847 S_rate=0.3276923076923077"
C705 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 381 | contains "E_MEAN NDPNet q3 seeds=3 n=649.0 W2_mean=0.5136512044367144 W2_contrib=0.05690673125288966 N6_rate=0.14278376990241395 S_rate=0.4047252182845403"
C706 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 382 | contains "E_MEAN NDPNet q4 seeds=3 n=649.0 W2_mean=0.2980187192585617 W2_contrib=0.03301709607354158 N6_rate=0.19619928094504366 S_rate=0.519774011299435"
C707 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 383 | contains "E_MEAN NDPNet q5 seeds=3 n=649.0 W2_mean=3.3858075090578836 W2_contrib=0.3751090941240298 N6_rate=0.3379558294812532 S_rate=0.6522855675398048"
C708 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 361 | contains "E_CHECK NDPNet 20261006 valued=3247 finite_zero=0 contributions_sum_to_W2_mean=yes off_support=0.0"
C709 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 367 | contains "E_CHECK NDPNet 20261007 valued=3247 finite_zero=0 contributions_sum_to_W2_mean=yes off_support=0.0"
C710 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 373 | contains "E_CHECK NDPNet 20261008 valued=3247 finite_zero=0 contributions_sum_to_W2_mean=yes off_support=0.0"
```
