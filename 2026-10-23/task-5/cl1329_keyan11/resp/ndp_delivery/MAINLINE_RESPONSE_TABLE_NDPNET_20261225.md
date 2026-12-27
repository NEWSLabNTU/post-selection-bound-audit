# 给主线总表（二）（经统筹）：NDPNet WOMD 模型响应表（无标签，三颗）

Tier 1 - 若这里算错，一张无标签的描述表要在 241 上重算；不碰标签，不占首读 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-25 11:22，台北时间。依据是统筹 12-25 的两件事之第二件 [C01]，科学内容照主线总表（二）的说明 c1c9e9c7 [C02]，NDPNet 这一格按说明第三、四节出数 [C03]。统筹要的路径行：`T5\cl1329_keyan11\resp\ndp_delivery\MAINLINE_RESPONSE_TABLE_NDPNET_20261225.md`。逐窗表留在 241，不外发 [C04]。

## 一、新的结果（无标签描述表，不是登记结果）

先说要点，数都在第五节的表里，每行带出处 [N02]：

1. **窗与动作。** 三颗都是 5,858 个窗、3,247 个可替换窗，与合同第 25 行相同 [C05][C101][C102][C103]。每颗删除动作 148,468 个、替换动作 2,996,460 个 [C101][C102][C103]。可替换窗的出槽数 n 全是 31 [C104][C105][C106]。
2. **相同（逐位）。** Top-1 与 S0 相同的替换动作，三颗分别是 1、2、2 个 [C107][C111][C115]。Top-1 与同出槽“只删不换”相同的替换动作分别是 166、712、455 个，在 87、222、191 个窗里，占可替换窗 2.67%–6.84% [C108][C112][C116]。整份存储输出（六条轨迹和分数）相同的，两种都是 0 [C109][C110][C113][C114][C117][C118]。
3. **有效候选数。** 每窗有效候选数与名义候选数之比，中位数三颗都是 1，最小值在 0.901–0.968 之间 [C119][C120][C121]。“有效候选数不超过出槽数”的窗三颗都是 106 个，这 106 个全是 L=1 的窗 [C125][C126][C127][C128][C129][C130]。L=1 时名义候选数就等于出槽数，所以这一项在 NDPNet 上不带信息，是结构造成的 [N03]。
4. **看不出的换入对象。** 三颗都是 96,660 个换入对象里 0 个 [C131][C132][C133]。
5. **输出位移。** 删除动作的位移中位数 1.81–2.20 毫米，替换动作 2.44–3.13 毫米 [C134][C135][C136][C137][C138][C139]。小于 1 毫米的，删除占 35.6%–40.1%，替换占 26.9%–32.7%；小于 10 毫米的替换占 74.9%–78.8% [C140][C141][C142][C143][C144][C145]。逐位为 0 的很少，见表 [C140][C141]。
6. **每窗最大位移。** 两者合起来、全部窗上的均值在 200.4–204.6 毫米之间 [C150][C156][C162]。
7. **三颗之间。** 至少一颗有重复组的窗 299 个，其中三颗的重复组完全一样的 0 个 [C165]。把 S0、删除、替换一起按相同输出分组，三颗分组一致的窗 5,391 个、不一致的 467 个 [C164]。每窗最大位移的两两秩相关，全部窗上 0.669–0.675，可替换窗上 0.673–0.687 [C166][C167][C168][C169][C170][C171]。
8. **另核的结构计数。** 有“Top-1 与只删不换相同”的窗和有重复组的窗大半重合，三颗合并是 361 个与 299 个，两样都有的 207 个 [C175]。

## 二、我的读法（执行方意见，判读归主线总表（二））

- 在 NDPNet 上，“替换不改变输出”按逐位相同算几乎不发生；有效候选数按逐位算基本等于名义候选数 [C119][C120][C121][N04]。
- 但很多替换动作的改变很小：约四分之一到三分之一的替换动作位移不到 1 毫米 [C141][C143][C145]。逐位相同会低估“近乎相同”。分档要不要设容差、设多少，由您在看过这几张表之后定，说明第 45 行已这样安排 [C06][N04]。
- 重复组三颗互不相同 [C165]。这张表本身说不出 CL176 那一处正向并列是不是来自重复组，因为并列要看真值增益 [N04]。补做合并里的事后检查会对每个并列窗记下并列格是否落在同一个无标签重复组里，代码在 `t1_iso.py` 第 351 行 [C07]；结果随补做合并的报告交 [N05]。

## 三、怎么算的

**代码。** 计算那一段单独成一个文件 `T5\cl1329_keyan11\resp\response_core.py`，摘要 536c2e4f [C08]；它不开任何文件，各模型只换读账本的那一层 [C09]。NDPNet 的读账本层是 `T5\cl1329_keyan11\resp\resp_ndp.py`，摘要 f3e82e0c [C10]。241 上跑的两个文件的摘要与这两份相同，账本读取用 T1 已绑定的 `r9_input.py` 421a4f0a，numpy 2.2.6 [C11]。MTR 会话用同一段时请按这个摘要核 [N05]。

**Top-1 怎么取。** 账本每行存 `top`，读入时核过它等于分数的第一个最大值 [C12]；表里的 Top-1 取 `xy[top]` [C13]；J 打分取的也是同一条 [C14][C15]。

**动作。** 每窗传入 S0、每个删除、每个替换，用账本自己的动作键 [C16]。NDPNet 自带的出槽自控动作 O(i) 不在说明第二节的三种里，没有传入，每颗 148,468 个 [C17][C101]。

**说明第五节的五条性质：**

