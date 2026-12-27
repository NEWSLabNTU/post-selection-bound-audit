# 第三批：第 4 件乙部，速度层、菜单与便条第五节三小件（科研（11），2026-12-26）

Tier 1 - 若这里有错，丢的是几张事后描述表和两格速度读取的一个核对结论；都只读已存记录和决策时的历史特征，可另出新版重算，旧版留档 [N01]。
Action: none

交负责人，由负责人转主线总表（二）。照统筹 11:59 的次序 [C01][C03]，这一份交第 4 件乙部，含便条第五节三小件 [C02]。第 5 件第九节第 1 步的只读核对下一份交；验收计划照统筹的话先不写 [C05]。所有表都是事后描述，非登记结果。DenseTNT 的数只在 241 的受限文件里，本文件没有。

## 零 先说结论

1. **问一，AutoBot 历史特征表：四条都守住了。** 速度栏是 v0：部署的 features.py 第 19 行 ALL_NAMES 的第五个名字，arms.py 第 134 行把 common[:, 4] 传给窗表 [C102][C190][C191]。只留 scenario_id 与 v0 两栏，读前读后的摘要都等于首读绑定的 2decaf62… [C103][C187]。条件四：首读记录没存十层各层的窗数，写“未核”，找过哪里见第一节 [C111][C06]。另用存下的 P3 三档窗数核了一遍，三颗都相同 [C108][C109][C110]。
2. **守卫加的一条：拒开例子 9 个，全被拒** [C179][C04]。converted 下打开 0 个，带真值字样的路径 0 个 [C175][C174]。**但有一处照实说：** 守卫在 formal_v1 下放行了 4 个文件，不是 1 个。历史特征表之外，还有 AutoBot 三颗的 ACTION_IDENTITIES.jsonl，是甲部那份读取，第二批已交 [C175]。历史特征表所在的 cl279_port 里，别的文件被拒（例子第 2 条）[C179]。
3. **问二：NDPNet 五条都守住了**，P3 三档窗数三颗都和存的相同 [C105][C106][C107]。DenseTNT 同法核对，三条核对都是“相同”，数在受限文件里 [C177][C172]。**Wayformer 停在条件四** [C07][C08]：首读记录里没找到依赖速度、又不碰真值就能对的项，所以没读速度，也没出表 [C115]。
4. 便条第五节三小件都做了：名册排序规则见第三节；表 G 补、表 H 补见第四节。

## 一 问一：AutoBot 历史特征表

- **条件 1，路径与摘要。** AutoBot 首读配置的 history 一项是 /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv，摘要 2decaf62… [C186][C187]。程序读之前、读之后各算一次，都等于 2decaf62… [C103]。
- **条件 2，速度是哪一栏。**
  - arms.py 第 93 行读这张表；第 127 行按 ALL_NAMES[:5] 取五栏，组成 common；第 134 行把 common[:, 4] 传给 AD.womd_table，就是窗表的速度位 [C188][C189][C190]。
  - ALL_NAMES 在部署的 dev35/cl298/features.py 第 19 行：先是 ego_speed_last2、ego_path_len，再接第 12 行 COUNTS 的 N_w_div_100、L_w_div_100、v0。第五个是 v0 [C191][C192][C102]。
  - features.py 会导入别的包，所以我没导入它，而是静态读它的字面量 [C102]。
- **条件 3，只读两栏。** 程序留下的列位置是 0 和 5，即 scenario_id 与 v0 [C103]。守卫见零节第 2 条。
- **条件 4，十层窗数。**
  - AutoBot 三颗的 SEED_AGGREGATES 里，与层有关的键是 N6_layers_per_exclusion_set，存的是层数（最少 10，最多 10），不是窗数 [C112][C113][C114]。
  - 同一文件里还有 fast_records=31736。部署的 readings.py 说明它是 CL429 训练集的十层合计 [C248][C249]，不是这 5,858 窗，所以对不上。
  - PROFILE_AGGREGATES 的格是 P3 三档和加速度档，没有十层 [C193][C250]。
  - 找过：seed 目录下各 JSON 的键名（20261006 那颗）、PROFILE_AGGREGATES.csv 的表头与格名 [C194][C193][C250]。所以写“未核”[C111]。
  - 另核一项：PROFILE_AGGREGATES 里 eval 一侧 top1、t10 的 P3 三档窗数，用读到的 v0 重算，三颗都相同（1963、1439、2456）[C108][C109][C110]。三档切点不随外折变，所以这一项核的是“速度栏与档对得上”，不核十层切点。
- 读到的 v0 与 NDPNet 用的 k31 速度逐窗比：5,858 窗全相同，最大差 0.0 [C104]。

## 二 问二：NDPNet、DenseTNT、Wayformer 的速度

**NDPNet，五条：**
1. **路径与摘要。** 首读的源钉文件 s5_source_pins.json 写的 features 是 /mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl，摘要 74e26624… [C195][C196]。241 上部署的钉文件与本机这份同摘要 3434af1b… [C197][C198]。首读 main.py 读之前核这个摘要（第 55–56 行；241 上 NDPNet 部署的 main.py 与本机副本同摘要 267040b9…）[C199][C251][C252]。我的程序读前读后两次摘要，都等于 74e26624… [C101]。
2. **用拟合自己的函数。**
   - 首读把每窗 speed 原样送进拟合：main.py 第 211 行收集，reader_r2.py 第 217 行当作 v0 [C200][C201]。
   - 十层用 cl243_core 的 decile_cuts 和 stratum_p10，三档用 stratum_p3，都是导入的，没有重写 [C202][C203][C253]。
   - 外折规则照 cl298_core 第 161–162、167 行：定切点的窗不含本窗所在的外折 [C204][C205][C206]。
   - 导入的模块文件都来自该格自己的代码树，路径和摘要逐个打印了 [C254][C255]。
3. **只读历史帧。** k31 里只用了 id、fold、speed。守卫见第五节 [C174]。
4. **核对。** P3 三档窗数，存的（seed.json profiles 里 top1_10 的 n）与重算的，三颗都相同 [C105][C106][C107]。
5. 文件找到了。

**DenseTNT。** 和 NDPNet 共用 k31_a.jsonl：DenseTNT 读取程序绑定的是同一路径、同一摘要 [C207][C208]。同法做的三条核对都相同，没停 [C177]。数和表都在受限文件 /home/thsxw/cl1329_b2_01/item4b01/out/densetnt/item4_densetnt.txt（25,135 字节，ec286329…，权限 600）[C172][C209]。

**Wayformer，停在条件四。**
- 首读记录里找过三处：运行目录各 JSON 的键名（10 个文件）[C210]；REDUCED.stats 的 79 个键名（第二批已列）；三颗 prelog.json 全文 [C211]。
- prelog.json 里有个 cuts 键，三颗都是 [19.0, 21.0] [C211]。它切的是什么量我没查到：入口代码的 .py 文件里没有这个名字 [C212]；正式运行是由 command.json 里一段内联加载器从文件描述符读代码起的 [C213]，我没追到定义 cuts 的那一行。所以不拿它当可对的项。数值上它不在 v0 十分位切点的范围内（九个切点最大约 14 m/s，见表 B3-2），但这只是推测，不算核对 [N02]。
- 所以没读 Wayformer 的速度，没出表 [C115]。要不要追 cuts 的定义，见第七节。

## 三 便条第五节第 1 项：名册排序规则

**NDPNet：不排序，用首读第 0 阶段存下的原生次序。** DenseTNT 的 reader_r2.py、ledger.py 与 NDPNet 同摘要 [C266][C263][C264]；r9_input.py 两格不同，DenseTNT 那份这次没读 [C265]。
- 读取程序：ledger.py 第 36 行直接取存下的 roster 和 outside，第 39 行要求 sdc 在第 0 位 [C214][C215][C256]；r9_input.py 第 30 行要求历史里的 slot_ids、cand_ids 与存下的次序逐位相同（physical order）[C216][C257]。
- 生成 k31 的程序：history_k31.py 用 roster 和 outside 拼成 ids，注释写着 Native manifest is authoritative … No sort. [C217][C218]。run_k31.py 要求 ids 的前 32 位等于 roster、其后等于 outside（R1 original order）[C219][C220]，check_ids 再查一次（R3 roster order）[C221]；按距离重排的名册必须被拒（R3_distance_resort）[C222][C223]。

**Wayformer（wfledger/history.py，241 上 14abf3e9…）[C224]：**
- 行号按 look 输出：从第 102 行起印的是文件第 40 行，所以文件行号等于输出行号减 62 [C258]。
- validate_ids（文件第 55–68 行）：32 个槽，目标在第 0 槽，占用的槽是紧凑前缀 [C225][C226]；窗外候选必须按 id 的 UTF-8 字节排序 [C229]；有窗外候选时，槽必须全满 [C230]。
- build_window（文件第 135–168 行）：槽来自传入的 slot_ids，与原生 S0 逐槽核同字节 [C227][C259]；窗外候选是独立历史池减去占用的槽，按 UTF-8 字节排序 [C228]。

**两边是否相同。**
- 槽内：两边都用原生次序。
- 窗外候选：写法不同。NDPNet 用第 0 阶段的行序，Wayformer 按 id 字节排序。具体窗上两种次序是否碰巧一致，要读两边的 id 清单才知道，这次没读。
- 与第二批的 115 窗：两段代码都不决定谁进名册、谁进窗外。名册各取自己的原生记录：NDPNet 取第 0 阶段存的 roster，Wayformer 取传入的 slot_ids。所以排序规则的差别解释不了那 115 窗的划分不同；两份原生记录为什么划分不同，仍然没查清。

## 四 第 4 件乙部的表（事后描述，非登记结果）