1. **不碰标签。** 读账本前先装了打开文件的钩子；两条探针（标签根下的路径、T1 受限目录下的路径）都被拒 [C18][C19]。实际打开的文件共 10 个：三颗账本、三份清单、到货记录，和三件无标签窗名单 [C20]；没有一件在标签根下 [C21]。
2. **逐位相同。** 自检里一对逐位相同的替换计入，一对差一个最低位的不计入 [C22]；把这条自检故意改坏，它报 FAIL [C23]。
3. **位移。** S0 对自己不是 0 就停 [C24]；每 100 个窗抽一个，用另写的纯 Python 重算，三颗各 59 个窗逐值相同 [C25][C26][C27]。
4. **动作对得上。** 动作键必须正好是一份 S0、n 个删除、n×L 个替换，否则停下不跳过 [C28]；自检里缺一个替换、重复一个键、出槽号错都被拒 [C29]。这次三颗全部窗都过了，退出码 0 [C30]。
5. **同一段代码，记下摘要和读了哪些文件。** 见上面的代码段和第 1 条 [C11][C20]。

## 四、起止与资源（实测）

- **响应表：** 241，10:55:22 起，11:13:58 读完，退出码 0，记录 #11517 [C31][C32][C30][C33]。用我那组固定核里的第 8 号核，一核，没动 MTR 的进程 [C34]。三颗各 331.1、398.8、356.1 秒，常驻内存最高 542,648 KiB [C35][C36][C37]。
- **结构计数：** 11:15:14，记录 #11518，只读这三张逐窗表并出个数 [C38][C39]。
- **账本一行（开工要报的）：** NDPNet 每颗一个 `/home/thsxw/womd_recv_v1/ndpnet/ndpnet_<颗>.bin`，9,676,711,982 字节 [C40]；定长行，每行 2,933 字节，3,299,254 行，字段是序号、top、六条 30 帧轨迹和六个分数 [C41][C42]。连带每窗计算，读一颗 331–399 秒 [C35][C36][C37]。

## 五、表

### 1. 窗数与动作数

| 颗 | 窗 | 可替换窗 | 删除动作 | 替换动作 | 未传入的 O 动作 | 没有删除动作的窗 | 依据 |
|---|---|---|---|---|---|---|---|
| 20261006 | 5,858 | 3,247 | 148,468 | 2,996,460 | 148,468 | 0 | [C101] |
| 20261007 | 5,858 | 3,247 | 148,468 | 2,996,460 | 148,468 | 0 | [C102] |
| 20261008 | 5,858 | 3,247 | 148,468 | 2,996,460 | 148,468 | 0 | [C103] |

| 颗 | 按换入数 L 分窗 | 可替换窗的出槽数 n | 依据 |
|---|---|---|---|
| 20261006 | L=0：2,611，L=1：106，L≥2：3,141 | 全部 3,247 个窗 n=31 | [C104] |
| 20261007 | L=0：2,611，L=1：106，L≥2：3,141 | 全部 3,247 个窗 n=31 | [C105] |
| 20261008 | L=0：2,611，L=1：106，L≥2：3,141 | 全部 3,247 个窗 n=31 | [C106] |

### 2. 第 1 条：三种“相同”（逐位）

| 颗 | 种类 | 动作数 | 占替换动作 | 含它的窗 | 占可替换窗 | 依据 |
|---|---|---|---|---|---|---|
| 20261006 | Top-1 与 S0 相同 | 1 | 3.337e-05% | 1 | 0.0308% | [C107] |
| 20261006 | Top-1 与同出槽只删不换相同 | 166 | 0.00554% | 87 | 2.679% | [C108] |
| 20261006 | 整份存储输出与 S0 相同 | 0 | 0 | 0 | 0 | [C109] |
| 20261006 | 整份存储输出与同出槽只删不换相同 | 0 | 0 | 0 | 0 | [C110] |
| 20261007 | Top-1 与 S0 相同 | 2 | 6.675e-05% | 2 | 0.0616% | [C111] |
| 20261007 | Top-1 与同出槽只删不换相同 | 712 | 0.02376% | 222 | 6.837% | [C112] |
| 20261007 | 整份存储输出与 S0 相同 | 0 | 0 | 0 | 0 | [C113] |
| 20261007 | 整份存储输出与同出槽只删不换相同 | 0 | 0 | 0 | 0 | [C114] |
| 20261008 | Top-1 与 S0 相同 | 2 | 6.675e-05% | 2 | 0.0616% | [C115] |
| 20261008 | Top-1 与同出槽只删不换相同 | 455 | 0.01518% | 191 | 5.882% | [C116] |
| 20261008 | 整份存储输出与 S0 相同 | 0 | 0 | 0 | 0 | [C117] |
| 20261008 | 整份存储输出与同出槽只删不换相同 | 0 | 0 | 0 | 0 | [C118] |

### 3. 第 2 条：有效候选数

每窗有效候选数 ÷ 名义候选数（n×L）的分布：

| 颗 | 最小 | 1% | 5% | 25% | 50% | 75% | 95% | 99% | 最大 | 依据 |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261006 | 0.9677 | 0.9978 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | [C119] |
| 20261007 | 0.9179 | 0.9892 | 0.9991 | 1 | 1 | 1 | 1 | 1 | 1 | [C120] |
| 20261008 | 0.901 | 0.9934 | 0.9996 | 1 | 1 | 1 | 1 | 1 | 1 | [C121] |

每个出槽下 L 个候选给出的互不相同轨迹数 ÷ L 的分布（所有可替换窗的所有出槽合在一起）：

| 颗 | 最小 | 1% | 5% | 25% | 50% | 75% | 95% | 99% | 最大 | 依据 |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261006 | 0.8571 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | [C122] |
| 20261007 | 0.7273 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | [C123] |
| 20261008 | 0.75 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | [C124] |

| 颗 | 有效候选数 ≤ 出槽数的窗 | 占可替换窗 | 这些窗按 L 分 | 依据 |
|---|---|---|---|---|
| 20261006 | 106 | 3.265% | L=1: 106 | [C125][C126] |
| 20261007 | 106 | 3.265% | L=1: 106 | [C127][C128] |
| 20261008 | 106 | 3.265% | L=1: 106 | [C129][C130] |