- **程序与运行。**
  - 程序 b2_item4b_01.py（b4cf4d6d…），是第三版甲部程序加上乙部 [C180][C169]。
  - 本机测试 test_b2_item4b_02.py（be83337a…），33 条全过 [C181][C182][C183]。
  - 241 上 #12672 起跑，自检 18 条全过，9 个拒开例子全被拒 [C231][C170][C179]；#12675 读回，退出码 0，用时 80.5 秒 [C232][C178][C173]。
  - 表由 make_b3_tables_02.py（1476a97e…）从读回文件生成 [C184]。
- **甲部复现。** 新程序重出的甲部 465 行，与第二批逐行比较，0 行不符 [C233][C234][C235]。新增 9 行是表 H 补的 S 出手率，每格 3 行 [C236][C260]。
- **规矩同第二批。** 每窗三颗取均值，窗等权，同一张重抽表；A95 取重抽的 2.5% 与 97.5% 分位；点四舍五入，区间两端向外取整。切点：每窗用所在外折实际用的那套（统筹对第二批第一份的回复第 1 件）。
- **菜单（表 B3-4）。** S 的菜单是本窗名册乘窗外候选。S_donor 用 T1 拟合自己的 first_donor（同档、不同日，按 1+|v0| 与 id 排）[C237]。AutoBot 的供体要用部署窗表的日序号，这次没重建，写 NA [C149]。
- **表 H 补的出手标记。** NDPNet 用存下的 S_abstain 取反；AutoBot 用存下的 srow ≥ 0；Wayformer 用 W1 ≠ 0。Wayformer 这一格是增量非零，不是存下的出手标记 [C238][C239][C240]。

### 表 B3-1　速度输入与核对（第二节问一、问二；只读，不读真值）

| 项 | 读数 | 出处 |
|---|---|---|
| NDPNet、DenseTNT 拟合的速度输入 k31_a.jsonl（栏 speed） | `windows=5858 sha256_before_and_after=74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855 field=speed seconds=16.4` | [C101] |
| AutoBot 部署拟合传给窗表的那一栏（静态读 features.py，不运行） | `ALL_NAMES[4]=v0 ALL_NAMES[:5]=ego_speed_last2,ego_path_len,N_w_div_100,L_w_div_100,v0 features.py=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/cl298/features.py line=19 sha256=3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3` | [C102] |
| AutoBot 历史特征表（只留 scenario_id 与该栏） | `rows=5858 sha256_before_and_after=2decaf62a49f8b8423cf1df393949c3eba86bec21c39a814a0d86eb8a7dff792 kept_column_positions=0,5` | [C103] |
| k31 速度与 AutoBot v0 逐窗比较（描述） | `k31_speed_vs_AutoBot_v0 windows=5858 equal=5858 max_abs_diff=0.0` | [C104] |
| 条件四，NDPNet 20261006：P3 三档窗数，存的对重算 | `P3_counts stored=5858,1963,1439,2456 recomputed=5858,1963,1439,2456 match=yes` | [C105] |
| 条件四，NDPNet 20261007：P3 三档窗数，存的对重算 | `P3_counts stored=5858,1963,1439,2456 recomputed=5858,1963,1439,2456 match=yes` | [C106] |
| 条件四，NDPNet 20261008：P3 三档窗数，存的对重算 | `P3_counts stored=5858,1963,1439,2456 recomputed=5858,1963,1439,2456 match=yes` | [C107] |
| 条件四，AutoBot 20261006：P3 三档窗数，存的对重算 | `P3_counts sides=eval stored_eval=1963,1439,2456 recomputed=1963,1439,2456 match=yes` | [C108] |
| 条件四，AutoBot 20261007：P3 三档窗数，存的对重算 | `P3_counts sides=eval stored_eval=1963,1439,2456 recomputed=1963,1439,2456 match=yes` | [C109] |
| 条件四，AutoBot 20261008：P3 三档窗数，存的对重算 | `P3_counts sides=eval stored_eval=1963,1439,2456 recomputed=1963,1439,2456 match=yes` | [C110] |
| 条件四，AutoBot 十层窗数 | 未核：`ten_layers not_checked record_holds_no_window_count_per_layer` | [C111] |
| AutoBot 20261006 记录里与层有关的项（层数，非窗数） | `SEED_AGGREGATES.arms.checks.N6_layers_per_exclusion_set={"max": 10, "min": 10}` | [C112] |
| AutoBot 20261007 记录里与层有关的项（层数，非窗数） | `SEED_AGGREGATES.arms.checks.N6_layers_per_exclusion_set={"max": 10, "min": 10}` | [C113] |
| AutoBot 20261008 记录里与层有关的项（层数，非窗数） | `SEED_AGGREGATES.arms.checks.N6_layers_per_exclusion_set={"max": 10, "min": 10}` | [C114] |
| Wayformer | `NA no_first_read_item_depends_on_the_speed_without_truth condition_4_stop no_speed_read` | [C115] |

### 表 B3-2　十层的窗数与切点（每窗用所在外折的那套切点；m/s）

| 格 | 各层窗数（v0…v9） | 各层可替换窗数 | 切点若含外折会换层的窗数 | 出处 |
|---|---|---|---|---|
| NDPNet | 474,519,499,540,531,575,614,663,624,819 | 322,331,322,313,332,322,328,325,326,326 | 141 | [C116] |
| AutoBot | 539,543,544,570,562,576,611,578,591,744 | 500,492,504,488,497,498,507,488,501,497 | 119 | [C117] |

| 格 | 外折 | 定切点的窗数 | 九个切点（四位小数，四舍五入） | 出处 |
|---|---|---|---|---|
| NDPNet | 0 | 2617 | 0.0004, 0.0008, 0.0049, 0.7613, 2.3290, 4.3842, 6.4140, 9.5431, 13.4515 | [C118] |
| NDPNet | 1 | 2540 | 0.0004, 0.0008, 0.0018, 0.5591, 2.1222, 4.1668, 6.1871, 9.3474, 13.3976 | [C119] |
| NDPNet | 2 | 2612 | 0.0004, 0.0007, 0.0021, 0.6981, 2.2254, 4.2836, 6.2915, 9.3278, 13.4356 | [C120] |
| NDPNet | 3 | 2581 | 0.0005, 0.0008, 0.0031, 0.7602, 2.2547, 4.2821, 6.1797, 9.3144, 13.3968 | [C121] |
| NDPNet | 4 | 2638 | 0.0004, 0.0008, 0.0024, 0.6897, 2.2085, 4.1769, 6.2670, 9.3985, 13.2824 | [C122] |
| AutoBot | 0 | 3994 | 0.0005, 0.0008, 0.0245, 1.0928, 2.9040, 4.8296, 6.9379, 9.9962, 13.9893 | [C123] |
| AutoBot | 1 | 3916 | 0.0005, 0.0008, 0.0144, 1.0432, 2.8084, 4.7837, 6.9961, 9.9553, 13.9932 | [C124] |
| AutoBot | 2 | 4015 | 0.0005, 0.0008, 0.0261, 1.1325, 2.8913, 4.8776, 6.9602, 9.9787, 14.0094 | [C125] |
| AutoBot | 3 | 3987 | 0.0005, 0.0009, 0.0230, 1.0941, 2.9821, 4.9306, 7.1083, 10.0540, 14.1916 | [C126] |
| AutoBot | 4 | 3976 | 0.0005, 0.0008, 0.0159, 1.0521, 2.8088, 4.7380, 6.8387, 9.9450, 13.9078 | [C127] |

### 表 B3-3　十层分表（mm；点 [A95]，同一张重抽表；增量都是相对校准）

**NDPNet**

| 层 | 窗数 | 原生误差 E | 校准增益 B | C(F0) 增量 | CG(F0) 增量 | N6 增量 | M1 增量 | S 增量 | S 减 CG(F0) | 出处 |
|---|---|---|---|---|---|---|---|---|---|---|
| v0 | 474 | 49.467 [40.210, 60.055] | 1.215 [1.060, 1.368] | -0.519 [-0.749, -0.290] | -0.165 [-0.370, 0.001] | 0.005 [-0.004, 0.013] | 0.003 [-0.006, 0.010] | 0.966 [0.472, 1.458] | 1.131 [0.647, 1.620] | [C128] |
| v1 | 519 | 59.592 [49.193, 71.106] | 1.143 [0.978, 1.310] | -0.139 [-0.402, 0.129] | 0.235 [-0.045, 0.547] | 0.021 [0.010, 0.032] | 0.020 [0.010, 0.030] | 0.858 [0.153, 1.577] | 0.624 [0.084, 1.155] | [C129] |
| v2 | 499 | 80.593 [65.613, 96.617] | 1.020 [0.842, 1.194] | -0.164 [-0.463, 0.132] | -0.059 [-0.358, 0.229] | 0.018 [-0.010, 0.051] | 0.018 [-0.009, 0.051] | 1.514 [0.045, 2.919] | 1.573 [0.326, 2.786] | [C130] |
| v3 | 540 | 231.767 [208.265, 256.545] | 1.028 [-0.180, 2.220] | 0.017 [-0.600, 0.604] | -0.491 [-1.495, 0.502] | -0.166 [-0.789, 0.488] | -0.197 [-0.833, 0.480] | 0.217 [-1.528, 1.987] | 0.707 [-0.678, 2.127] | [C131] |
| v4 | 531 | 243.569 [222.690, 265.179] | -0.295 [-0.770, 0.181] | 0.699 [0.101, 1.294] | 0.303 [-0.670, 1.268] | 0.162 [-0.607, 0.930] | 0.109 [-0.660, 0.856] | 0.401 [-0.863, 1.669] | 0.098 [-0.886, 1.063] | [C132] |
| v5 | 575 | 326.208 [302.124, 351.711] | -0.322 [-0.726, 0.072] | 0.738 [0.167, 1.310] | 0.738 [-0.231, 1.719] | -0.343 [-1.560, 0.885] | -0.229 [-1.437, 0.951] | 0.955 [-0.447, 2.385] | 0.218 [-1.080, 1.521] | [C133] |
| v6 | 614 | 330.043 [304.766, 356.333] | -0.148 [-0.644, 0.340] | 0.791 [0.168, 1.416] | 1.097 [-0.069, 2.277] | 0.901 [-0.359, 2.152] | 1.065 [-0.146, 2.299] | 0.332 [-1.227, 1.880] | -0.765 [-2.140, 0.632] | [C134] |
| v7 | 663 | 354.717 [327.962, 383.519] | -0.968 [-1.486, -0.462] | 0.680 [0.190, 1.176] | 0.799 [0.056, 1.561] | 0.938 [-0.005, 1.963] | 0.848 [-0.084, 1.858] | 1.427 [0.096, 2.757] | 0.627 [-0.531, 1.786] | [C135] |
| v8 | 624 | 329.320 [306.149, 354.052] | -0.452 [-1.268, 0.366] | -0.002 [-0.513, 0.482] | -0.361 [-1.371, 0.459] | -0.714 [-1.708, 0.121] | -0.672 [-1.651, 0.142] | -0.589 [-2.032, 0.756] | -0.228 [-1.308, 0.821] | [C136] |
| v9 | 819 | 322.333 [302.275, 343.411] | -1.539 [-2.655, -0.398] | 0.376 [-0.005, 0.768] | 0.584 [0.022, 1.175] | -0.004 [-0.805, 0.859] | 0.084 [-0.688, 0.922] | 0.213 [-0.988, 1.451] | -0.372 [-1.387, 0.596] | [C137] |