### 4. 第 3 条：看不出的换入对象

| 颗 | 换入对象（可替换窗的 L 之和） | 看不出的 | 占比 | 含看不出对象的窗 | 每窗占比的分位（最小…最大） | 依据 |
|---|---|---|---|---|---|---|
| 20261006 | 96,660 | 0 | 0 | 0 | 0, 0, 0, 0, 0, 0, 0, 0, 0 | [C131] |
| 20261007 | 96,660 | 0 | 0 | 0 | 0, 0, 0, 0, 0, 0, 0, 0, 0 | [C132] |
| 20261008 | 96,660 | 0 | 0 | 0 | 0, 0, 0, 0, 0, 0, 0, 0, 0 | [C133] |

### 5. 第 4 条：输出位移（毫米，Top-1 对 S0 的 Top-1，30 帧平均欧氏距离 ×1000）

| 颗 | 动作 | 动作数 | 最小 | 1% | 5% | 25% | 50% | 75% | 95% | 99% | 最大 | 依据 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20261006 | 删除 | 148,468 | 0 | 0.000143 | 0.01615 | 0.3988 | 2.086 | 7.899 | 75.62 | 310.8 | 2692 | [C134] |
| 20261006 | 替换 | 2,996,460 | 0 | 0.02135 | 0.08209 | 0.8796 | 3.122 | 10.01 | 75.38 | 267.8 | 2708 | [C135] |
| 20261007 | 删除 | 148,468 | 0 | 0.0001332 | 0.01116 | 0.2457 | 1.81 | 7.091 | 71.96 | 314.9 | 3356 | [C136] |
| 20261007 | 替换 | 2,996,460 | 0 | 0.0117 | 0.04107 | 0.5681 | 2.449 | 7.955 | 69.37 | 282.4 | 2166 | [C137] |
| 20261008 | 删除 | 148,468 | 0 | 0.0001324 | 0.01572 | 0.4192 | 2.194 | 8.061 | 77.05 | 307.3 | 2431 | [C138] |
| 20261008 | 替换 | 2,996,460 | 0 | 0.01912 | 0.08009 | 0.8547 | 2.945 | 9.075 | 69.66 | 282 | 2375 | [C139] |

| 颗 | 动作 | =0 | <1 | <10 | <100 | <1000 | 依据 |
|---|---|---|---|---|---|---|---|
| 20261006 | 删除 | 0.002021% | 36.51% | 78.51% | 96.12% | 99.91% | [C140] |
| 20261006 | 替换 | 3.337e-05% | 26.95% | 74.98% | 96.21% | 99.91% | [C141] |
| 20261007 | 删除 | 0.003368% | 40.07% | 79.9% | 96.2% | 99.89% | [C142] |
| 20261007 | 替换 | 6.675e-05% | 32.66% | 78.77% | 96.26% | 99.94% | [C143] |
| 20261008 | 删除 | 0.003368% | 35.64% | 78.28% | 96.05% | 99.93% | [C144] |
| 20261008 | 替换 | 6.675e-05% | 27.46% | 76.75% | 96.42% | 99.95% | [C145] |

### 6. 第 5 条：每窗最大位移（毫米）

“替换”一行在全部窗上只有可替换窗有值，所以两种范围的数相同。

| 颗 | 取最大的对象 | 范围 | 窗 | 均值 | 最小 | 1% | 5% | 25% | 50% | 75% | 95% | 99% | 最大 | 依据 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20261006 | 删除 | 全部窗 | 5,858 | 187.7 | 0.2729 | 0.8197 | 2.513 | 43.95 | 104.2 | 235 | 675.4 | 1166 | 2692 | [C146] |
| 20261006 | 删除 | 可替换窗 | 3,247 | 172.4 | 0.2729 | 0.8209 | 2.464 | 40.66 | 95.1 | 215.9 | 613.2 | 1106 | 2692 | [C147] |
| 20261006 | 替换 | 全部窗 | 3,247 | 202.8 | 0.4833 | 1.139 | 2.986 | 54.15 | 121.3 | 259.9 | 692.3 | 1206 | 2708 | [C148] |
| 20261006 | 替换 | 可替换窗 | 3,247 | 202.8 | 0.4833 | 1.139 | 2.986 | 54.15 | 121.3 | 259.9 | 692.3 | 1206 | 2708 | [C149] |
| 20261006 | 两者合起来 | 全部窗 | 5,858 | 204.6 | 0.2992 | 0.95 | 2.879 | 52.05 | 119.7 | 260.7 | 706.4 | 1200 | 2708 | [C150] |
| 20261006 | 两者合起来 | 可替换窗 | 3,247 | 202.8 | 0.4833 | 1.139 | 2.986 | 54.15 | 121.3 | 259.9 | 692.3 | 1206 | 2708 | [C151] |
| 20261007 | 删除 | 全部窗 | 5,858 | 184.4 | 0.1835 | 0.4311 | 0.8923 | 37.57 | 98.02 | 238.6 | 639.6 | 1224 | 3356 | [C152] |
| 20261007 | 删除 | 可替换窗 | 3,247 | 169.8 | 0.2183 | 0.3908 | 0.7572 | 28.97 | 87.41 | 223 | 601.6 | 1154 | 2156 | [C153] |
| 20261007 | 替换 | 全部窗 | 3,247 | 198.8 | 0.2617 | 0.5178 | 1.013 | 41.93 | 112 | 261.6 | 683.1 | 1285 | 2166 | [C154] |
| 20261007 | 替换 | 可替换窗 | 3,247 | 198.8 | 0.2617 | 0.5178 | 1.013 | 41.93 | 112 | 261.6 | 683.1 | 1285 | 2166 | [C155] |
| 20261007 | 两者合起来 | 全部窗 | 5,858 | 200.4 | 0.1835 | 0.5215 | 1.085 | 44.68 | 111.3 | 257.8 | 687.5 | 1307 | 3356 | [C156] |
| 20261007 | 两者合起来 | 可替换窗 | 3,247 | 198.8 | 0.2617 | 0.5178 | 1.013 | 41.93 | 112 | 261.6 | 683.1 | 1285 | 2166 | [C157] |
| 20261008 | 删除 | 全部窗 | 5,858 | 186 | 0.2851 | 0.7687 | 2.965 | 43.76 | 105.7 | 238 | 614.5 | 1107 | 2431 | [C158] |
| 20261008 | 删除 | 可替换窗 | 3,247 | 170.4 | 0.2851 | 0.7607 | 2.577 | 39.34 | 99.95 | 218.4 | 573.2 | 1012 | 2364 | [C159] |
| 20261008 | 替换 | 全部窗 | 3,247 | 198.6 | 0.3576 | 0.9131 | 3.12 | 54.01 | 123.3 | 260.3 | 632.4 | 1085 | 2375 | [C160] |
| 20261008 | 替换 | 可替换窗 | 3,247 | 198.6 | 0.3576 | 0.9131 | 3.12 | 54.01 | 123.3 | 260.3 | 632.4 | 1085 | 2375 | [C161] |
| 20261008 | 两者合起来 | 全部窗 | 5,858 | 201.6 | 0.3576 | 0.8499 | 3.601 | 51.74 | 120.8 | 264.2 | 637.1 | 1130 | 2431 | [C162] |
| 20261008 | 两者合起来 | 可替换窗 | 3,247 | 198.6 | 0.3576 | 0.9131 | 3.12 | 54.01 | 123.3 | 260.3 | 632.4 | 1085 | 2375 | [C163] |

### 7. 三颗之间

| 比较 | 三颗都相同的窗 | 有一颗不同的窗 | 另记 | 依据 |
|---|---|---|---|---|
| 相同输出的分组（S0、删除、替换一起分组） | 5,391 | 467 | | [C164] |
| 替换之间的重复组（与 S0 相同的不算） | 5,559 | 299 | 至少一颗有重复组的窗 299 个，其中三颗的组完全一样的 0 个 | [C165] |

每窗最大位移（两者合起来）在两两种子之间的 Spearman 秩相关：

| 范围 | 两颗 | 窗 | Spearman | 依据 |
|---|---|---|---|---|
| 全部窗 | 20261006-20261007 | 5,858 | 0.6747 | [C166] |
| 全部窗 | 20261006-20261008 | 5,858 | 0.6732 | [C167] |
| 全部窗 | 20261007-20261008 | 5,858 | 0.6694 | [C168] |
| 可替换窗 | 20261006-20261007 | 3,247 | 0.6864 | [C169] |
| 可替换窗 | 20261006-20261008 | 3,247 | 0.6732 | [C170] |
| 可替换窗 | 20261007-20261008 | 3,247 | 0.6797 | [C171] |

### 8. 另核的结构计数（逐窗表在 241 上，只出个数）

| 颗 | 有“与同出槽只删不换相同”的窗 | 有重复组的窗 | 两样都有 | 只有重复组 | 只有前者 | 依据 |
|---|---|---|---|---|---|---|
| 20261006 | 87 | 87 | 41 | 46 | 46 | [C172] |
| 20261007 | 222 | 201 | 128 | 73 | 94 | [C173] |
| 20261008 | 191 | 171 | 98 | 73 | 93 | [C174] |
| 三颗合并 | 361 | 299 | 207 | | | [C175] |

三颗都有重复组的窗 33 个；三颗都有“与只删不换相同”的窗 17 个 [C175]。

## 六、文件

- 241 上（不外发）：`/home/thsxw/cl1329_resp_r01/ndpnet/` 下三张逐窗表 windows_<颗>.tsv，摘要 38fca8ca、cb6c6666、fdb2fb75 [C43][C44][C45]；重复组 dup_groups.json，摘要 36b26eae，补做合并要用 [C46]。
- 本机：`T5\cl1329_keyan11\resp\ndp_delivery\summary_ndpnet_20261225.json`，与 241 上 summary.json 摘要相同 2acf3cb6 [C47][C48]；表由 `render_ndp_tables_01.py` 从它生成 [C49]，每行数先落到 `FLAT_NDPNET_20261225.txt` 再出表 [C50]。

## 七、下一步

1. 补做合并：在 r08 造数根上的对照和两种并列窗试验正在 241 上跑 [C51]；过了就跑正式补做合并，再出报告 [N05]。
2. AutoBot、Wayformer 两格：账本位置还没核。AutoBot 首读存的是每动作的误差，不是轨迹，要另找它的预测账本 [C52]；Wayformer 的动作缓存在 `/mnt/evo/thsxw/womd_eval/` 下 [C53]，这一层是我的标签拒读根，开工前我先只列这一个缓存目录的文件名，确认里面没有标签件，再决定怎么读，开工时报一行 [N05]。
3. DenseTNT 在受限账户里算，数值只交您，不进台账 [C54]。

## 八、要裁定的

没有 [N05]。

## 九、没核的

- 位移的另写重算是抽样（每 100 个窗一个），不是全部窗 [C25]。
- 账本里 `top` 与 J 打分取同一条，是看代码得出的，没有拿 J 的存值对 [C13][C14][N05]。

本轮没用工作流和多代理 [N05]。