**AutoBot**

| 层 | 窗数 | 原生误差 E | 校准增益 B | C(F0) 增量 | CG(F0) 增量 | N6 增量 | M1 增量 | S 增量 | S 减 CG(F0) | 出处 |
|---|---|---|---|---|---|---|---|---|---|---|
| v0 | 539 | 29.533 [20.500, 39.863] | 0.514 [0.481, 0.546] | -32.864 [-35.518, -30.226] | -10.142 [-13.054, -7.444] | -0.068 [-0.083, -0.054] | -0.064 [-0.078, -0.050] | -1.264 [-2.649, -0.033] | 8.877 [6.080, 11.848] | [C138] |
| v1 | 543 | 35.899 [24.526, 49.198] | 0.523 [0.489, 0.557] | -30.751 [-33.518, -28.039] | -8.062 [-10.912, -5.396] | -0.057 [-0.073, -0.042] | -0.054 [-0.069, -0.039] | -1.488 [-3.232, 0.181] | 6.574 [3.661, 9.595] | [C139] |
| v2 | 544 | 88.559 [66.998, 111.770] | 0.391 [0.349, 0.433] | -27.861 [-31.175, -24.656] | -10.020 [-13.457, -6.889] | -0.100 [-0.127, -0.074] | -0.097 [-0.124, -0.071] | -0.589 [-2.420, 1.280] | 9.431 [6.212, 12.948] | [C140] |
| v3 | 570 | 456.665 [410.429, 503.812] | 4.717 [1.588, 7.818] | 29.506 [20.780, 38.235] | 34.238 [21.654, 46.731] | 19.072 [12.918, 25.229] | 19.957 [13.779, 26.137] | 25.542 [16.991, 34.054] | -8.697 [-18.875, 1.910] | [C141] |
| v4 | 562 | 443.914 [411.567, 477.565] | 1.631 [0.609, 2.662] | 30.384 [22.040, 38.665] | 25.550 [14.052, 37.059] | 22.877 [13.692, 31.886] | 23.853 [14.670, 32.848] | 18.497 [9.744, 27.309] | -7.053 [-16.113, 1.887] | [C142] |
| v5 | 576 | 504.309 [469.480, 540.913] | 3.026 [0.624, 5.434] | 12.105 [6.605, 17.877] | 7.777 [0.141, 16.411] | 1.646 [-6.186, 9.365] | 2.724 [-4.900, 10.330] | 6.947 [0.061, 13.765] | -0.830 [-8.734, 6.247] | [C143] |
| v6 | 611 | 494.605 [458.860, 532.389] | 2.440 [1.284, 3.600] | 19.145 [13.759, 24.770] | 17.198 [9.694, 25.314] | 12.768 [5.735, 19.914] | 13.584 [6.674, 20.515] | 9.303 [2.965, 15.473] | -7.895 [-15.261, -1.020] | [C144] |
| v7 | 578 | 503.247 [469.996, 537.888] | 6.193 [0.343, 12.033] | 18.288 [13.321, 23.427] | 10.398 [-9.881, 24.136] | 17.138 [8.602, 25.921] | 18.224 [9.767, 26.870] | 18.708 [11.552, 25.853] | 8.310 [-5.286, 28.956] | [C145] |
| v8 | 591 | 553.447 [517.933, 590.680] | 19.012 [9.425, 28.475] | 31.173 [25.647, 36.669] | 32.511 [23.957, 40.649] | 43.305 [33.635, 52.575] | 43.446 [33.808, 52.690] | 45.144 [34.678, 55.465] | 12.633 [3.872, 21.576] | [C146] |
| v9 | 744 | 558.797 [524.317, 594.077] | 21.315 [18.067, 24.729] | 26.655 [21.197, 32.055] | 33.615 [25.537, 41.629] | 30.102 [20.318, 39.766] | 30.312 [20.626, 39.957] | 36.299 [28.372, 44.607] | 2.684 [-3.084, 8.851] | [C147] |

### 表 B3-4　S 与 S_donor 的菜单（NDPNet；供体用 T1 拟合自己的函数与参数）

| 可替换窗 | 有供体 | 无供体 | 本窗菜单动作数均值 | 供体菜单动作数均值 | 两者动作数不同的窗 | 供体都可替换 | 出处 |
|---|---|---|---|---|---|---|---|
| 3247 | 3247 | 0 | 922.84 | 923.78 | 3200 | yes | [C148] |

AutoBot：`NA donor_needs_the_deployed_window_table_day_index_not_rebuilt` [C149]

### 表 G 补　组合减 S、组合减修正、两种组合之差（便条第五节第 2 项；mm，配对差 [A95]）

| 格 | 窗 | 修正 | 组合减 S | 组合减修正 | N6 组合减强修正组合 | 出处 |
|---|---|---|---|---|---|---|
| NDPNet | 全部窗 | N6 | -0.099 [-0.367, 0.174] | 0.404 [0.114, 0.693] | — | [C150] |
| NDPNet | 本格可替换窗 | N6 | -0.179 [-0.662, 0.314] | 0.729 [0.206, 1.252] | — | [C151] |
| AutoBot | 全部窗 | N6 | 1.410 [-0.324, 3.085] | 2.619 [1.908, 3.337] | — | [C152] |
| AutoBot | 全部窗 | strong | 2.217 [0.409, 3.941] | 2.860 [2.104, 3.623] | -0.807 [-1.637, 0.051] | [C153] |
| AutoBot | 本格可替换窗 | N6 | 1.661 [-0.382, 3.636] | 3.085 [2.246, 3.927] | — | [C154] |
| AutoBot | 本格可替换窗 | strong | 2.612 [0.482, 4.640] | 3.369 [2.479, 4.267] | -0.951 [-1.931, 0.060] | [C155] |
| Wayformer | 全部窗 | N6 | -1.280 [-1.880, -0.696] | 0.165 [-0.025, 0.353] | — | [C156] |
| Wayformer | 本格可替换窗 | N6 | -2.310 [-3.392, -1.258] | 0.297 [-0.045, 0.637] | — | [C157] |

### 表 H 补　三档的 S 出手率（便条第五节第 3 项；本格可替换窗，每窗三颗取均值；点 [A95]）

| 格 | 档 | 窗数 | 替换数范围 | S 出手率 | 出处 |
|---|---|---|---|---|---|
| NDPNet | 0 | 1133 | 31–403 | 0.4081 [0.3921, 0.4240] | [C158] |
| NDPNet | 1 | 1071 | 434–1023 | 0.4248 [0.4080, 0.4417] | [C159] |
| NDPNet | 2 | 1043 | 1054–7409 | 0.4784 [0.4617, 0.4954] | [C160] |
| AutoBot | 0 | 1725 | 14–238 | 0.7884 [0.7713, 0.8051] | [C161] |
| AutoBot | 1 | 1600 | 252–518 | 0.7354 [0.7164, 0.7544] | [C162] |
| AutoBot | 2 | 1647 | 532–3584 | 0.7824 [0.7650, 0.7998] | [C163] |
| Wayformer | 0 | 1133 | 31–403 | 0.3174 [0.2988, 0.3363] | [C164] |
| Wayformer | 1 | 1071 | 434–1023 | 0.3548 [0.3348, 0.3749] | [C165] |
| Wayformer | 2 | 1043 | 1054–7409 | 0.3857 [0.3650, 0.4070] | [C166] |

AutoBot 其余可替换窗与三档逐窗对照：`other=1725 ter0=1725 both=1725 same_set=yes ter1=1600 both=0 same_set=no ter2=1647 both=0 same_set=no` [C167]

AutoBot store npz 成员名：`min_ade,offsets,pw_ade,top1_ade,top1_mode,window_ids_json` [C168]

### 表 B3-5　运行事实