```claims
C01 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_REJOIN_SCOPE_RESPONSE_TABLE_20261225.md | 10 | contains "二、模型响应表（负责人 10:32 已同意），科学内容照这一件："
C02 | sha | T5\cl_mainline_response_table_20261225\NOTE_TO_COORDINATOR_MODEL_RESPONSE_TABLE_20261225.md | c1c9e9c733d585011110f506721ad67350cdfa693b225a75a1bac9c827d2917c
C03 | line | T5\cl_mainline_response_table_20261225\NOTE_TO_COORDINATOR_MODEL_RESPONSE_TABLE_20261225.md | 59 | contains "就是已批的无标签重复候选检查，请照本件第三、四节出数，先做"
C04 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_REJOIN_SCOPE_RESPONSE_TABLE_20261225.md | 17 | contains "逐窗表都留在主机上。"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 25 | contains "3,247 replacement-eligible"
C06 | line | T5\cl_mainline_response_table_20261225\NOTE_TO_COORDINATOR_MODEL_RESPONSE_TABLE_20261225.md | 45 | contains "分档的档界由我在看到这几张表之后、看到任何分档读数之前另写"
C07 | line | T5\cl1329_keyan11\ndp_t1\r6\host241\t1_iso.py | 351 | contains "ok = any(set(hit) <= set(g) for g in groups)"
C08 | sha | T5\cl1329_keyan11\resp\response_core.py | 536c2e4fb09508f4287b2b5eb115b054ee60be94ed62527f41c5e7e92ce4ccbe
C09 | line | T5\cl1329_keyan11\resp\response_core.py | 5 | contains "(c1c9e9c7...), sections 3 to 5.  This file opens nothing and takes no path"
C10 | sha | T5\cl1329_keyan11\resp\resp_ndp.py | f3e82e0c94843885f6764b0b13e2d618dae01579406fbbdac85af10566ab7947
C11 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 39 | contains "CODE response_core 536c2e4fb09508f4287b2b5eb115b054ee60be94ed62527f41c5e7e92ce4ccbe resp_ndp f3e82e0c94843885f6764b0b13e2d618dae01579406fbbdac85af10566ab7947 r9_input 421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb numpy 2.2.6"
C12 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | 69 | contains "need(np.array_equal(a['top'],q.argmax(axis=1)),'A4 first max')"
C13 | line | T5\cl1329_keyan11\resp\resp_ndp.py | 110 | contains "top1 = np.stack([x[1][x[3]] for x in keep]).astype(np.float64, copy=False)"
C14 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 141 | contains "TOP28 = XY28[np.arange(len(rows)), [x[3] for x in rows]]"
C15 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 146 | contains "float(1000 * np.linalg.norm(xy[top] - gt, axis=1).mean())"
C16 | line | T5\cl1329_keyan11\resp\resp_ndp.py | 109 | contains "keys = [x[0] for x in keep]"
C17 | line | T5\cl1329_keyan11\resp\response_core.py | 11 | contains "ledger (NDPNet's own-slot control O(i)) is not passed."
C18 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 37 | contains "PROBE refused /mnt/evo/thsxw/womd_eval/__label_probe_does_not_exist__"
C19 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 38 | contains "PROBE refused /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/__probe_does_not_exist__"
C20 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 71 | contains "OPENED ["/home/thsxw/womd_recv_v1/ndpnet/LANDED_CL1169.json", "/home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261006.bin", "/home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261006.manifest.json", "/home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261007.bin", "/home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261007.manifest.json", "/home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261008.bin", "/home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261008.manifest.json", "/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl", "/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/windows.jsonl", "/mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl"]"
C21 | output | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | regex ^OPENED .*womd_eval | exactly 0
C22 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 24 | contains "SELFTEST PASS bitwise pair counted, one-ulp pair not"
C23 | line | T5\cl1329_keyan11\resp\selftest_core_01_break_run01.txt | 1 | contains "SELFTEST FAIL bitwise pair counted, one-ulp pair not"
C24 | line | T5\cl1329_keyan11\resp\response_core.py | 81 | contains "raise Mismatch('S0 against itself')"
C25 | line | T5\cl1329_keyan11\resp\resp_ndp.py | 26 | contains "SAMPLE_EVERY = 100"
C26 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 50 | contains ""independent_displacement": {"equal": 59, "windows": 59}"
C27 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 59 | contains ""independent_displacement": {"equal": 59, "windows": 59}"
C28 | line | T5\cl1329_keyan11\resp\response_core.py | 66 | contains "if len(keys) != len(want) or len(set(keys)) != len(keys) or set(keys) != set(want):"
C29 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 32 | contains "SELFTEST PASS refused: wrong slot"
C30 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 23 | contains "rc 0"
C31 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 1 | contains "STEP host 2026-12-25 10:55:22 +0800"
C32 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 22 | contains "STEP read 2026-12-25 11:13:58"
C33 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 79 | contains "[ssh_log] #11517 host=10.4.42.241 rc=0"
C34 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 19 | contains "CPU 8"
C35 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 51 | contains "SEED 20261006 seconds 331.1 rss_KiB 295396"
C36 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 60 | contains "SEED 20261007 seconds 398.8 rss_KiB 417976"
C37 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 69 | contains "SEED 20261008 seconds 356.1 rss_KiB 542648"
C38 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_count_01_call01.txt | 1 | contains "STEP host 2026-12-25 11:15:14 +0800"
C39 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_count_01_call01.txt | 12 | contains "[ssh_log] #11518 host=10.4.42.241 rc=0"
C40 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 5 | contains "LEDGER 9676711982 ndpnet_20261006.bin"
C41 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 49 | contains "A2 row count width windows observed [3299254, 2933, 5858] expected [3299254, 2933, 5858]"
C42 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | 9 | contains "ROW=np.dtype([('ordinal','<u4'),('top','u1'),('xy','<f8',(6,30,2)),('scores','<f8',6)],align=False)"
C43 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 74 | contains "FILE windows_20261006.tsv 983023 38fca8ca661ee3591649dc6342db34b9b659d6db868f552c62131fdb83cf7192"
C44 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 75 | contains "FILE windows_20261007.tsv 983624 cb6c66665c99fa5b7153c176b251299a7218079fc629de6e392c1e3a6a7f8e3e"
C45 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 76 | contains "FILE windows_20261008.tsv 983004 fdb2fb7576708b46844a2540dcf45634b838ae49f19b0cdcdad305bdf3f1e25f"
C46 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 72 | contains "FILE dup_groups.json 38199 36b26eae3cffab0fe84b2cb40599d4bca7a52f7a06e580291045d0a2d4f6ae36"
C47 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_01_call01.txt | 73 | contains "FILE summary.json 17078 2acf3cb63d4069daaeaa926fff36b0ffd270d23e6f3c4d2ba5b903383dfed8fa"
C48 | sha | T5\cl1329_keyan11\resp\ndp_delivery\summary_ndpnet_20261225.json | 2acf3cb63d4069daaeaa926fff36b0ffd270d23e6f3c4d2ba5b903383dfed8fa
C49 | sha | T5\cl1329_keyan11\resp\ndp_delivery\render_ndp_tables_01.py | cb7e15fe2563967fd1b3192048dd7d5520b9fc1f84bce55583035ec7f8e84fa8
C50 | sha | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | c80632badf762d36d4b3e43347eab04d49930f4fc6effe3302e63b7791e09e20
C51 | sha | T5\cl1329_keyan11\ndp_t1\r6\l241\stage1_01.sh | 6374cf9a3b13a88a036093c62c2648a4958d0b02a97ba52beeb470eecfdce89d
C52 | line | T5\cl1329_keyan11\dense_bands\band_ab.py | 5 | contains "(state, n, ordered_ids_sha256), seed/<s>/store_<s>.npz (window_ids_json = the ordered final list, offsets, top1_ade ="
C53 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\physical.py | 8 | contains "CACHE=Path('/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/action_cache')"
C54 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_REJOIN_SCOPE_RESPONSE_TABLE_20261225.md | 17 | contains "DenseTNT 在受限账户里算，数值只交主线总表（二），不进台账。"
N01 | nocode | 描述表的级别，按 research-core 第一节定
N02 | nocode | 章节组织和引用说明，不断言代码
N03 | nocode | 由表中 L=1 计数推出的读法：L=1 时名义候选数 n×1 等于 n，有效候选数不会超过它
N04 | nocode | 执行方对表的读法，判读归主线总表（二）
N05 | nocode | 下一步与流程说明，不断言代码
C101 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 1 | contains "20261006::counts = [5858, 3247, 148468, 2996460, 148468, 0]"
C102 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 2 | contains "20261007::counts = [5858, 3247, 148468, 2996460, 148468, 0]"
C103 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 3 | contains "20261008::counts = [5858, 3247, 148468, 2996460, 148468, 0]"
C104 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_count_01_call01.txt | 2 | contains "COUNT 20261006 L {'L=0': 2611, 'L=1': 106, 'L>=2': 3141} n_in_replaceable {31: 3247} eff_le_slots_by_L {'L=1': 106} eq_s0_windows_by_L {'L>=2': 1}"
C105 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_count_01_call01.txt | 4 | contains "COUNT 20261007 L {'L=0': 2611, 'L=1': 106, 'L>=2': 3141} n_in_replaceable {31: 3247} eff_le_slots_by_L {'L=1': 106} eq_s0_windows_by_L {'L>=2': 2}"
C106 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_count_01_call01.txt | 6 | contains "COUNT 20261008 L {'L=0': 2611, 'L=1': 106, 'L>=2': 3141} n_in_replaceable {31: 3247} eff_le_slots_by_L {'L=1': 106} eq_s0_windows_by_L {'L>=2': 2}"
C107 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 4 | contains "20261006::identical/eq_s0 = [1, 3.3372713134832433e-07, 1, 0.0003079765937788728]"
C108 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 5 | contains "20261006::identical/eq_d = [166, 5.539870380382184e-05, 87, 0.026793963658761934]"
C109 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 6 | contains "20261006::identical/full_s0 = [0, 0.0, 0, 0.0]"
C110 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 7 | contains "20261006::identical/full_d = [0, 0.0, 0, 0.0]"
C111 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 8 | contains "20261007::identical/eq_s0 = [2, 6.674542626966487e-07, 2, 0.0006159531875577456]"
C112 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 9 | contains "20261007::identical/eq_d = [712, 0.00023761371752000694, 222, 0.06837080381890977]"
C113 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 10 | contains "20261007::identical/full_s0 = [0, 0.0, 0, 0.0]"
C114 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 11 | contains "20261007::identical/full_d = [0, 0.0, 0, 0.0]"
C115 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 12 | contains "20261008::identical/eq_s0 = [2, 6.674542626966487e-07, 2, 0.0006159531875577456]"
C116 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 13 | contains "20261008::identical/eq_d = [455, 0.00015184584476348758, 191, 0.058823529411764705]"
C117 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 14 | contains "20261008::identical/full_s0 = [0, 0.0, 0, 0.0]"
C118 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 15 | contains "20261008::identical/full_d = [0, 0.0, 0, 0.0]"
C119 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 16 | contains "20261006::effective/ratio_quantiles = [0.967741935483871, 0.9978494623655914, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]"
C120 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 17 | contains "20261007::effective/ratio_quantiles = [0.9178885630498533, 0.989247311827957, 0.999128160418483, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]"
C121 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 18 | contains "20261008::effective/ratio_quantiles = [0.9010011123470523, 0.9933619620838123, 0.999554628279012, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]"
C122 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 19 | contains "20261006::effective/per_slot_distinct_share_quantiles = [0.8571428571428571, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]"
C123 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 20 | contains "20261007::effective/per_slot_distinct_share_quantiles = [0.7272727272727273, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]"
C124 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 21 | contains "20261008::effective/per_slot_distinct_share_quantiles = [0.75, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]"
C125 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 22 | contains "20261006::effective/le_slots = [106, 0.03264551894056052]"
C126 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_count_01_call01.txt | 2 | contains "COUNT 20261006 L {'L=0': 2611, 'L=1': 106, 'L>=2': 3141} n_in_replaceable {31: 3247} eff_le_slots_by_L {'L=1': 106} eq_s0_windows_by_L {'L>=2': 1}"
C127 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 23 | contains "20261007::effective/le_slots = [106, 0.03264551894056052]"
C128 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_count_01_call01.txt | 4 | contains "COUNT 20261007 L {'L=0': 2611, 'L=1': 106, 'L>=2': 3141} n_in_replaceable {31: 3247} eff_le_slots_by_L {'L=1': 106} eq_s0_windows_by_L {'L>=2': 2}"
C129 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 24 | contains "20261008::effective/le_slots = [106, 0.03264551894056052]"
C130 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_count_01_call01.txt | 6 | contains "COUNT 20261008 L {'L=0': 2611, 'L=1': 106, 'L>=2': 3141} n_in_replaceable {31: 3247} eff_le_slots_by_L {'L=1': 106} eq_s0_windows_by_L {'L>=2': 2}"
C131 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 25 | contains "20261006::invisible = [96660, 0, 0.0, 0, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]]"
C132 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 26 | contains "20261007::invisible = [96660, 0, 0.0, 0, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]]"
C133 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 27 | contains "20261008::invisible = [96660, 0, 0.0, 0, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]]"
C134 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 28 | contains "20261006::displacement/deletion/quantiles = [148468, [0.0, 0.00014302905335950006, 0.016152279132614418, 0.3988249773929601, 2.0861633102273354, 7.89915056789893, 75.62410413869007, 310.77855550972686, 2692.032724658005]]"
C135 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 29 | contains "20261006::displacement/replacement/quantiles = [2996460, [0.0, 0.021347709727679978, 0.08209419080128692, 0.8795709448172591, 3.1223187265082952, 10.009969611888934, 75.38452328080912, 267.80156889130916, 2707.9415445652035]]"
C136 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 30 | contains "20261007::displacement/deletion/quantiles = [148468, [0.0, 0.00013319002980061647, 0.011164992661137027, 0.24570611451771468, 1.8104845848405708, 7.0911020032294445, 71.9613047532984, 314.9472843126544, 3355.935744273428]]"
C137 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 31 | contains "20261007::displacement/replacement/quantiles = [2996460, [0.0, 0.011703592415643203, 0.041070408647971346, 0.5680976878656245, 2.449365050746156, 7.954744942034524, 69.37019212724887, 282.35905932994905, 2166.132099408478]]"
C138 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 32 | contains "20261008::displacement/deletion/quantiles = [148468, [0.0, 0.00013235369972685899, 0.015724697672798802, 0.4192478770313055, 2.193985320600733, 8.061366308090516, 77.0534235812766, 307.3373449970461, 2431.4533776789353]]"
C139 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 33 | contains "20261008::displacement/replacement/quantiles = [2996460, [0.0, 0.019116170149341825, 0.08009108298602081, 0.854707502957879, 2.945200477915503, 9.075126319462145, 69.66041627291936, 281.9971220298078, 2375.2624589854445]]"
C140 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 34 | contains "20261006::displacement/deletion/shares = [2.0206374437589244e-05, 0.36512918608723766, 0.7851456206051136, 0.9612239674542662, 0.9991109195247461]"
C141 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 35 | contains "20261006::displacement/replacement/shares = [3.3372713134832433e-07, 0.26948966447074213, 0.7498161163506271, 0.9621096226881053, 0.9991456585437483]"
C142 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 36 | contains "20261007::displacement/deletion/shares = [3.367729072931541e-05, 0.4007126114718323, 0.7990273998437374, 0.9620322224317698, 0.9989223266966619]"
C143 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 37 | contains "20261007::displacement/replacement/shares = [6.674542626966487e-07, 0.32659104409870315, 0.7877291871074534, 0.962563491586739, 0.999355239182235]"
C144 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 38 | contains "20261008::displacement/deletion/shares = [3.367729072931541e-05, 0.3563663550394698, 0.7827545329633322, 0.9604561252256378, 0.9992995123528302]"
C145 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 39 | contains "20261008::displacement/replacement/shares = [6.674542626966487e-07, 0.27457866949667276, 0.767511997490372, 0.9641753936311515, 0.9995357855602944]"
C146 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 40 | contains "20261006::window_max/max_d/all_windows = [5858, 187.7283779468998, [0.2728681609266723, 0.8196999883623063, 2.5129395791523894, 43.9521518065343, 104.21715302177245, 235.00583287459625, 675.3578482183292, 1166.0019545899836, 2692.032724658005]]"
C147 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 41 | contains "20261006::window_max/max_d/replaceable_windows = [3247, 172.36092817914968, [0.2728681609266723, 0.8208907448101506, 2.4637012395042803, 40.66112267062402, 95.09685302183148, 215.9105576247668, 613.1589570754277, 1105.5937892173345, 2692.032724658005]]"
C148 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 42 | contains "20261006::window_max/max_r/all_windows = [3247, 202.76753755765614, [0.48329631948365254, 1.1392454275230894, 2.9860267186867753, 54.150166851849264, 121.29795111516921, 259.8964270242288, 692.2893166326209, 1206.1007550551137, 2707.9415445652035]]"
C149 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 43 | contains "20261006::window_max/max_r/replaceable_windows = [3247, 202.76753755765614, [0.48329631948365254, 1.1392454275230894, 2.9860267186867753, 54.150166851849264, 121.29795111516921, 259.8964270242288, 692.2893166326209, 1206.1007550551137, 2707.9415445652035]]"
C150 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 44 | contains "20261006::window_max/max_all/all_windows = [5858, 204.58513906082203, [0.2991774154866343, 0.9499893356443979, 2.8790622333673292, 52.04706424640499, 119.68664350381832, 260.6770231058961, 706.3829148787589, 1199.7257328418048, 2707.9415445652035]]"
C151 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 45 | contains "20261006::window_max/max_all/replaceable_windows = [3247, 202.77266412166787, [0.48329631948365254, 1.1392454275230894, 2.9860267186867753, 54.150166851849264, 121.29795111516921, 259.8964270242288, 692.2959610390872, 1206.1007550551137, 2707.9415445652035]]"
C152 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 46 | contains "20261007::window_max/max_d/all_windows = [5858, 184.37034810483618, [0.18351407845366705, 0.4310515171066844, 0.892344098148625, 37.57175034189741, 98.01586139729994, 238.59397800653102, 639.6137234272998, 1223.776692342416, 3355.935744273428]]"
C153 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 47 | contains "20261007::window_max/max_d/replaceable_windows = [3247, 169.8291648479698, [0.21829454164322412, 0.3907591111545439, 0.7572237117233306, 28.96626226624133, 87.41004030823576, 222.95779469923684, 601.628745380265, 1153.648033450102, 2155.953684720764]]"
C154 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 48 | contains "20261007::window_max/max_r/all_windows = [3247, 198.83293314775887, [0.26173808479405714, 0.5177650432109497, 1.0131081860146813, 41.93404185025227, 111.98785502655475, 261.6390305853715, 683.062319511619, 1285.2528241338, 2166.132099408478]]"
C155 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 49 | contains "20261007::window_max/max_r/replaceable_windows = [3247, 198.83293314775887, [0.26173808479405714, 0.5177650432109497, 1.0131081860146813, 41.93404185025227, 111.98785502655475, 261.6390305853715, 683.062319511619, 1285.2528241338, 2166.132099408478]]"
C156 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 50 | contains "20261007::window_max/max_all/all_windows = [5858, 200.44801450581986, [0.18351407845366705, 0.5214961163180625, 1.0853322795548683, 44.68355301401931, 111.28922260994757, 257.76355740232697, 687.5317052379357, 1307.242608538084, 3355.935744273428]]"
C157 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 51 | contains "20261007::window_max/max_all/replaceable_windows = [3247, 198.8353150718572, [0.26173808479405714, 0.5177650432109497, 1.0131081860146813, 41.93404185025227, 111.98785502655475, 261.6390305853715, 683.062319511619, 1285.2528241338, 2166.132099408478]]"
C158 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 52 | contains "20261008::window_max/max_d/all_windows = [5858, 185.99425395730006, [0.2850824498406748, 0.7686795424902, 2.964993666762412, 43.76023592684591, 105.72794553304664, 237.9565550206983, 614.4686288164763, 1107.1500799154255, 2431.4533776789353]]"
C159 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 53 | contains "20261008::window_max/max_d/replaceable_windows = [3247, 170.43041500775112, [0.2850824498406748, 0.7607017522589824, 2.5771120093205737, 39.339284215844664, 99.94783716946051, 218.42828914572493, 573.2469463479331, 1011.5342882428513, 2364.4292853673674]]"
C160 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 54 | contains "20261008::window_max/max_r/all_windows = [3247, 198.57706351735564, [0.35757454073298, 0.9131142613406273, 3.1203007451299825, 54.009652773759484, 123.26048024860361, 260.34434635328626, 632.3900290523701, 1085.1465479080064, 2375.2624589854445]]"
C161 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 55 | contains "20261008::window_max/max_r/replaceable_windows = [3247, 198.57706351735564, [0.35757454073298, 0.9131142613406273, 3.1203007451299825, 54.009652773759484, 123.26048024860361, 260.34434635328626, 632.3900290523701, 1085.1465479080064, 2375.2624589854445]]"
C162 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 56 | contains "20261008::window_max/max_all/all_windows = [5858, 201.59946862334317, [0.35757454073298, 0.849942153136913, 3.6007036457728314, 51.7391759780806, 120.81668746058666, 264.1689953518817, 637.0525304193089, 1129.5689607957686, 2431.4533776789353]]"
C163 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 57 | contains "20261008::window_max/max_all/replaceable_windows = [3247, 198.5842023541264, [0.35757454073298, 0.9131142613406273, 3.1203007451299825, 54.009652773759484, 123.26048024860361, 260.34434635328626, 632.3900290523701, 1085.1465479080064, 2375.2624589854445]]"
C164 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 58 | contains "cross::partition = [5391, 467]"
C165 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 59 | contains "cross::dup_sig = [5559, 299, 299, 0]"
C166 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 60 | contains "cross::spearman/all_windows/20261006-20261007 = [5858, 0.6746507879282255]"
C167 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 61 | contains "cross::spearman/all_windows/20261006-20261008 = [5858, 0.6732374275986259]"
C168 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 62 | contains "cross::spearman/all_windows/20261007-20261008 = [5858, 0.6694135031360117]"
C169 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 63 | contains "cross::spearman/replaceable_windows/20261006-20261007 = [3247, 0.6864256950865258]"
C170 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 64 | contains "cross::spearman/replaceable_windows/20261006-20261008 = [3247, 0.6732485566739734]"
C171 | line | T5\cl1329_keyan11\resp\ndp_delivery\FLAT_NDPNET_20261225.txt | 65 | contains "cross::spearman/replaceable_windows/20261007-20261008 = [3247, 0.679730183039074]"
C172 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_count_01_call01.txt | 3 | contains "COUNT 20261006 windows dup 87 eq_d 87 both 41 dup_only 46 eq_d_only 46"
C173 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_count_01_call01.txt | 5 | contains "COUNT 20261007 windows dup 201 eq_d 222 both 128 dup_only 73 eq_d_only 94"
C174 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_count_01_call01.txt | 7 | contains "COUNT 20261008 windows dup 171 eq_d 191 both 98 dup_only 73 eq_d_only 93"
C175 | line | T5\cl1329_keyan11\resp\l241\resp_ndp_count_01_call01.txt | 8 | contains "UNION dup 299 eq_d 361 both 207 dup in all three 33 eq_d in all three 17"
```