| 项 | 读数 | 出处 |
|---|---|---|
| PROGRAM | `PROGRAM b2_item4b_01.py b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683 numpy 2.2.6 python 3.10.22` | [C169] |
| SELFTEST 18 | `SELFTEST 18/18 PASS` | [C170] |
| DRAWS | `DRAWS columns=732 seconds=7.8` | [C171] |
| DT_FILE | `DT_FILE item4_densetnt.txt bytes 25135 sha256 ec28632971349df91d711387ed72fa359adad21f7a04995b0b7454ca8103f3e3` | [C172] |
| DONE | `DONE seconds 80.5` | [C173] |
| OPEN_CHECK | `OPEN_CHECK opened=75 truth_word_paths=0 journal_paths=0 stream_paths=0` | [C174] |
| OPEN_FORMAL_V1 | `OPEN_FORMAL_V1 n=4 converted=0 /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007/ACTION_IDENTITIES.jsonl /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008/ACTION_IDENTITIES.jsonl` | [C175] |
| OPEN_SPEED_INPUTS | `OPEN_SPEED_INPUTS k31_a=True ab_history=True` | [C176] |
| DT_CHECK_LINES | `DT_CHECK_LINES 3 MATCH_YES 3 MATCH_NO 0 STOP 0 LAYER_LINES 10 MENU_LINES 1` | [C177] |
| RUN_RC | `RUN_RC 0` | [C178] |
| 拒开例子 | `/mnt/evo/thsxw/womd_eval/formal_v1/converted/__probe__` | [C179] |
| 拒开例子 | `/mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/__probe_sibling__` | [C179] |
| 拒开例子 | `/mnt/evo/thsxw/cl1137_reader_real_inputs/__probe_sibling__` | [C179] |
| 拒开例子 | `/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/__probe__` | [C179] |
| 拒开例子 | `/mnt/evo/thsxw/womd_eval/__probe_truth_not_named__` | [C179] |
| 拒开例子 | `/home/thsxw/womd_recv_v1/densetnt/__probe__` | [C179] |
| 拒开例子 | `/home/thsxw/womd_recv_v1/densetnt_b_cl1308/__probe__` | [C179] |
| 拒开例子 | `/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/journal/__probe__` | [C179] |
| 拒开例子 | `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/__probe__` | [C179] |


## 五 守卫与打开的文件

- 守卫记下打开 75 个文件；带真值字样的、journal 的、流的路径各 0 个 [C174]。
- formal_v1 下打开 4 个，converted 下 0 个 [C175]，详见零节第 2 条。两个速度输入都打开了 [C176]。
- 拒开例子 9 个，全被拒，路径见表 B3-5 [C179]。

## 六 更正第二批的一处出处

- 第二批第二节第 2 项引了 cl298_core 第 219 行和第 168 行，出处是本机那份 DenseTNT 副本（86a21dc8…）[C241][C242][C245]。当时写了“与 AutoBot 部署的那份是否同字节，没核”。
- 现在核了：AutoBot 部署的是 a197e7db…，和本机 NDPNet 那份相同 [C243][C244]。它和 DenseTNT 副本不同，差别全在内存上限的几行（第 36、64–65 行）[C246][C261][C262]。
- 所引的两行文字两边相同，在 a197e7db 里是第 218、167 行 [C247][C206]。第二批的结论不变，原文件不改。

## 七 没做的与要问的

1. 第 4 件第 3 项代表曲线：要读流里的 Top-1 轨迹，没批，没做。
2. Wayformer 条件四：要不要只读追查 prelog.json 里 cuts 的定义？若它依赖速度，就拿它当对照项，再照五条读速度；若不依赖，Wayformer 这一格就维持“停”。
3. 两格窗外候选的次序是否碰巧一致：要读两边的 id 清单，这次没读。
4. 守卫放行了 formal_v1 下 4 个文件：这一份不重跑。以后若要求严格放行一个，我把三颗 ACTION_IDENTITIES 从放行名单里去掉，改用第二批已存的结果。

## 八 接下来

第 5 件第九节第 1 步的只读核对（照第四版清单）下一份交。验收计划等主线总表（二）说设计页定稿再写 [C05]。

本轮没用工作流和多代理。

```claims
N01 | nocode | Tier 1: post-hoc description tables and a check verdict from read-only records; recomputable, older versions kept.
N02 | nocode | The remark that cuts [19.0, 21.0] lies outside the v0 decile range is an inference from magnitudes, not a check.
C01 | sha | T5\cl1329_keyan11\ORDER_TONGCHOU_B2_GATE_ANSWERS_R4_20261226.md | 6efd7aef545a2cc71afdbd47ce2a360c0df90199f4373cbe0c7dbba09f549149
C02 | sha | T5\cl_mainline_round_20261226\NOTE_TO_COORDINATOR_B2_BATCH2_GATE_TWO_ANSWERS_AND_DESIGN_R4_20261226.md | c3340fe4bf25f79d2b14db608d09002985baaedb3818c63515e77eea04877295
C03 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_B2_GATE_ANSWERS_R4_20261226.md | 14 | contains "次序：先做第 4 件乙部，含便条第五节的三小件；再做第 5 件。"
C04 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_B2_GATE_ANSWERS_R4_20261226.md | 12 | contains "守卫只放行这一个文件，formal_v1 下的 converted 和任何真值路径一律拒开，拒开要有该失败的例子。"
C05 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_B2_GATE_ANSWERS_R4_20261226.md | 15 | contains "验收计划先不要写，等主线总表（二）说设计页定稿再写。"
C06 | line | T5\cl_mainline_round_20261226\NOTE_TO_COORDINATOR_B2_BATCH2_GATE_TWO_ANSWERS_AND_DESIGN_R4_20261226.md | 30 | contains "记录里没有存层的窗数，就写“未核”并说明找过哪里。"
C07 | line | T5\cl_mainline_round_20261226\NOTE_TO_COORDINATOR_B2_BATCH2_GATE_TWO_ANSWERS_AND_DESIGN_R4_20261226.md | 36 | contains "没有可对的项，就停下报，不出表。"
C08 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_B2_GATE_ANSWERS_R4_20261226.md | 13 | contains "守不住哪一条就停在那一条报。"
C180 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C181 | sha | T5\cl1329_keyan11\b2_1226\test_b2_item4b_02.py | be83337a132022ce66102015cb79cf44476f1dee5b317363b3b7f66d9189c401
C182 | output | T5\cl1329_keyan11\b2_1226\test_b2_item4b_02_run01.txt | regex ^TEST\ PASS | exactly 33
C183 | output | T5\cl1329_keyan11\b2_1226\test_b2_item4b_02_run01.txt | regex ^ALL\ PASS | exactly 1
C184 | sha | T5\cl1329_keyan11\b2_1226\make_b3_tables_02.py | 1476a97e69032ed402ed37afcc8a4143455c3f38501e8a3416667aeb767c8fd5
C186 | line | T5\cl1329_keyan11\b2_1226\look_v0_05_call01.txt | 87 | contains "formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv"
C187 | line | T5\cl1329_keyan11\b2_1226\look_v0_05_call01.txt | 89 | contains "FILE 2031570 2026-11-18 15:21:23.945462678 +0800 2decaf62a49f8b8423cf1df393949c3eba86bec21c39a814a0d86eb8a7dff792"
C188 | line | T5\cl1329_keyan11\b2_1226\look_v0_05_call01.txt | 73 | contains "93:        hist = IN.load_table_csv(cfg['history'], 'history features')"
C189 | line | T5\cl1329_keyan11\b2_1226\look_v0_05_call01.txt | 84 | contains "127:        common = np.array([[float(hist[w][c]) for c in ALL_NAMES[:5]] for w in final])"
C190 | line | T5\cl1329_keyan11\b2_1226\look_v0_05_call01.txt | 85 | contains "134:        dev = AD.womd_table(final, fold, common[:, 4], L, indices)"
C191 | line | T5\cl1329_keyan11\b2_1226\look_v0_06_call01.txt | 5 | contains "19:ALL_NAMES = ("
C192 | line | T5\cl1329_keyan11\b2_1226\look_v0_06_call01.txt | 3 | contains "12:COUNTS = ("
C193 | line | T5\cl1329_keyan11\b2_1226\look_v0_08_call01.txt | 90 | contains "side,predictor,cell,time,stat,value,suppressed_small_cell"
C194 | output | T5\cl1329_keyan11\b2_1226\look_v0_05_call01.txt | regex ^KEYS\ .*seed/20261006/SEED_AGGREGATES\.json\ .fast_records.:\ .N6_layers_per_exclusion_set.: | exactly 1
C195 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\s5_source_pins.json | 93 | contains "/mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl"
C196 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\s5_source_pins.json | 94 | contains "74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855"
C197 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\s5_source_pins.json | 3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36
C198 | line | T5\cl1329_keyan11\b2_1226\look_v0_08_call01.txt | 88 | contains "3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36"
C199 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 56 | contains "need(l.digest(p)==cfg[k],k)"
C200 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 211 | contains "speeds.append(m["
C201 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 217 | contains "v0=np.asarray(speeds)"
C202 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl243_core.py | 21 | contains "return np.quantile(np.asarray(v0_train, dtype=np.float64), DECILES)"
C203 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl243_core.py | 26 | contains "np.searchsorted(np.asarray(cuts), np.asarray(v0, dtype=np.float64), side='right')"
C204 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 161 | contains "allowed = {K: ~np.isin(fold, sorted(K)) for K in keys}"
C205 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 162 | contains "elig = {K: repl & allowed[K] for K in keys}"
C206 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 167 | contains "strata10 = {K: P.build_prior(E, v0, day, rec, elig[K], 'P10')['strata'] for K in keys if len(K) <= 2}"
C207 | line | T5\cl1329_keyan11\b2_1226\look_v0_07_call01.txt | 36 | contains "FEATURES=H/'k31_a.jsonl'"
C208 | line | T5\cl1329_keyan11\b2_1226\look_v0_07_call01.txt | 38 | contains "FEATURES_SHA='74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855'"
C209 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 7 | contains "out/densetnt/item4_densetnt.txt 25135 600"
C210 | output | T5\cl1329_keyan11\b2_1226\look_v0_05_call01.txt | regex ^JSON\ /home/thsxw/WF-MAIN-CL1313-a01/ | exactly 10
C211 | output | T5\cl1329_keyan11\b2_1226\look_v0_11_call01.txt | regex ^\{.all_prelabel_before_access.:true.*.cuts.:\[19\.0,21\.0\] | exactly 3
C212 | output | T5\cl1329_keyan11\b2_1226\look_v0_12_call01.txt | regex ^/home/thsxw/WF-O-CL1307-a01\.entry/.*cuts | exactly 0
C213 | output | T5\cl1329_keyan11\b2_1226\look_v0_13_call01.txt | regex ^\{.argv.:\[./mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python.,.-I.,.-B.,.-c.,.import\ sys,os,json | exactly 1
C214 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\ledger.py | 36 | contains "slots, outside = row["
C215 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\ledger.py | 39 | contains "]==slots[0] and row["
C216 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | 30 | contains "need((h['slot_ids'],h['cand_ids'])==(m['slots'],m['outside']),'physical order')"
C217 | line | T5\cl1329_keyan11\b2_1226\look_v0_10_call01.txt | 84 | contains "ids=slots+cand"
C218 | line | T5\cl1329_keyan11\b2_1226\look_v0_10_call01.txt | 91 | contains "# Native manifest is authoritative, including ruled invalid-anchor ties. No sort."
C219 | line | T5\cl1329_keyan11\b2_1226\look_v0_10_call01.txt | 133 | contains "ids[:32] == m["
C220 | line | T5\cl1329_keyan11\b2_1226\look_v0_10_call01.txt | 134 | contains "R1 original order"
C221 | line | T5\cl1329_keyan11\b2_1226\look_v0_10_call01.txt | 145 | contains "R3 roster order"
C222 | line | T5\cl1329_keyan11\b2_1226\look_v0_10_call01.txt | 206 | contains "order = sorted(range(1,32), key=lambda i: -float(np.linalg.norm(full[i,-1,:2])))"
C223 | line | T5\cl1329_keyan11\b2_1226\look_v0_10_call01.txt | 210 | contains "R3_distance_resort"
C224 | line | T5\cl1329_keyan11\b2_1226\look_v0_12_call01.txt | 13 | contains "PY wfledger/history.py 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
C225 | line | T5\cl1329_keyan11\b2_1226\look_v0_07_call01.txt | 119 | contains "Wayformer requires 32 slots with the target in slot 0"
C226 | line | T5\cl1329_keyan11\b2_1226\look_v0_07_call01.txt | 123 | contains "slot identities are not a compact occupied prefix"
C227 | line | T5\cl1329_keyan11\b2_1226\look_v0_07_call01.txt | 197 | contains "def build_window(key, native_key, vehicle_day, coverage, slot_ids, native, historical_pool):"
C228 | line | T5\cl1329_keyan11\b2_1226\look_v0_07_call01.txt | 215 | contains "candidates = tuple(sorted(set(historical_pool) - active, key=lambda x: x.encode('utf-8')))"
C229 | line | T5\cl1329_keyan11\b2_1226\look_v0_07_call01.txt | 127 | contains "candidate identities must be unique and in UTF-8 byte order"
C230 | line | T5\cl1329_keyan11\b2_1226\look_v0_07_call01.txt | 129 | contains "outside candidates require full native slots and disjoint identities"
C231 | line | T5\cl1329_keyan11\b2_1226\item4b_run01_call01.txt | 76 | contains "[ssh_log] #12672 host=10.4.42.241 rc=0"
C232 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 667 | contains "[ssh_log] #12675 host=10.4.42.241 rc=0"
C233 | sha | T5\cl1329_keyan11\b2_1226\cmp_parta_01.py | 90d3d9bb607c5175c4be2d1c19a412abd8bcb81cf11e41494d7c70bb7365b432
C234 | line | T5\cl1329_keyan11\b2_1226\cmp_parta_01_run01.txt | 1 | contains "OLD_I4_LINES 465 NEW_I4_LINES 474"
C235 | line | T5\cl1329_keyan11\b2_1226\cmp_parta_01_run01.txt | 2 | contains "OLD_LINES_MISSING_OR_CHANGED_IN_NEW 0"
C236 | line | T5\cl1329_keyan11\b2_1226\cmp_parta_01_run01.txt | 3 | contains "NEW_ONLY_LINES 9"
C237 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 222 | contains "donor = cl259_core.first_donor(cl243_core.stratum_p3(dev.v0), dev.day, dev.v0, ids, dev.repl)"
C238 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 305 | contains "sact = not f0['S_abstain']"
C239 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 395 | contains "('sact', float(srow >= 0))"
C240 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 503 | contains "a['sact'] = (a['W1'] != 0.0).astype(np.float64)"
C241 | output | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | regex ^C359\ .*cl298_core\.py\ .\ 219\ .\ contains | exactly 1
C242 | output | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | regex ^C401\ .*cl298_core\.py\ .\ 168\ .\ contains | exactly 1
C243 | line | T5\cl1329_keyan11\b2_1226\look_v0_08_call01.txt | 74 | contains "MOD cl298_core.py a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6"
C244 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C245 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 86a21dc86c56e60a3065a674b97ef1758e834a86cc1b1b23cbd851f6accc9707
C246 | sha | T5\cl1329_keyan11\b2_1226\cl298_dt_vs_ab_diff_01.txt | 7dc25ecf4bcd425973577c6344f5acfc8b53964e24bbf2f39ff277640df1598b
C247 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 218 | contains "cC.append({'lam': lam, 'alpha': alpha, 'U': agg(dev, inc, keep)['mean']})"
C248 | output | T5\cl1329_keyan11\b2_1226\look_v0_06_call01.txt | regex ^.fast_records.:\ 31736$ | exactly 3
C249 | line | T5\cl1329_keyan11\b2_1226\look_v0_06_call01.txt | 17 | contains "CL429 moving records (v0 >= 0.5 m/s; C-train ten-layer total)"
C250 | line | T5\cl1329_keyan11\b2_1226\look_v0_09_call01.txt | 20 | contains "COL3 cell P3=high"
C251 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e
C252 | line | T5\cl1329_keyan11\b2_1226\look_v0_05_call01.txt | 6 | contains "PY cl1257_main/main.py 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e"
C253 | line | T5\cl1329_keyan11\b2_1226\look_v0_08_call01.txt | 68 | contains "MOD cl243_core.py 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"
C254 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_MODULE\ NDPNet\ cl2[0-9][0-9]_core\ /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/code/tree/ | exactly 3
C255 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_MODULE\ AutoBot\ cl2[0-9][0-9]_core\ /home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/cl298/ | exactly 3
C256 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\ledger.py | 5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4
C257 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | 421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb
C258 | line | T5\cl1329_keyan11\b2_1226\look_v0_07_call01.txt | 103 | contains "    def occupancy(self):"
C259 | line | T5\cl1329_keyan11\b2_1226\look_v0_07_call01.txt | 220 | contains "if s0[field][i].tobytes() != historical_pool[name][field].tobytes():"
C260 | output | T5\cl1329_keyan11\b2_1226\cmp_parta_01_run01.txt | regex ^\ \ NEW_KIND\ I4_TERCILE\ [A-Za-z]+\ sact\ 3$ | exactly 3
C261 | output | T5\cl1329_keyan11\b2_1226\cl298_dt_vs_ab_diff_01.txt | regex ^[0-9] | exactly 2
C262 | output | T5\cl1329_keyan11\b2_1226\cl298_dt_vs_ab_diff_01.txt | regex RSS_LIMIT_GB | exactly 4
C263 | line | T5\cl1329_keyan11\b2_1226\look_v0_05_call01.txt | 8 | contains "PY cl1084_g/candidate/reader_r2.py 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e"
C264 | line | T5\cl1329_keyan11\b2_1226\look_v0_05_call01.txt | 9 | contains "PY cl1084_g/candidate/ledger.py 5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4 5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4"
C265 | line | T5\cl1329_keyan11\b2_1226\look_v0_05_call01.txt | 7 | contains "PY cl1257_main/r9_input.py 421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb f1f19dbf"
C266 | line | T5\cl1329_keyan11\b2_1226\look_v0_05_call01.txt | 5 | contains "== T1 code digests: path NDP DT"
C101 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 231 | contains "I4B_K31 windows=5858 sha256_before_and_after=74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855 field=speed seconds=16.4"
C102 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 240 | contains "I4B_AB_COLUMN ALL_NAMES[4]=v0 ALL_NAMES[:5]=ego_speed_last2,ego_path_len,N_w_div_100,L_w_div_100,v0 features.py=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/cl298/features.py line=19 sha256=3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3"
C103 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 241 | contains "I4B_AB_HIST rows=5858 sha256_before_and_after=2decaf62a49f8b8423cf1df393949c3eba86bec21c39a814a0d86eb8a7dff792 kept_column_positions=0,5"
C104 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 242 | contains "I4B_SPEED_SAME k31_speed_vs_AutoBot_v0 windows=5858 equal=5858 max_abs_diff=0.0"
C105 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 249 | contains "I4B_CHECK NDPNet 20261006 P3_counts stored=5858,1963,1439,2456 recomputed=5858,1963,1439,2456 match=yes"
C106 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 250 | contains "I4B_CHECK NDPNet 20261007 P3_counts stored=5858,1963,1439,2456 recomputed=5858,1963,1439,2456 match=yes"
C107 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 251 | contains "I4B_CHECK NDPNet 20261008 P3_counts stored=5858,1963,1439,2456 recomputed=5858,1963,1439,2456 match=yes"
C108 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 263 | contains "I4B_CHECK AutoBot 20261006 P3_counts sides=eval stored_eval=1963,1439,2456 recomputed=1963,1439,2456 match=yes"
C109 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 264 | contains "I4B_CHECK AutoBot 20261007 P3_counts sides=eval stored_eval=1963,1439,2456 recomputed=1963,1439,2456 match=yes"
C110 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 265 | contains "I4B_CHECK AutoBot 20261008 P3_counts sides=eval stored_eval=1963,1439,2456 recomputed=1963,1439,2456 match=yes"
C111 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 259 | contains "I4B_CHECK AutoBot ten_layers not_checked record_holds_no_window_count_per_layer"
C112 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 260 | contains "I4B_AB_N6LAYERS 20261006 SEED_AGGREGATES.arms.checks.N6_layers_per_exclusion_set={"max": 10, "min": 10}"
C113 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 261 | contains "I4B_AB_N6LAYERS 20261007 SEED_AGGREGATES.arms.checks.N6_layers_per_exclusion_set={"max": 10, "min": 10}"
C114 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 262 | contains "I4B_AB_N6LAYERS 20261008 SEED_AGGREGATES.arms.checks.N6_layers_per_exclusion_set={"max": 10, "min": 10}"
C115 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 267 | contains "I4B_SPEED Wayformer NA no_first_read_item_depends_on_the_speed_without_truth condition_4_stop no_speed_read"
C116 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 243 | contains "I4B_LAYERS NDPNet counts=474,519,499,540,531,575,614,663,624,819 replaceable_counts=322,331,322,313,332,322,328,325,326,326 moved_if_the_cuts_included_the_outer_fold=141"
C117 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 253 | contains "I4B_LAYERS AutoBot counts=539,543,544,570,562,576,611,578,591,744 replaceable_counts=500,492,504,488,497,498,507,488,501,497 moved_if_the_cuts_included_the_outer_fold=119"
C118 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 244 | contains "I4B_CUTS NDPNet fold=0 eligible=2617 cuts=0.0004437741387212167,0.0007684511468558462,0.004903809594992383,0.76129812250325,2.3289720194168457,4.384190661878007,6.414049979548037,9.543106839985585,13.451497421040871"
C119 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 245 | contains "I4B_CUTS NDPNet fold=1 eligible=2540 cuts=0.0004474305738290955,0.0007514344653233596,0.0018487934692231801,0.5590804780771886,2.122182882543223,4.166761393743489,6.1870757162043954,9.347350870168912,13.397628007840193"
C120 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 246 | contains "I4B_CUTS NDPNet fold=2 eligible=2612 cuts=0.0004385201474453786,0.0007464237926448979,0.0021429750694781104,0.6981287128700273,2.2254187316732326,4.283555403335022,6.291536266111592,9.327840162935107,13.43562156108039"
C121 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 247 | contains "I4B_CUTS NDPNet fold=3 eligible=2581 cuts=0.0004500535006007943,0.000768284634977907,0.00306959683066487,0.7601853046649021,2.2546689200057455,4.28214869001127,6.179656165652423,9.314433975268244,13.396847082481699"
C122 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 248 | contains "I4B_CUTS NDPNet fold=4 eligible=2638 cuts=0.00044420889747703255,0.0007631749054881944,0.0023863992312398363,0.6897446662382515,2.208529662600582,4.176862063660383,6.267028496483684,9.398499168831286,13.282372513759997"
C123 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 254 | contains "I4B_CUTS AutoBot fold=0 eligible=3994 cuts=0.00048724529565681704,0.0008386289195737736,0.02450775945764881,1.0928194634427428,2.904027444665414,4.829618548511357,6.937895098950753,9.996206051715697,13.98931520866591"
C124 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 255 | contains "I4B_CUTS AutoBot fold=1 eligible=3916 cuts=0.00047937256196909863,0.0008227304564635796,0.014410018732032251,1.043209114937986,2.808361234821289,4.7837384381112535,6.996098440094042,9.955260351558966,13.993249430036126"
C125 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 256 | contains "I4B_CUTS AutoBot fold=2 eligible=4015 cuts=0.0004804125725076905,0.0008352201233607911,0.026066467655172856,1.1325254959371296,2.891311318601658,4.8776404595893395,6.960230730295363,9.978655270129849,14.009413329226856"
C126 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 257 | contains "I4B_CUTS AutoBot fold=3 eligible=3987 cuts=0.0004828325165032652,0.0008501675263346678,0.023039460264199906,1.0941062882466215,2.9821010031409045,4.930561238878282,7.108323105663159,10.053985495616548,14.191608210971852"
C127 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 258 | contains "I4B_CUTS AutoBot fold=4 eligible=3976 cuts=0.000476637122973372,0.0008177749395312475,0.01588839274986069,1.0520979519628606,2.80881251896622,4.738041480078428,6.838722320345113,9.94500942638468,13.907766100717577"
C128 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ NDPNet\ v0\ n=474\ E=49\.46682604275683\ A95=40\.2103196157725,60\.05447070959995\ B=1\.2146297904169203\ A95=1\.0601514194790143,1\.3672037997512192\ inc:C.F0=\-0\.51866674547914\ A95=\-0\.7484043920550182,\-0\.29023571689386474\ inc:CG.F0=\-0\.1651844439842015\ A95=\-0\.36986117987664624,0\.0007444817658207443\ inc:N6.F0=0\.005253170446548578\ A95=\-0\.00322699244795397,0\.012704294529364635\ inc:M1=0\.0026663222121505515\ A95=\-0\.005156652273807746,0\.009418359376944721\ inc:S.F0=0\.9655977927310564\ A95=0\.47232988399158754,1\.457563893561624\ S\-CG.F0=1\.1307822367152578\ A95=0\.6470209311577407,1\.619970434916783$ | exactly 1
C129 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ NDPNet\ v1\ n=519\ E=59\.59169660745077\ A95=49\.19353526729881,71\.10535211554112\ B=1\.1434858141894082\ A95=0\.9784572886851669,1\.3094539520045587\ inc:C.F0=\-0\.1393961572270484\ A95=\-0\.401086494771937,0\.12826418268018686\ inc:CG.F0=0\.2345829247758895\ A95=\-0\.04432123621553558,0\.5463839108173927\ inc:N6.F0=0\.020846134505169426\ A95=0\.010888840258715657,0\.03162328823584787\ inc:M1=0\.019575516267474714\ A95=0\.010751753800561387,0\.029291375859681598\ inc:S.F0=0\.8582574373751948\ A95=0\.15370182285844264,1\.5766324338835565\ S\-CG.F0=0\.6236745125993055\ A95=0\.08470930182473235,1\.154049348386623$ | exactly 1
C130 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ NDPNet\ v2\ n=499\ E=80\.59337129182684\ A95=65\.61340058017353,96\.61653713153554\ B=1\.019979966593508\ A95=0\.842515964528693,1\.193678226407852\ inc:C.F0=\-0\.16402063683370438\ A95=\-0\.46226959554571506,0\.13164900041645913\ inc:CG.F0=\-0\.05895028034813036\ A95=\-0\.35794682954218715,0\.22803059172996976\ inc:N6.F0=0\.01796837140298673\ A95=\-0\.009807565524451741,0\.05090920058721838\ inc:M1=0\.018055500473347884\ A95=\-0\.00870598770959042,0\.05006642586767817\ inc:S.F0=1\.5142553225972795\ A95=0\.04543429499026944,2\.918039189067123\ S\-CG.F0=1\.5732056029454098\ A95=0\.3265941547044026,2\.785237897639504$ | exactly 1
C131 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ NDPNet\ v3\ n=540\ E=231\.76724680292338\ A95=208\.265884263234,256\.5448848956086\ B=1\.0278196306372889\ A95=\-0\.1798592554504004,2\.219492755584331\ inc:C.F0=0\.017280447236719287\ A95=\-0\.5990473505438,0\.603616235169547\ inc:CG.F0=\-0\.4905756237758547\ A95=\-1\.494330668926434,0\.5015134881950571\ inc:N6.F0=\-0\.1655524811404256\ A95=\-0\.7887203492956686,0\.4870281001648871\ inc:M1=\-0\.19733088407306182\ A95=\-0\.8322925304428882,0\.4795475012899992\ inc:S.F0=0\.21684574737216708\ A95=\-1\.5275499495383067,1\.98699155540127\ S\-CG.F0=0\.7074213711480215\ A95=\-0\.6773271856402217,2\.1261974660602307$ | exactly 1
C132 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ NDPNet\ v4\ n=531\ E=243\.56913984174858\ A95=222\.69039008170145,265\.17813124256026\ B=\-0\.29533481321583016\ A95=\-0\.7697934792360255,0\.18000351472391882\ inc:C.F0=0\.6990347227307957\ A95=0\.10107138247463686,1\.293950422135979\ inc:CG.F0=0\.3032560483434991\ A95=\-0\.6693396485717092,1\.267480232677815\ inc:N6.F0=0\.16193973964013125\ A95=\-0\.6069224289871088,0\.9298877886876019\ inc:M1=0\.10904086008781896\ A95=\-0\.6593731310806997,0\.8554499781055258\ inc:S.F0=0\.40085192694784044\ A95=\-0\.8620467960989142,1\.668498454083096\ S\-CG.F0=0\.0975958786043414\ A95=\-0\.8859033740962715,1\.0628246566797925$ | exactly 1
C133 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ NDPNet\ v5\ n=575\ E=326\.20760835325274\ A95=302\.1249767249883,351\.71004420473787\ B=\-0\.321992188292557\ A95=\-0\.7253487508048861,0\.07164292869762713\ inc:C.F0=0\.7379053058982342\ A95=0\.16758544390491106,1\.3092687554745743\ inc:CG.F0=0\.7376360120316043\ A95=\-0\.2306920776254133,1\.7181392441139072\ inc:N6.F0=\-0\.34294010617939275\ A95=\-1\.5598056795198918,0\.8845206146223366\ inc:M1=\-0\.22900706608497948\ A95=\-1\.4367657389308588,0\.9502004667900511\ inc:S.F0=0\.9553116580530039\ A95=\-0\.44695987192409276,2\.3849377469083857\ S\-CG.F0=0\.21767564602139933\ A95=\-1\.0794200657887711,1\.5209194327418794$ | exactly 1
C134 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ NDPNet\ v6\ n=614\ E=330\.04322965546635\ A95=304\.76674119727664,356\.332810709805\ B=\-0\.14753443543520217\ A95=\-0\.6433902023083575,0\.3396745755594721\ inc:C.F0=0\.7911336137667476\ A95=0\.16833358651571845,1\.415601359467125\ inc:CG.F0=1\.0970372217189475\ A95=\-0\.06871988255779433,2\.276646563047837\ inc:N6.F0=0\.9012690177395863\ A95=\-0\.35893850712984676,2\.1519042266915718\ inc:M1=1\.0652174833413666\ A95=\-0\.14583789792609891,2\.298777942698182\ inc:S.F0=0\.33201601324688645\ A95=\-1\.2263244519210423,1\.8797544049437414\ S\-CG.F0=\-0\.7650212084720607\ A95=\-2\.1390788206520255,0\.6312910890411806$ | exactly 1
C135 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ NDPNet\ v7\ n=663\ E=354\.7165357486794\ A95=327\.9628428732031,383\.5185083286003\ B=\-0\.9681262125557216\ A95=\-1\.4853556359746762,\-0\.4628658276099358\ inc:C.F0=0\.6803762198125938\ A95=0\.19071519536132955,1\.17506234601419\ inc:CG.F0=0\.7994405075771153\ A95=0\.05602435242394146,1\.5605814365277602\ inc:N6.F0=0\.938046199970532\ A95=\-0\.004162460378603586,1\.9623366943483185\ inc:M1=0\.8484915103755389\ A95=\-0\.083481728811877,1\.8572775493969178\ inc:S.F0=1\.426839791206862\ A95=0\.09674437844160891,2\.7568889347413785\ S\-CG.F0=0\.6273992836297464\ A95=\-0\.5309009234930148,1\.7856891834614395$ | exactly 1
C136 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ NDPNet\ v8\ n=624\ E=329\.31974728166585\ A95=306\.14989524217907,354\.0516003705938\ B=\-0\.4522017375516475\ A95=\-1\.267780853039499,0\.36508027229204115\ inc:C.F0=\-0\.0020228050586603022\ A95=\-0\.5126854529368332,0\.4817156065358302\ inc:CG.F0=\-0\.36134511506603667\ A95=\-1\.370022315663104,0\.4585635025204904\ inc:N6.F0=\-0\.7143639033300966\ A95=\-1\.7071198449105331,0\.12046524932877326\ inc:M1=\-0\.6721477914355914\ A95=\-1\.650239988749502,0\.14186202534773948\ inc:S.F0=\-0\.589126289058442\ A95=\-2\.03193469931495,0\.7553136786665144\ S\-CG.F0=\-0\.22778117399240536\ A95=\-1\.3079278517409412,0\.8209934620059929$ | exactly 1
C137 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ NDPNet\ v9\ n=819\ E=322\.3331730276493\ A95=302\.2755913252792,343\.4106634083284\ B=\-1\.5388068151145666\ A95=\-2\.654408913857839,\-0\.3987659097318926\ inc:C.F0=0\.3761385388092039\ A95=\-0\.004515376582497427,0\.7671961677309082\ inc:CG.F0=0\.5844479579052704\ A95=0\.02268810463591418,1\.1740736402575722\ inc:N6.F0=\-0\.0040260986019483875\ A95=\-0\.8044930963895863,0\.8582529813546841\ inc:M1=0\.08433412356058162\ A95=\-0\.6878300955877793,0\.9219213884113215\ inc:S.F0=0\.21288532226945933\ A95=\-0\.9876303404933153,1\.450781622822601\ S\-CG.F0=\-0\.37156263563581093\ A95=\-1\.386436348284825,0\.5958250830768466$ | exactly 1
C138 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ AutoBot\ v0\ n=539\ E=29\.533030525796736\ A95=20\.500436968521132,39\.86277448070404\ B=0\.5137776826475784\ A95=0\.48102822560284064,0\.5453687574979625\ inc:C.F0=\-32\.8640576985489\ A95=\-35\.517354389026046,\-30\.226177657921557\ inc:CG.F0=\-10\.14181621452166\ A95=\-13\.05334529580123,\-7\.444926474824138\ inc:N6.F0=\-0\.06829072801668364\ A95=\-0\.08285441923068348,\-0\.05404071011076842\ inc:M1=\-0\.0636904278003716\ A95=\-0\.07752367168736747,\-0\.05029070090380424\ inc:S.F0=\-1\.2644013352455452\ A95=\-2\.6484183700659356,\-0\.03334554447712644\ S\-CG.F0=8\.877414879276113\ A95=6\.08066776169678,11\.847038203944061$ | exactly 1
C139 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ AutoBot\ v1\ n=543\ E=35\.89944003976499\ A95=24\.526874708827492,49\.19751547585106\ B=0\.5231898210537539\ A95=0\.48923797226976806,0\.5567448806898397\ inc:C.F0=\-30\.751018179053847\ A95=\-33\.51787388540946,\-28\.039890266324207\ inc:CG.F0=\-8\.062491455753063\ A95=\-10\.911143713801687,\-5\.396006421209911\ inc:N6.F0=\-0\.05727899637857285\ A95=\-0\.072105917635113,\-0\.042377598668392136\ inc:M1=\-0\.0540067452238531\ A95=\-0\.06831655464061878,\-0\.039698744344852634\ inc:S.F0=\-1\.4882569199987306\ A95=\-3\.2318908597499663,0\.18067128256526324\ S\-CG.F0=6\.574234535754332\ A95=3\.6618408985870903,9\.594317973401896$ | exactly 1
C140 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ AutoBot\ v2\ n=544\ E=88\.55937632867581\ A95=66\.99806627320082,111\.76935920036115\ B=0\.3908927618662586\ A95=0\.3491053558565612,0\.4323127505044831\ inc:C.F0=\-27\.861189797207096\ A95=\-31\.174256191885135,\-24\.65662803849311\ inc:CG.F0=\-10\.019850429220643\ A95=\-13\.456312868175237,\-6\.8894228180976125\ inc:N6.F0=\-0\.10037262377902895\ A95=\-0\.12670836635977042,\-0\.07456147234637475\ inc:M1=\-0\.09711609171377131\ A95=\-0\.12336581658691667,\-0\.07171196879348839\ inc:S.F0=\-0\.5890087159426197\ A95=\-2\.4191732468041987,1\.2798971573886928\ S\-CG.F0=9\.430841713278022\ A95=6\.212725880018348,12\.947769509478917$ | exactly 1
C141 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ AutoBot\ v3\ n=570\ E=456\.6647069859571\ A95=410\.42973504473593,503\.8116770138753\ B=4\.716576042278471\ A95=1\.5880311440544759,7\.817361764764501\ inc:C.F0=29\.50612568943533\ A95=20\.78048901928424,38\.23460762110527\ inc:CG.F0=34\.238340925483016\ A95=21\.654676823988428,46\.73099083193476\ inc:N6.F0=19\.071669588661084\ A95=12\.918051500167783,25\.228704974007687\ inc:M1=19\.957051543481388\ A95=13\.779211111638098,26\.13632222309387\ inc:S.F0=25\.541608637602863\ A95=16\.991262839480957,34\.0538286355041\ S\-CG.F0=\-8\.696732287880147\ A95=\-18\.874612902216146,1\.909130525900316$ | exactly 1
C142 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ AutoBot\ v4\ n=562\ E=443\.91431087254483\ A95=411\.5671678987975,477\.56419993747556\ B=1\.631292320832794\ A95=0\.6099560830707,2\.6612372450087434\ inc:C.F0=30\.383880848649373\ A95=22\.040804393939016,38\.66455077666685\ inc:CG.F0=25\.549994557367366\ A95=14\.052408638652372,37\.05829075727127\ inc:N6.F0=22\.876802302057094\ A95=13\.692899528637849,31\.885302894235902\ inc:M1=23\.853320245337905\ A95=14\.670052751573886,32\.84755902632624\ inc:S.F0=18\.496634255489536\ A95=9\.744266020357577,27\.308435933800787\ S\-CG.F0=\-7\.053360301877826\ A95=\-16\.112258737809732,1\.8866267478281433$ | exactly 1
C143 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ AutoBot\ v5\ n=576\ E=504\.30910253348844\ A95=469\.48021825388076,540\.9128817109621\ B=3\.025567769609438\ A95=0\.6244979428811076,5\.433560171789373\ inc:C.F0=12\.105243179717938\ A95=6\.6059067778981655,17\.87673319004508\ inc:CG.F0=7\.7773435952001755\ A95=0\.1415283766720224,16\.410819595413823\ inc:N6.F0=1\.6458149388089591\ A95=\-6\.185101796592441,9\.364802063132595\ inc:M1=2\.7241631868731844\ A95=\-4\.899469613269968,10\.329077099610913\ inc:S.F0=6\.946904654918119\ A95=0\.061412490154313715,13\.764934239199732\ S\-CG.F0=\-0\.8304389402820563\ A95=\-8\.733287055300845,6\.246707474303871$ | exactly 1
C144 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ AutoBot\ v6\ n=611\ E=494\.6045506933283\ A95=458\.8606237014612,532\.3887268155312\ B=2\.439982059680359\ A95=1\.2848248531886493,3\.599314838990984\ inc:C.F0=19\.14545400281034\ A95=13\.759504470934246,24\.76903050216203\ inc:CG.F0=17\.19757119159927\ A95=9\.694565552214893,25\.313818488373524\ inc:N6.F0=12\.767570184547631\ A95=5\.735071296522777,19\.913220635131868\ inc:M1=13\.583926841936261\ A95=6\.674661593080809,20\.51467431366613\ inc:S.F0=9\.302706526569292\ A95=2\.9659709745236724,15\.472161546232536\ S\-CG.F0=\-7\.894864665029976\ A95=\-15\.260909413484264,\-1\.0204931755947344$ | exactly 1
C145 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ AutoBot\ v7\ n=578\ E=503\.24666341565637\ A95=469\.996636123069,537\.8878439641268\ B=6\.193358614953241\ A95=0\.3436669649467427,12\.032169698136633\ inc:C.F0=18\.288357478763864\ A95=13\.321321134786823,23\.426502708788668\ inc:CG.F0=10\.398264621313013\ A95=\-9\.880963405880552,24\.13521373611608\ inc:N6.F0=17\.13795970756381\ A95=8\.602131847646048,25\.92066553785228\ inc:M1=18\.223652260733605\ A95=9\.767862575150515,26\.869827026270425\ inc:S.F0=18\.708436090875686\ A95=11\.552316478061474,25\.85215739164922\ S\-CG.F0=8\.310171469562677\ A95=\-5\.285185003627658,28\.955655398328197$ | exactly 1
C146 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ AutoBot\ v8\ n=591\ E=553\.4473427403394\ A95=517\.9332064329994,590\.6795441661013\ B=19\.012004896743576\ A95=9\.425702538354983,28\.47428061161774\ inc:C.F0=31\.172792744635508\ A95=25\.647237593430177,36\.66867346952764\ inc:CG.F0=32\.51089573008556\ A95=23\.95726363750965,40\.64895581623009\ inc:N6.F0=43\.304916061303096\ A95=33\.635107779070594,52\.57412255655453\ inc:M1=43\.44562404141058\ A95=33\.80806856508476,52\.689628842602836\ inc:S.F0=45\.1442917980161\ A95=34\.678925087588105,55\.464166410465786\ S\-CG.F0=12\.633396067930544\ A95=3\.8727676649703806,21\.575845729288158$ | exactly 1
C147 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^I4B_LAYER\ AutoBot\ v9\ n=744\ E=558\.7967088672556\ A95=524\.3172393582043,594\.0763343213569\ B=21\.315410798326337\ A95=18\.067680692547988,24\.728797136862536\ inc:C.F0=26\.655086038256247\ A95=21\.197059915962157,32\.054799318430845\ inc:CG.F0=33\.61478872905776\ A95=25\.537467955362345,41\.62870131328559\ inc:N6.F0=30\.102301604038907\ A95=20\.318871540185956,39\.76572215939795\ inc:M1=30\.311823373517562\ A95=20\.626982452686278,39\.95666088387722\ inc:S.F0=36\.29882146925109\ A95=28\.372346763077793,44\.60637464665274\ S\-CG.F0=2\.6840327401933175\ A95=\-3\.0839411703931146,8\.850174724147433$ | exactly 1
C148 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 252 | contains "I4B_MENU NDPNet replaceable=3247 with_donor=3247 without_donor=0 own_actions_mean=922.8395441946412 donor_actions_mean=923.7847243609485 windows_with_different_counts=3200 donor_replaceable=yes"
C149 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 266 | contains "I4B_MENU AutoBot NA donor_needs_the_deployed_window_table_day_index_not_rebuilt"
C150 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 324 | contains "I4B_FALLBACK_PAIR NDPNet all corr=N6 comb_minus_S=-0.09898443962515853 A95=-0.3667394790442906,0.17374206007477683 comb_minus_corr=0.4040313876741823 A95=0.11450045634216521,0.6929924364137137"
C151 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 378 | contains "I4B_FALLBACK_PAIR NDPNet own corr=N6 comb_minus_S=-0.17858048885869376 A95=-0.6616640429563847,0.31360702333145224 comb_minus_corr=0.7289238894349738 A95=0.2061516971834779,1.2513682079703814"
C152 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 449 | contains "I4B_FALLBACK_PAIR AutoBot all corr=N6 comb_minus_S=1.4101905460482222 A95=-0.32363214116798344,3.0848782957204017 comb_minus_corr=2.6188080473951625 A95=1.9080559301774376,3.336681473151811"
C153 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 450 | contains "I4B_FALLBACK_PAIR AutoBot all corr=strong comb_minus_S=2.217039677919463 A95=0.4096365292664732,3.940094391989551 comb_minus_corr=2.8597517506746555 A95=2.1041540029006525,3.6225653281138923 combN6_minus_combstrong=-0.8068491318712409 A95=-1.6367291329332923,0.050354881323531324"
C154 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 506 | contains "I4B_FALLBACK_PAIR AutoBot own corr=N6 comb_minus_S=1.6614835516392772 A95=-0.3815044886403208,3.6353582964683153 comb_minus_corr=3.085474163644582 A95=2.2466602112414633,3.926775279270066"
C155 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 507 | contains "I4B_FALLBACK_PAIR AutoBot own corr=strong comb_minus_S=2.612111511112674 A95=0.4820931124455,4.639347730146541 comb_minus_corr=3.3693535308632607 A95=2.4797095748943545,4.266607756706646 combN6_minus_combstrong=-0.9506279594733967 A95=-1.9308711589820848,0.05954560742487741"
C156 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 577 | contains "I4B_FALLBACK_PAIR Wayformer all corr=N6 comb_minus_S=-1.280319194459302 A95=-1.8791501740692806,-0.6969552705327713 comb_minus_corr=0.16476169213866979 A95=-0.024742920419695266,0.3529872301823052"
C157 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 624 | contains "I4B_FALLBACK_PAIR Wayformer own corr=N6 comb_minus_S=-2.309858281842498 A95=-3.3918940549748333,-1.2588848051926969 comb_minus_corr=0.29725099862898907 A95=-0.04445267676170538,0.6367864123154487"
C158 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 383 | contains "I4_TERCILE NDPNet 0 cuts=403.0,1023.0 n=1133 nR_min=31.0 nR_max=403.0 sact=0.40806119446896144 A95=0.3921739932532153,0.42390061004569723"
C159 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 388 | contains "I4_TERCILE NDPNet 1 cuts=403.0,1023.0 n=1071 nR_min=434.0 nR_max=1023.0 sact=0.4248366013071895 A95=0.4080347646988633,0.44168202817714775"
C160 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 393 | contains "I4_TERCILE NDPNet 2 cuts=403.0,1023.0 n=1043 nR_min=1054.0 nR_max=7409.0 sact=0.4784276126558005 A95=0.4617484975404383,0.49530294008951664"
C161 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 520 | contains "I4_TERCILE AutoBot 0 cuts=238.0,518.0 n=1725 nR_min=14.0 nR_max=238.0 sact=0.7884057971014493 A95=0.7713953484183521,0.8050535371729964"
C162 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 525 | contains "I4_TERCILE AutoBot 1 cuts=238.0,518.0 n=1600 nR_min=252.0 nR_max=518.0 sact=0.7354166666666666 A95=0.7164916067961458,0.7543756418808033"
C163 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 530 | contains "I4_TERCILE AutoBot 2 cuts=238.0,518.0 n=1647 nR_min=532.0 nR_max=3584.0 sact=0.7824327059299736 A95=0.765007092773957,0.7997967634121629"
C164 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 629 | contains "I4_TERCILE Wayformer 0 cuts=403.0,1023.0 n=1133 nR_min=31.0 nR_max=403.0 sact=0.3174463077375698 A95=0.29888871260199457,0.3362169020906044"
C165 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 634 | contains "I4_TERCILE Wayformer 1 cuts=403.0,1023.0 n=1071 nR_min=434.0 nR_max=1023.0 sact=0.35480859010270777 A95=0.33483751121716104,0.37488869570705974"
C166 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 639 | contains "I4_TERCILE Wayformer 2 cuts=403.0,1023.0 n=1043 nR_min=1054.0 nR_max=7409.0 sact=0.3857462448066475 A95=0.36507897565306796,0.40693904020752264"
C167 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 268 | contains "I4B_AB_OTHER_VS_TERCILE other=1725 ter0=1725 both=1725 same_set=yes ter1=1600 both=0 same_set=no ter2=1647 both=0 same_set=no"
C168 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 269 | contains "I4B_AB_STORE_KEYS min_ade,offsets,pw_ade,top1_ade,top1_mode,window_ids_json"
C169 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 10 | contains "PROGRAM b2_item4b_01.py b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683 numpy 2.2.6 python 3.10.22"
C170 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 29 | contains "SELFTEST 18/18 PASS"
C171 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 270 | contains "DRAWS columns=732 seconds=7.8"
C172 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 660 | contains "DT_FILE item4_densetnt.txt bytes 25135 sha256 ec28632971349df91d711387ed72fa359adad21f7a04995b0b7454ca8103f3e3"
C173 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 661 | contains "DONE seconds 80.5"
C174 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 662 | contains "OPEN_CHECK opened=75 truth_word_paths=0 journal_paths=0 stream_paths=0"
C175 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 663 | contains "OPEN_FORMAL_V1 n=4 converted=0 /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007/ACTION_IDENTITIES.jsonl /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008/ACTION_IDENTITIES.jsonl"
C176 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 664 | contains "OPEN_SPEED_INPUTS k31_a=True ab_history=True"
C177 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 8 | contains "DT_CHECK_LINES 3 MATCH_YES 3 MATCH_NO 0 STOP 0 LAYER_LINES 10 MENU_LINES 1"
C178 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 2 | contains "RUN_RC 0"
C179 | output | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | regex ^PROBE refused / | exactly 9
```
