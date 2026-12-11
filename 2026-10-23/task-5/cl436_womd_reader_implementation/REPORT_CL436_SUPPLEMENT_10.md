# CL436 补充 10 报告：WOMD 读取器里的投影正负号分析（S1）挂钩

2026-11-22（UTC+08:00）。依据补充 10（`c1343b96…`）、10A（`76e38df3…`）、10B（`ef4e2ee1…`）、10C（`04cd8d403f635b6ec447ff5f14247fe854bad5cefc9c5e6911284555e35915ba`）与核对纪律 v2（`56103a64…`）。相对路径以 `cl436_womd_reader_implementation\` 为根；代码行号指 `s10\stage\dev32\`。未使用工作流 skill 与子代理。

## 0 结论

- **dev32 已建成并测完：** `9285466893a08a1bd3680a9258e957719e0c49a61aed482eb5717f729601ea3b`。四项测试、冻结核心测试、替身全流程都通过。一次连续运行 16 步，退出码均为 0，没有失败的比较（`s10\records\r32\t32.log`）。
- **独立参照：** 6 次运行、24 个文件、120,901 个标量，差异 0。
- **已登记项不变：** 旧包在同一份替身上跑两次，差异恰好落在批准的例外清单内；加挂钩前后，清单外差异 0。
- **未做：**
  - 没有冻结；
  - 这个包没有碰过任何真实文件：真实提供者演练、真实回执核对、访问前全链均未在 dev32 上运行（5.6 节）。
- **请先看第 6 节的 A、B 两点：** 它们关系到一次过的读取会不会丢掉 S1，或拖累 item12。

| 交付物 | SHA-256 |
|---|---|
| `s10\stage\dev32.tar`（代码） | `9285466893a08a1bd3680a9258e957719e0c49a61aed482eb5717f729601ea3b` |
| `CODE_SHA256SUMS_CL436_dev32.txt` | `097e00a79f87615be8fc80e7d5cc2a0d530d3212f009c2e0b73caefae775219c` |
| `SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md`（规格修订草案） | `322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c` |
| `FREEZE_CANDIDATE_CL436_dev32.md`（取代 `FREEZE_CANDIDATE_CL436.md`，`355ec5ac…`） | `d5ae1f9373144091333f82e4640298c76b21dcb7c0dd033e5125750fa0681c14` |
| `REPORT_CL436_SUPPLEMENT_10.md` | 本文件 |

## 1 经过（失败与停下都在内）

| 时间 | 事 | 处理 |
|---|---|---|
| 17:47 | C01 核绑定：152 项，差异 0（`records\C01_bindings.txt`）。未比：`cl474_core`、`cl240_core` 的 staging 副本（没有这两份） | 继续 |
| 18:00 | 建 dev30。通读时看到产物带 `coordinate_system`，会被写出器拒写 | — |
| 18:01 | C02 在 dev30 上失败 1 项 | 停，停止报告 `472b61fd…` |
| 18:47 | 按 10A 建 dev31。原字节 C02 再失败。我提的通过条件本来就不可能成立 | 停，停止报告 `a43faac8…`。10B 裁定 C02 不适用于方案 A，两次输出原样保留 |
| 19:01 | `build_dev32.py` 因我写错一处缩进而被自己的断言拦下，未写出任何文件 | 停，停止报告 `d46a7429…`。10C 同意另存新脚本 |
| 19:20 | `build_dev32_r2.py` 只改三行缩进，建成 dev32 | 两次输出 `B03`、`B04`；diff 见附二 |
| 19:38 | 固定测试脚本 SHA 之前，通读发现我的全流程核对脚本少要求 1 项：排除真实文件检查的正则误伤了一项 Boundary 检查 | 部署与运行之前另存 `t_check_r2.py`（改后更严），原因 `records\D02_why_t_check_r2.md`，diff 见附三。旧文件从未运行 |
| 19:39–21:09 | 在 241 一次跑完 16 步 | 无失败，无修改，无重跑 |

10C 第 2 条的"不停而改名继续"在 10C 之后一次也没有用到。

## 2 改动清单（dev32 对 dev29）

改 10、增 10、删 0、未改 77；`womdr/`、`standin/` 以外的 46 个成员差异 0。脚本生成的逐段清单：`s10\records\S24_change_list.txt`。完整 diff：`s10\stage\dev32_vs_dev29.diff`。

| 位置 | 改动 |
|---|---|
| `womdr/common.py:101-111` | 供体序列摘要 |
| `womdr/item12.py:20, 78, 93, 98` | item12 把实际抽出的索引与摘要留在内存 |
| `womdr/hooks.py:3-18, 27-32` | 挂钩排在 item12 之后；模块导入失败时换成只记失败的替代挂钩 |
| `womdr/projection_sign.py`（新，251 行） | S1 种子级适配：161-212 计算；100-156 压制与序列化；224-251 失败隔离 |
| `womdr/projection_sign_joint.py`（新，139 行） | 跨种子读法：49-66 读入与核对；68-119 合并；122-139 失败隔离 |
| `womdr/projection_bindings.py`（新，44 行） | 27-30 放行身份；33-35 产物只带摘要；38-44 证据与包内文件 |
| `womdr/writers.py:41-42` | 只为 S1 的四个文件名各开一条允许规则（两条正则）；禁用字段规则未动 |
| `womdr/joint_main.py:296-297, 304-316` | 宿主各项写完之后、清单之前调用 S1 |
| `womdr/release.py:22-23, 33, 219-222, 259, 324-325` | 放行绑定与必需阶段 |
| `frozen/cl485_core.py`、`frozen/cl474_core.py`（新） | 冻结文件原样 |
| `governing/projection_sign/`（新，4 个） | 冻结记录、登记、实现规格、修订第 2 版 |
| `standin/cohort.py:917-922, 961-962, 968-970` | 替身放行带上新绑定，加两种篡改 |
| `standin/harness.py:412-413, 429, 571-575, 737-739` | 加阶段；`--standin-only` |
| `standin/harness_supp.py:97, 116-117, 129-130, 139-143` | 放行检查加 3 项 |
| `standin/rehearse_real.py:109-110, 121-126` | 演练的放行带上新绑定（**改后未运行**） |
| `standin/entry_counted.py`（新，163 行） | 只用于测试：计数与故障注入 |

dev31 对 dev30 的 diff 见附四（10A），dev32 对 dev31 的 diff 见附五（10B）。

## 3 科学约束逐条

| # | 约束 | 实现 | 证据 |
|---|---|---|---|
| 1 | 只在同一次读取里算 | `hooks.py:27-32`；输入只有账本（`projection_sign.py:169-175, 187`）、内存真值（178）、item12 的抽取（164-167, 188）、场景的候选数（193） | 测试 3：分析范围内三类调用与选择调用均为 0，打开的文件没有范围外的 |
| 2 | 定义不改一字 | `load_core`（`projection_sign.py:36-46`）按路径与 SHA 核三个模块；统计量只来自 `cl485_core` 与它导入的 `cl474_core`、`cl240_core`（177, 182, 184, 193, 201-202） | 冻结核心 8 项测试；测试 1 |
| 3 | 供体就是 item12 抽出的 | `item12.py:78, 93, 98`；`projection_sign.py:188-200` | 测试 1、3 摘要相等；测试 2 不等即失败 |
| 4 | 空池 | 空池传入 (0,30,2) 方向（188-194），计数写出 | 测试 2 两例；大替身每颗种子 1 个空池窗口 |
| 5 | 种子 | 宿主的门（`joint_main.py:207-208`）；`projection_sign_joint.py:68-119`；`SITE_INDEX = 1`（`projection_sign.py:23`） | 0、1、2、3 颗通过都经全入口与小样例两路测过；NA 门算不通过 |
| 6 | 失败隔离 | `projection_sign.py:218-251`；`hooks.py:27-32`；`projection_sign_joint.py:122-139`；`joint_main.py:304-316` | 5 种注入下已登记项与 dev29 一致。**范围限制见第 6 节 B、C** |
| 7 | 输出只走新增的行 | 修订第 2 版第 273–286 行、第 2.1 节穷尽字段清单 | 测试 4b、3、2 与全流程里，真实写出的路径都在清单内；没有场景标识或逐窗口、逐动作的列表 |
| 8 | 放行绑定 | `release.py:219-222, 259, 324-325` | 全流程里 3 项新的拒绝检查、一次带放行的全入口运行 |
| 9 | 不读评估真值 | 只用替身；全流程用 `--standin-only` | `records\S26_real_paths.txt`（真实数据路径只由两个已跳过的步骤和未调用的模块使用；`womdr` 里唯一的绝对路径 `/mnt/evo` 只用来查剩余空间。读代码所得）；`15_harness.txt` 记下未运行的两步；远端脚本全文在 `s10\remote\` |

## 4 与摸查"待定"8 条逐条对照

摸查 `SURVEY_PROJECTION_SIGN_MODULE.md`（`05660da6…`）。没有一条需要停下来问。

| # | 待定 | 在哪里定下 | 实现与证据 |
|---|---|---|---|
| 1 | 空供体池 | v0.10:167-169；实现规格:19-21 | 动作留在 L、K、p，不进供体表，计数。测试 2：`empty_pool_all`、`empty_pool_mixed` |
| 2 | 供体随机流与"车日" | v0.10:152：用 item12 实际抽出的方向 | 不另立流，不重算池；"车日"沿用 item12（每个场景自成一日，`item12.py:73`）。摘要逐次相等 |
| 3 | 并列最佳模式与 ADE 路径 | v0.10:67：`cl474_core.best_mode` | `projection_sign.py:182`。摸查另问的"是否报告两条 ADE 路径不一致的窗口数"：登记与修订的穷尽清单都没有这个量，所以不算、不报 |
| 4 | 论文披露 | v0.10:171-173：另立一条 | 运行时从绑定的登记原文截取（`projection_sign_joint.py:33-46`），不改原有 8 条 |
| 5 | 组的范围 | v0.10:114：三口径乘三组；实现规格:9：L_w 只控制合法删除格 | 三组都算；`legal_delete` 为 L ≥ 1 |
| 6 | nuPlan 锚点第 2 步 | v0.10:181-188；补充 10：CL490 已完成 | 本任务不读、不重做 |
| 7 | 内存预算 | **补充 10 列的七个标题里没有这一条。** 摸查写明它取决于第 5 条，第 5 条已定三组都算 | 保留 replace。`budget.ram_bytes` 是部署设置，正式规模未实测（第 6 节 F） |
| 8 | 种子范围与门 | v0.10:143-148 | 通过者合并；两颗时每个合并块带标注；一颗只报该颗；未过者只印"archived, not interpreted" |

摸查里"规格行 001–271"有误，实为 001–272，所以新行从 273 起。摸查不改，在此更正。

## 5 核对与测试

测试脚本在运行前固定（`s10\tests\TESTS.sha256`，`82b64f627e9feee8a3a6a2ed663bfab06276595db242cfe2b9641ec166c43016`），每步前后各核一次，跑完后再核一次（11 个文件，差异 0，`records\F01_fetch_r32.txt`）。原始输出取回 88 个文件，与 241 上的摘要差异 0。下文文件名均在 `s10\records\r32\t32\out\`。

| 步 | 比了什么 | 比较 / 失败 | 没比 |
|---|---|---|---|
| `01`、`16` 包 | dev29（87 个成员）与 dev32（97 个成员）：运行前后的 tar、成员、清单外代码文件 | 各 6 / 0 | — |
| `02` 核心 | 三个核心与测试文件的 SHA；8 项测试 | 5 / 0 | — |
| `03` 预跑 | 比较函数在 harness_29 已存结果上自比与负例；供体规则在 5 个已存替身的 15 个种子上逐位复现 item12a；字段清单、计数、全流程核对各有负例 | 89 / 0 | 测试 1、注入两个核对的"实际值"一侧：此前没有任何 S1 结果可供预跑 |
| `04` 边界 | 12 个种子级样例、9 个跨种子样例、门、真实 Writer、导入失败 | 385 / 0 | 样例只核列出的字段与整份文件的键名 |
| `06` 测试 4a | dev29 两次，各 186 个文件 | 7 / 0 | 一份 160 场景替身 |
| `08` 测试 4b | dev32 四阶段、三阶段各对 dev29 | 7 / 0 | 同一份替身；其他替身上未做新旧逐字节比 |
| `10` 测试 3 | 5 份替身 × `seed` 三次加 `joint` | 51 / 0 | 放行只在 base160 一份上带 |
| `11` 测试 1 | 6 次运行、24 个 S1 文件的全部标量，另比文件字节 | 83 / 0 | 注入运行与全流程里的 S1 文件不做数值参照 |
| `13` 注入 | 5 种故障，各一次全入口 | 100 / 0 | 进程被系统终止、内存耗尽未测 |
| `15` 全流程 | 1119 项检查、44 个运行根、79 个 S1 文件、105,954 个字段路径 | 14 / 0 | 见 5.5、5.6 |

### 5.1 测试 1：独立参照

`t_ref.py` 不导入读取器（运行时已断言）：自己读替身输入，按 item12 的规则抽供体，直接调用 `cl485_core`。

| 运行 | 场景设计 | 通过的种子数 | 标量 | 差异 |
|---|---|---:|---:|---:|
| dev32_4 | 160 | 3 | 21,318 | 0 |
| base160（带放行） | 160 | 3 | 21,318 | 0 |
| two110 | 110 | 2 | 20,417 | 0 |
| one110 | 110 | 1 | 18,719 | 0 |
| zero110 | 110 | 0 | 17,811 | 0 |
| large600 | 600，含空池 | 3 | 21,318 | 0 |
| 合计 | | | **120,901** | **0** |

**独立性的限度：**

- 统计量两边都来自同一个冻结核心，本测试不验核心本身的对错（另有 8 项解析测试与 CL490 锚点）。
- 门取自读取器写出的种子汇总。
- 被压制格的名字与"读法缺失原因"的短语是实现自定的标签，参照里照抄了它们。
- 参照与实现出自同一执行方。

### 5.2 测试 2：篡改与边界

预期在运行前写死在 `t_boundary.py`（`90f7694a…`）与 `t_expect.py`（`777e1699…`）。逐项的"expected / actual"在 `04_boundary.txt` 与 `13_inject.txt`。

| 情形 | 预期 | 实际 |
|---|---|---|
| 空池，6 个窗口全空 | L = 1、损失 6 都留着；供体计数全 0、TV 为 null；空池数 6 | 相同 |
| 空池，12 个里 6 个空 | L、K、p 的分母 12；供体损失计数 own [6,0,0]、donor [120,0,0]；空池数 6 | 相同 |
| 并列，含概率赢家 | 选赢家 1：损失 6、命中 6，全部未切换 | 相同 |
| 并列，不含赢家 | 选最小编号 1：损失 6、命中 6，全部未切换；Top-1 格为零计数 | 相同 |
| 零误差帧 | 零误差（窗口，时间步）60 对，每窗只计一次；L = 1（12/12）；B = 416.6666666666667（容差 1e-10） | 60；12/12；416.6666666666667 |
| g = 0 | `g_zero` 6；L = K = p = 0；带内 6 个；D = −414.21356237309516（容差 1e-10） | 6；0；6；−414.21356237309465 |
| 支持 4 / 5 | 4：压制，伴随表只留支持场景数；5：照出 | 相同 |
| 无损失 | L 为 null，零计数保留；站点读法只给原因 | 相同 |
| 3 颗通过 | 精确分档 0.50≤L<0.80；带种子限定语；无"两颗"标注 | 相同 |
| 2 颗通过 | 均值、伴随均值、5 个区间、K 范围与站点都带标注；未过者只印归档语 | 相同 |
| 1 颗通过 | 只报该颗，无站点值，无读法 | 相同 |
| 0 颗通过 | 只有归档语与原因 | 相同 |
| 通过的种子分析失败 | 站点不可用，状态 failed | 相同 |
| 未过门的种子分析失败或缺文件 | 站点照常，状态里记下失败 | 相同 |
| 门为 NA（5 种写法）或上限恰为 0 | 不通过；上限略小于 0 时通过 | 相同 |
| 放行身份当产物写 | 真实 Writer 拒写 `forbidden_field`；只带摘要的可写 | 相同 |
| 模块导入失败 | `PROJECTION_SIGN_FAILURE.json`，import / `unexpected_failure` | 相同 |

全入口故障注入（10C 第 3 条；每行另核已登记项与 dev29 一致、四个返回码都为 0、未受影响的种子与无故障运行逐字节相同）：

| 注入 | 位置 | 预期写出 | 预期阶段 / 类别 | 实际 |
|---|---|---|---|---|
| 中途抛异常 | 20261007 | 主文件 failed，无失败文件；跨种子 failed | compute / `unexpected_RuntimeError` | 相同 |
| 供体摘要不等 | 20261007 | 主文件 failed，两个摘要都记下且不等；跨种子 failed | compute / `donor_sequence_mismatch` | 相同 |
| `prepare` 出错 | 三颗 | 三个主文件 failed；跨种子 failed | prepare / `unexpected_RuntimeError` | 相同 |
| 写出出错 | 20261007 | `seed/20261007/PROJECTION_SIGN_FAILURE.json`；跨种子 failed（`seed_record_absent`） | write / `unexpected_RuntimeError` | 相同 |
| 跨种子出错 | joint | `joint/PROJECTION_SIGN_FAILURE.json`；三个种子文件照常 | reading / `unexpected_RuntimeError` | 相同 |

### 5.3 测试 3：零调用自检与供体摘要

计数器包住有名字的入口，并记录分析范围内每一次文件打开。共 40 个进程（测试 3 的 20 个与注入的 20 个），分析范围内有调用或有范围外文件的进程：**0**。宿主一侧的同一组计数非零，证明计数器在起作用。

| base160 | 分析内：提供者 | 分析内：真值入口 | 分析内：缓存构建 | 分析内：选择 | 分析内：范围外文件 | 宿主（阳性对照）：提供者 / 真值 / 缓存 / 选择 |
|---|---:|---:|---:|---:|---:|---|
| 20261006 | 0 | 0 | 0 | 0 | 0 | 3 / 4 / 479 / 2 |
| 20261007 | 0 | 0 | 0 | 0 | 0 | 3 / 4 / 478 / 2 |
| 20261008 | 0 | 0 | 0 | 0 | 0 | 3 / 4 / 478 / 2 |
| joint | 0 | 0 | 0 | 0 | 0 | 0 / 0 / 1 / 0（joint 本就没有提供者） |

其余各进程逐行在 `records\S25_summary.txt` D 节。计数器看不到不经这些入口、也不打开文件的内存内重算；这一点靠读代码（第 3 节第 1 条）。

15 个测试 3 种子的供体摘要全部相等（`10_t3.txt`）。五份替身都由真实 Writer 写出四个文件，状态 complete，没有失败文件（10B 第 1 条）。

### 5.4 测试 4

- **4a（10C 第 4 条的实证）：** dev29 两次，186 个文件，175 个逐字节相同，11 个只在例外字段上不同：`DONE` 时间、三个 `ACCESS` 的时间、`STATUS` 的时间与清单摘要、三个 `INPUT_STATUS` 的秒数、三份种子清单里对应的一行。清单外 0。
- **4b，四阶段：** 新增恰为 4 个 S1 文件；174 个逐字节相同，12 个只在例外上不同（多出的一个是 joint 清单的 S1 行）。清单外 0。
- **4b，三阶段（dev32 不启用挂钩）：** 175 相同、11 例外、清单外 0。

### 5.5 替身全流程

- `standin.harness --standin-only`：退出码 0，墙钟 40:17，峰值常驻 873,736 KB，步骤错误为空。
- dev29 时 1188 项；本次未运行 72 项（演练 24、真实文件 48），新增 3 项，计 **1119 项，失败 0**。
- 9 个应完整走完的替身都写齐 S1。24 个故意造成登记停止的替身，按运行前从 harness_29 读出的预期核：完成的种子必须写出 S1，到达 `DONE` 的 joint 必须写出，返回码与 dev29 相同。全部 79 个 S1 文件状态 complete，失败文件 0。
- **我对 10B 第 1 条的落实：** "四个文件都要有"只能要求能走完的运行。故意停在半路的替身按上面的预期核，失败文件一律不许有。不启用 S1 阶段的对照运行（dev29、dev32 三阶段）不要求 S1 文件。

### 5.6 没有做的

- 真实提供者演练、真实回执与人群文件、访问前全链。
- 正式规模（5,858 个场景）下 S1 的内存与耗时。
- 进程被系统终止时的行为。
- 真实浮点数据上界自检的容差余量（CL490 在 nuPlan 上验过，WOMD 上未知；超出时按登记该种子的 S1 记失败）。

## 6 请审查方定夺或知情

**关系到一次读取，建议冻结前定：**

A. **访问之前就能发现的 S1 错误也不会停机。** `prepare` 发现核心导入或摘要不对时，按约束 6 只记失败，读取照常消耗，S1 不能重读。核心模块导入失败也不会被放行时的摘要核对发现：那里核的是磁盘上的文件。现有的访问前演练同样发现不了：`standin/real_preaccess.py:104` 只调用噪声挂钩的 `prepare`。建议把两项列为放行前条件，都不必改生产代码：
   1. 用最终部署包与正式启动环境跑一次替身全入口，每颗种子与跨种子的 S1 `status` 均为 `complete`；
   2. 访问之前，用正式配置与环境另跑一个审过的脚本，确认 S1 挂钩的 `prepare` 返回核心、没有失败类别（不碰真值）。

B. **item12 内部新增的三行不受失败隔离保护**（`item12.py:78, 93, 98`：复制索引、算摘要）。它们若抛异常会停掉 item12 与该种子。约束 3 要求 item12 一侧自己记摘要，所以放在这里。测试中未出过错。若要隔离，需要改代码重建。

C. **隔离还有三处天然边界：** 进程被系统终止时捕获不到；宿主在 joint 之前或之中停下时没有跨种子 S1（例如替身 `positive_tie`）；宿主在种子后段停下时，已写的 S1 文件没有清单，不会被采用。

**口径，按现状已实现并测过，请确认：**

D. **伴随表均值**用 `cl485_core.mean_tree`（约束 2）。CL490 锚点用 CL474 `report.average`，末位可能不同（推断，未比）。

E. **压制没有做互补压制。** 总格与一个拆分格都照出时，被压的另一个拆分格可以相减得到（主表与伴随表都是）。v0.3 的规则没有要求互补压制。另外，支持为 0 时主表各计数与伴随表的 `actions` 按实现规格第 31 行留整数 0。`addendum_cell` 会连这个 0 也去掉，所以**这一处比宿主宽**：写出的只能是 0，与同时写出的支持数 0 等价。修订第 3 节已写明；若要一律去掉，需要改修订并重建。

F. **`budget.ram_bytes`** 需按正式规模设定：摸查估计约 170 MB 的数组另加临时量，未实测。

G. **1,000 × 5 个复制值按 G 类留在 241 的种子文件里**，供跨进程算站点区间；不进跨种子文件。登记要求的分布项 min、max 与最大超界量本身是单个动作的值，只在支持超过 4 个场景时写出，不带任何标识。

H. **未过门种子的 S1 失败不使站点作废**，通过者的失败才会。

I. **句 B、句 K 不在读取器里拼**：只写分档、读法原文、从句、限定语、标注、数值与 K 范围。句 B 的前缀取决于 S2。

J. **放行多确认一项坐标系**（v0.10 第 1 节第 2 条），补充 10 约束 8 的清单没有列。确认语是我按规格 v0.3 第 52 行写的，签发人需认可。

K. **v0.3 "任何意外失败即终止"一条，只对 S1 分析被 v0.10 第 7 节第 4 条与约束 6 覆盖。**

**仅记录：**

L. `writers.py:41` 的注释仍写"rows 273-281, 285"，`projection_bindings.py` 的文档串仍写由 `build_dev30.py` 生成。都不影响行为；改动须重建，未改。

M. 部署时包以 gzip 加十六进制作为数据传输，测试脚本以明文传输，让 ssh 包装器的守卫读得到。守卫没有拒绝过。用同一组正则扫包内成员有 7 处命中：6 处是名为 `rm` 的变量，1 处是替身夹具注释里的"no sudo"（`records\T00_TEST_SCRIPTS.txt`）。

N. 10B、10C 文内时间（18:58、19:22）晚于本机读到它们的时间（18:56、19:20）。SHA 均一致。

## 7 通读没有覆盖的模块（10B 要求）

- `womdr`：`arms`、`noise`、`readings`、`receipts`、`preflight`、`draws`、`scoring`、`items18`、`item11`、`step1a`、`wrappers`，以及 `census`、`inputs`、`provider`、`release`、`seed_main` 中与 S1 无关的部分。写测试时只为接口读过其中个别函数。
- `standin`：各检查项的内部。
- 捆入的其余冻结模块：`cl131`、`cl298`、`cl308ref`、`scorer`，以及 `frozen` 中除 `cl485_core`、`cl474_core` 以外者。

按 10B，这一轮靠测试发现缺陷，不另开通读。

## 8 脚本与运行前后 SHA

- 经 `run_check.sh`（`46998e31304c7d2d66158afe1a75da76f67e90bc8d3080d2197889b4a096fd98`）运行的脚本：附一 A。
- 远端脚本的现值与 ssh 日志里发送时的摘要：附一 B。
- 241 上测试脚本的运行后摘要：附一 C。运行前的固定值：`records\T00_TEST_SCRIPTS.txt`。
- `t_check.py`（本地旧文件）、`s06`、`s18`、`src\projection_sign_joint.py`（未入包草稿）从未运行，原样保留。
- 此前交付与需要原样保留的 18 个文件重算差异 0；`code\` 中属于 dev29 的 41 个文件差异 0（`records\S25_summary.txt` G 节，只比这些）。

## 9 破坏性命令扫描（纪律第 12 条）

扫描脚本 `check\s27_scan_commands.py`（最终一次输出 `records\S32_scan_10_final.txt`；按 `s04` 扩展：窗口改为 19:00:00 起，另扫 `s10\remote`、`s10\tests`、`s10\report` 与在 241 上执行过的两个包的代码正文），窗口覆盖上次交付（10B 停止报告，约 19:04）以来的全部工具调用。原文见附六。

- **本会话直接执行的命令：** 没有 `rm`、`mv`、`kill`、覆盖写，没有改已交付文件或已运行的脚本。写入都是新文件；`MEMORY.md` 追加一行。
- **在 241 上的写入：** 全部在 `/home/thsxw/cl436_womd_reader/` 下的新目录或新文件（`dev_32`、`tests_32`、`t32`、`harness_32`、`t32.log`），以及已有的任务临时目录 `tmp`。对 `dev_29`、`harness_29` 只读；dev29 运行前后成员差异 0。
- **被执行的包自身含有覆盖与删除语句**（扫描第 6 节原样列出）：状态文件的原子替换、写失败时删本进程的半成品、全流程在自己新目录里造篡改副本。它们的目标是运行自己的新目录。第 6 节其余命中是 Python 的 `del`、变量名与文字，或捆入但本次入口不调用的运行脚本。这一条是读代码所得，没有逐一跟踪执行。
- **扫描第 2 节的命中：** `s10\remote` 里是写入新文件的重定向与被内嵌的测试脚本文字；`exec\remote` 里的旧脚本只被读过、未执行；`ssh_log.py` 写的是它自己的调用日志。
- `nvidia-smi` 在勘察、部署、启动之前都先运行。没有停止任何进程。
- 扫描之后只有三步不在窗口内：`check\s29_assemble_10_r2.py`（取代从未运行的 `s29_assemble_10.py`）独占新建四个交付文件（输出 `records\S33_assemble_10.txt`）、计算 SHA、发送。

---

## 附一：脚本与运行前后 SHA（取自 `records\S25_summary.txt`、`records\F01_fetch_r32.txt`）

~~~~~~text
## A runner records
B01_build_dev30.txt | build_dev30.py | 8de9f5f68e0856655b1a5678c845c45df22d17779426ce4659aaf21d03fbbfa5 | same after | rc 0 | 2026-11-22 18:00:06 +0800
B02_build_dev31.txt | build_dev31.py | 26e1351ca7cec80f9ef461a03b104748b1c47d74bb361e4fd733d62536fc1711 | same after | rc 0 | 2026-11-22 18:46:53 +0800
B03_build_dev32.txt | build_dev32.py | a69895f9cf3a0fc0361e40c90cabb983a6b2461c1a0e655a11aabc62a8fefa9c | same after | rc 1 | 2026-11-22 19:02:00 +0800
B04_build_dev32_r2.txt | build_dev32_r2.py | f5ce4930715558c14f04d3397b6c47911294f66afc08199c43f2c4af0d0778fa | same after | rc 0 | 2026-11-22 19:20:49 +0800
B05_build_deploy32.txt | build_deploy32.py | 3161250b830a55c115de865fa4c2d50bdde41a13ec4486d99d5f1c9679ea6092 | same after | rc 0 | 2026-11-22 19:38:48 +0800
C01_bindings.txt | c01_bindings.py | c1934c7e199434f6d792733ab6ee88740357b48fee8d7badfa6a28489c672d12 | same after | rc 0 | 2026-11-22 17:47:25 +0800
C02_static_dev30.txt | c02_static_keys.py | b3e5558a12843bfe8662a425e30a188c06c6831699f6cd68bc5c9d2540e5b748 | same after | rc 1 | 2026-11-22 18:01:36 +0800
C02_static_dev31.txt | c02_static_keys.py | b3e5558a12843bfe8662a425e30a188c06c6831699f6cd68bc5c9d2540e5b748 | same after | rc 1 | 2026-11-22 18:47:04 +0800
F01_fetch_r32.txt | f01_unpack_fetch.py | ddff919fe11e82e1885d36f97f768f9f0d6193d22e607c0c29c75a5984b8624a | same after | rc 0 | 2026-11-22 21:09:59 +0800
S03_stop_state.txt | s03_stop_state.py | 59d903e04296c27c46dabb5974b2ec4cab431dff1610f344c0660b81a5ddf768 | same after | rc 0 | 2026-11-22 18:07:17 +0800
S04_scan_preview.txt | s04_scan_commands.py | 0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a | same after | rc 0 | 2026-11-22 18:07:22 +0800
S05_scan_context.txt | s05_scan_context.py | ff4b48d2e069e6f5f07dc4e045d5818d87111c255c0c38250dfc45eeabebca54 | same after | rc 0 | 2026-11-22 18:07:43 +0800
S07_scan_final.txt | s04_scan_commands.py | 0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a | same after | rc 0 | 2026-11-22 18:08:57 +0800
S08_window_commands.txt | s08_window_commands.py | ee847a6ffd1dcfe3db9b80dbdbba8ad82dc88237736acb3bb5bb623618157057 | same after | rc 0 | 2026-11-22 18:09:17 +0800
S10_scan_final.txt | s04_scan_commands.py | 0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a | same after | rc 0 | 2026-11-22 18:09:37 +0800
S11_assemble.txt | s09_assemble_r2.py | 65aa024a51f75c1933c1fdef2a95a2b2a873b540d368527e06697ebe433cc83b | same after | rc 0 | 2026-11-22 18:09:48 +0800
S12_locate_and_state.txt | s12_locate_and_state.py | a40e50cb6a32214e6f7a1ec9fa309e7455a60e346988eb55ce961bed93c7c1c2 | same after | rc 0 | 2026-11-22 18:50:38 +0800
S13_scan_10A.txt | s04_scan_commands.py | 0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a | same after | rc 0 | 2026-11-22 18:51:56 +0800
S14_assemble_10A.txt | s14_assemble_10A.py | bb682044b78ccfb31ce8d18fb0eac3ec3bd254c4efab4b14edd6ddddd991ab2a | same after | rc 0 | 2026-11-22 18:52:05 +0800
S16_locate_build_anchor.txt | s16_locate_build_anchor.py | 1a1eac352ba22cae49bede64631d09afd017377d74e7c1d86ea70180af5602c3 | same after | rc 0 | 2026-11-22 19:02:34 +0800
S17_scan_10B.txt | s04_scan_commands.py | 0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a | same after | rc 0 | 2026-11-22 19:03:32 +0800
S20_scan_10B_final.txt | s04_scan_commands.py | 0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a | same after | rc 0 | 2026-11-22 19:03:54 +0800
S21_assemble_10B.txt | s19_assemble_10B_r2.py | 06f4f4acdcf094e7c5431aaa1857c1a52fba04dcc37afe29e4ec0e17d44fcaab | same after | rc 0 | 2026-11-22 19:03:59 +0800
S22_stored_evidence_listing.txt | s22_stored_evidence_listing.py | e67082cd47de3c8fbdc924461f4bc424fa7d80d06dafadec596a7bccccc32d3d | same after | rc 0 | 2026-11-22 19:24:14 +0800
S24_change_list.txt | s24_change_list.py | 0379413f258beb99484810ca6d4e63b5b1a0c6c403fe51b6973cd377c4e5acd0 | same after | rc 0 | 2026-11-22 20:29:53 +0800
S25_summary.txt | s25_summary.py | dcc1cfa652463bd07b270427b1a2ba9f0b33316e7e07d31e45d3dde4e0b41ab4 | same after | rc 0 | 2026-11-22 21:12:20 +0800
S26_real_paths.txt | s26_real_paths.py | 693196c5319779a46ee37cebd68af048245aea41a2d6ec9da352627ce0def12a | same after | rc 0 | 2026-11-22 21:12:25 +0800
S30_body_r2.txt | s30_body_r2.py | 0e7040e8580f1d2a17bce0bdf63ede7e4277100ebc70091215a389e53c0ffae7 | same after | rc 0 | 2026-11-22 21:17:07 +0800
S32_scan_10_final.txt | s27_scan_commands.py | e711533b64999177d59739d18d0c84ac728dfe73db5702fcf7b56d2afe1769e2 | same after | rc 0 | 2026-11-22 21:17:15 +0800
S33_assemble_10.txt | s29_assemble_10_r2.py | 5427146123b687319744f988796c701a7918f8319ec19ccf9c22279885c9f6f1 | (this script; its record is written by the runner)

## B remote scripts
r01_survey.sh | aea4462245a15a01cef79b92df2616f82b2f1c6bcd875dab5175e0d9ed0f5aed | sent [(1619, '0', '2026-11-22T19:24:18+08:00')]
r02_stored_gates.sh | f268e499f8e815449bba14be57a4b0bacc4d5db045626e5ca81466cb5230d207 | sent [(1620, '0', '2026-11-22T19:25:24+08:00')]
r03_dev29_listing.sh | d8e06351a712186332dd31c870b86f4da61ab17fc39e65f864a81fcce53928a1 | sent [(1622, '0', '2026-11-22T19:36:10+08:00')]
r04_deploy.sh | 6f7fd174c31fc4ce1520af67fdb52c7c1f62c25831670b50e11dbfabbfcd394b | sent [(1624, '0', '2026-11-22T19:38:59+08:00')]
r05_launch.sh | c67247a5906c144acf1ff1893f15b73147e76a85effad9b5c09c6674f9cbcee7 | sent [(1625, '0', '2026-11-22T19:39:09+08:00')]
r06_wait_to_stop_or_harness.sh | 876a837879f0097dd6ada6a159becb5d19df0b699a75080a99dbb66a3ac8ff71 | sent [(1626, '0', '2026-11-22T19:39:22+08:00')]
r07_wait_to_end.sh | 8ab29350e71a4d233837dff78f383af6f26e1d851abef1d4b970ac8bf095230d | sent [(1646, '0', '2026-11-22T20:29:21+08:00')]
r08_fetch.sh | b005141179352b2816c5cbf4f949837d045debab2139ed5e33a332a3338a0849 | sent [(1665, '0', '2026-11-22T21:09:51+08:00')]

## C test scripts on 241 after the runs
test scripts on 241 after the runs, compared 11 | different 0 []
   82b64f627e9feee8a3a6a2ed663bfab06276595db242cfe2b9641ec166c43016 TESTS.sha256
   dd6a8ada0db4934d8d4d61a604a406f3ad00ecbed3bfdd0844ffde425e91eb9d dev29.tar.sha256
   03219855b1544ff5ad52daa6c460383385e805cb5b5d7d6860ba325d7fe12701 dev32.tar.sha256
   74e1fd6ced298426e40aefb34892bb8934642a95052f0d0f07cc7e6afbc3f494 master.sh
   90f7694a533bdeaaef7ef5db75e816b1d257f23d89f8aaadb57233700a6b98c4 t_boundary.py
   c856dab0b5c000f27d3bd33126509a67a8572f97347a48408622ab9d9e19d200 t_check.py
   777e16990209a8e1e5c22f0614591aed017a4bd4c7ff6195fa5615ac5794085b t_expect.py
   c9d75e552207c5c49fb48709bd8992e037cb7c1d92cbde43b8de44ec6807bc8a t_make.py
   44670e3d29af250f557dccf8d982c90217c12ac035ea1124537b303378444eec t_ref.py
   74cd5ee88a731fd9cc0ac480b7be99a894d515e13f213d56ea7f79a824631106 test_cl485_core.py
   e7628ed596008748381337737823150d4624b5d7fae5c80d78cd82ef7b35ad0b tlib.py
~~~~~~

## 附二：两份构建脚本的 diff（10C 第 1 条，`records\D01_build_dev32_vs_r2.diff`）

~~~~~~diff
--- build/build_dev32.py	2026-11-22 19:01:56.676486700 +0800
+++ build/build_dev32_r2.py	2026-11-22 19:20:41.334977000 +0800
@@ -90,9 +90,9 @@
                      suppressed)
                 withhold(t[corr], ('excluded', 'too_few', 'constant'), t[corr]['n'])
 ''')
-sub(H, '''                    for weight in ('action', 'window'):
-''', '''                    hide(cell, ('actions',), cell['windows'], where, suppressed)
-                    for weight in ('action', 'window'):
+sub(H, '''                for weight in ('action', 'window'):
+''', '''                hide(cell, ('actions',), cell['windows'], where, suppressed)
+                for weight in ('action', 'window'):
 ''')
 sub(B, "'%s'" % (G + A0), "'%s'" % (G + A1))
 sub(B, OLD_AMENDMENT, sha(new[G + A1]))
~~~~~~

## 附三：核对脚本的 diff（`records\D02_t_check_vs_r2.diff`）

~~~~~~diff
--- tests/t_check.py	2026-11-22 19:33:42.436079800 +0800
+++ tests/t_check_r2.py	2026-11-22 19:38:43.978232200 +0800
@@ -438,7 +438,7 @@
     want, got = set(), {(c, k) for c, v in ev['classes'].items() for k in v['checks']}
     for c, v in old['classes'].items():
         for k in v['checks']:
-            if c != E.HARNESS_SKIPPED_CLASS and not re.fullmatch(E.HARNESS_SKIPPED_NAMES, k):
+            if c != E.HARNESS_SKIPPED_CLASS and not (c == 'Receipts/Scalar' and re.fullmatch(E.HARNESS_SKIPPED_NAMES, k)):
                 want.add((c, k))
     want |= {('Receipts/Scalar', k) for k in E.HARNESS_ADDED_NAMES}
     if want != got:
~~~~~~

## 附四：dev31 对 dev30（10A，`stage\dev31_vs_dev30.diff`）

~~~~~~diff
--- dev30/womdr/projection_bindings.py
+++ dev31/womdr/projection_bindings.py
@@ -19,8 +19,8 @@
     'cl298/cl240_core.py': '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40',
 }
 ADAPTER = {
-    'womdr/projection_sign.py': 'aa375718482f58cad634fc9b3d0c5060316f9035bdb8ae22f023b16c205568d8',
-    'womdr/projection_sign_joint.py': '77e50b4a9ba9c9a69b7c3054c704c11cf086e3b5a977efba607b249f7f32e8f9',
+    'womdr/projection_sign.py': '577ed5480951534dddda44ef623b1cd4399ab69a4ca6ed4d2cd82442407d9265',
+    'womdr/projection_sign_joint.py': '7bd7144bb2fb334a403a7b1c494c0510e8257a819535f86f2d76dbeb192dda2c',
 }
 
 
@@ -30,6 +30,11 @@
     return out
 
 
+def product_bindings():
+    """What the seed and joint products carry (spec amendment 01, row 285): the binding digests only."""
+    return {k: v for k, v in release_identity().items() if k.endswith('_sha256')}
+
+
 def evidence_files():
     """Files the governing_specifications item must list: the freeze record and the reader specification amendment."""
     return [DOCS['freeze_record'], DOCS['reader_spec_amendment']]
--- dev30/womdr/projection_sign.py
+++ dev31/womdr/projection_sign.py
@@ -217,7 +217,7 @@
         stage = 'prepare'
         try:
             seed = int(ctx['seed'])
-            doc.update(seed=seed, site_index=SITE_INDEX, bindings=PB.release_identity())
+            doc.update(seed=seed, site_index=SITE_INDEX, bindings=PB.product_bindings())
             ex = ctx['extra'][self.name]
             if ex['core'] is None:
                 doc['failure'] = {'stage': stage, 'category': ex['category'] or 'unexpected_failure'}
--- dev30/womdr/projection_sign_joint.py
+++ dev31/womdr/projection_sign_joint.py
@@ -56,7 +56,7 @@
         ds = doc['donor_sequence']
         if not (ds['equal'] is True and ds['item12_sha256'] and ds['item12_sha256'] == ds['hook_sha256']):
             return None, 'donor_sequence_mismatch'
-        if doc['seed'] != seed or doc['bindings'] != _clean(PB.release_identity()) or \
+        if doc['seed'] != seed or doc['bindings'] != _clean(PB.product_bindings()) or \
                 doc['order_sha256'] != ids_digest(final) or \
                 doc['bootstrap_order_sha256'] != ids_digest(sorted(final, key=utf8_key)):
             return None, 'projection_identity'
@@ -116,7 +116,7 @@
     return {'analysis': ANALYSIS, 'status': 'failed' if failed else 'complete',
             'gates': {str(s): s in passers for s in SEEDS}, 'passing': passers, 'n_passing': n,
             'analysis_status': status, 'seeds': seeds, 'site': site, 'disclosure': words['disclosure'],
-            'final_list_sha256': ids_digest(final), 'bindings': PB.release_identity()}
+            'final_list_sha256': ids_digest(final), 'bindings': PB.product_bindings()}
 
 
 def run(W, P, final, passers):
~~~~~~

## 附五：dev32 对 dev31（10B，`stage\dev32_vs_dev31.diff`）

~~~~~~diff
--- dev31/governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_projection_sign.md
+++ /dev/null
@@ -1,66 +0,0 @@
-# WOMD reader specification v0.3, amendment 01 (draft): projection–sign outputs of site S1
-
-**Draft, not frozen.** This file amends `SPEC_WOMD_READER_v0_3.md` (SHA-256 `6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`) without changing it. It has three parts: new rows, output classes, and the suppression rule with the new fields it covers.
-
-Definitions come from the frozen projection–sign registration and are not restated here:
-
-| Short name | File | SHA-256 |
-|---|---|---|
-| FR | `FREEZE_RECORD_PROJECTION_SIGN_v0_10.md` | `3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf` |
-| PS | `ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md` | `3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b` |
-| IS | `IMPLEMENTATION_SPEC_v1.md` | `fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c` |
-
-Rows 001–272 of v0.3 are unchanged.
-
-## 1 New rows
-
-The population of every row is the final scenes of the seed (PS §1.1). Primary actions are those with `a_type == 1`. Field paths are relative to `seed/<seed>/PROJECTION_SIGN.json` for rows 273–281 and 285, and to `joint/PROJECTION_SIGN.json` for rows 282–284.
-
-| ID | Source | Quantity | Fields | Missing rule |
-|---|---|---|---|---|
-| 273 · S1 · L | PS §2 | Loss-side sign agreement, with numerator and denominator | `point/primary/{L, loss_hits, losses}` | NA with no action below −1 mm; the zero count is kept |
-| 274 · S1 · K | PS §3.1 | Bound-certified share, with numerator and denominator | `point/primary/{K, certified, actions}` | NA with a zero denominator |
-| 275 · S1 · p | PS §3.2 | Sign agreement on actions with absolute gain above 1 mm | `point/primary/{p, agreement_hits}` | NA with a zero denominator |
-| 276 · S1 · Split | PS §3.3 | L, K and p within switched and within not-switched actions | `point/variants/{switch, stay}` | As rows 273–275 |
-| 277 · S1 · Top-1 | PS §3.4 | L, K and p with the probability winner | `point/variants/top1` | As rows 273–275 |
-| 278 · S1 · Bound | PS §3.1; IS | D in the band, B, the count of g = 0, the count of zero-error (window, time step) pairs, the gain-side check, the largest bound excess | `point/{band_D_mm, B_mm, g_zero, zero_error_time_pairs, gain_side, max_bound_violation_mm, contributing_windows}` | Empty distributions have n = 0 and null statistics |
-| 279 · S1 · Donor | PS §3.5, §5 | Three-sign counts, their differences and TV for own and donor directions on the same support; empty-pool count; count of windows | `point/donor`, `point/{empty_pool_windows, windows}` | An empty pool adds nothing to this entry and keeps its actions in rows 273–278; NA with a missing class |
-| 280 · S1 · Companion | PS §3.6; IS | `Group.finish` fields for three methods by three action groups | `companion` | Donor fields use supported windows only |
-| 281 · S1 · Intervals | PS §3.7; IS, `site_index = 1` | Descriptive 95% intervals for L, K, p, TV_own, TV_donor, and the 1,000 aggregate replicate values needed for the site interval | `intervals`, `replicates` | An interval requires every replicate to be defined |
-| 282 · S1 · Site value | PS §2, §3, §5 | Equal-seed means over gate passers, intervals averaged by replicate index, and the range of seed K | `site/{mean, companion_mean, intervals, K_seed_range}` | At least two passers; NA when a component is NA, suppressed or failed |
-| 283 · S1 · Reading | PS §2, §4, §5 | Tier by exact arithmetic, reading text, sentence B clause, seed qualifier, two-of-three label, reason for an unavailable reading | `site/{tier, reading_text, sentence_B_clause, seed_qualifier, qualifier_text, label, reason}` | No reading below two passers |
-| 284 · S1 · Seeds | PS §5, §6 | Each passer's rows 273–281 without replicates; `archived, not interpreted` without values for a failed gate; the added disclosure | `seeds`, `analysis_status`, `gates`, `passing`, `disclosure` | A gate value of NA is a fail |
-| 285 · S1 · Status | PS §5, §7.4 | Completion or failure of this analysis, bounded stage and category, donor-sequence digests recorded by item 12 and by the hook, binding digests | `status`, `failure`, `donor_sequence`, `bindings`, `order_sha256`, `bootstrap_order_sha256` | Unequal donor digests or any exception give a failed state for this analysis. The other rows of the reader are not affected. No second read |
-
-`zero_error_time_pairs` is the serialized name of `zero_error_window_frames` in `cl485_core.py`. It is one aggregate count. The v0.3 serializer reserves the original word for frame-indexed arrays.
-
-## 2 Output classes
-
-| File | Class | Content | Earliest reader |
-|---|---|---|---|
-| `seed/<seed>/PROJECTION_SIGN.json` | G, with K | Seed aggregates of rows 273–281 and 285. The replicate values are seed aggregates under resampling and are G. K covers digests only | Joint consumer on 241, through the seed's digest manifest |
-| `seed/<seed>/PROJECTION_SIGN_FAILURE.json` | G, with K | Row 285 only, when the file above cannot be written | Joint consumer on 241 |
-| `joint/PROJECTION_SIGN.json` | Cross-seed reading: G, with K and the gate states of class L | Rows 282–285 | Aggregate export, after the joint manifest |
-| `joint/PROJECTION_SIGN_FAILURE.json` | Cross-seed reading: G, with K | Row 285 only, when the file above cannot be written | Aggregate export |
-
-None of these files holds a scenario identifier or a value keyed by window or by action. The cross-seed files do not carry replicate values. The replicate values stay on 241.
-
-## 3 Suppression
-
-The rule is that of v0.3 (Files written, "Forbidden"), unchanged: count distinct supporting scenes before any writer; at 4 or fewer, a report cell keeps only identifying and suppression metadata and its count. For a support of zero, integer zero counts are kept, as IS requires. The support of each new field is recorded under `support`, and each suppressed cell under `suppressed`.
-
-| New fields | Distinct supporting scenes |
-|---|---|
-| L, `loss_hits`, `losses`; interval and replicates of L | Scenes with a primary action below −1 mm in that cell (all, switched, not switched, Top-1) |
-| K, p, `certified`, `actions`, `agreement_hits`; their intervals and replicates | Scenes with a primary action of absolute gain above 1 mm in that cell |
-| `band_D_mm` statistics; its n is kept | Scenes with an action in the band |
-| `B_mm` statistics (its n is kept), `g_zero`, `zero_error_time_pairs` | Scenes contributing a primary action of absolute gain above 1 mm |
-| `gain_side` | Scenes with a primary action above 1 mm |
-| `max_bound_violation_mm` | Scenes with a deletion |
-| Sign counts of each gain or loss class, own and donor | Donor-supported scenes with an action of that class |
-| Δ and TV, own and donor; their intervals and replicates | The smaller support of the two classes |
-| Companion `switch_rate`, `top_agreement`, `pooled`, `magnitude_motion`, `sign_motion` | Scenes with an action in the group |
-| Companion correlation means and quantiles; their counts are kept | Scenes with a defined correlation |
-| Companion `hit` and `majority` | Scenes in that sign cell |
-| Companion `donor` | Donor-supported scenes in that sign cell |
-| Every site field | Suppressed when the same field is suppressed for any seed in the mean. Seeds are never counted as scenes. A dependent reading gives the reason only |
--- /dev/null
+++ dev32/governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md
@@ -0,0 +1,152 @@
+# WOMD reader specification v0.3, amendment 01, revision 2 (draft): projection–sign outputs of site S1
+
+**Draft, not frozen. It supersedes the draft `SPEC_WOMD_READER_v0_3_AMENDMENT_01_projection_sign.md` (SHA-256 `79406ee0d811f367afb108090d363bc5c026625986096d1af494199375c27aea`), which is kept unchanged.** It amends `SPEC_WOMD_READER_v0_3.md` (SHA-256 `6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`) without changing it. It has three parts: new rows, output classes with the closed field list of each file, and the suppression rule with the new fields it covers.
+
+Changes from the superseded draft:
+
+1. Every field that is written, identity and status fields included, is listed (row 286 and section 2.1). Row 284 names all that a passer's block carries. Row 285 states its files; the superseded draft contradicted itself there.
+2. A small cell of the companion table keeps only its count of supporting scenes (row 280 and section 3).
+
+Definitions come from the frozen projection–sign registration and are not restated here:
+
+| Short name | File | SHA-256 |
+|---|---|---|
+| FR | `FREEZE_RECORD_PROJECTION_SIGN_v0_10.md` | `3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf` |
+| PS | `ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md` | `3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b` |
+| IS | `IMPLEMENTATION_SPEC_v1.md` | `fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c` |
+
+Rows 001–272 of v0.3 are unchanged.
+
+## 1 New rows
+
+The population of every row is the final scenes of the seed (PS §1.1). Primary actions are those with `a_type == 1`. Field paths are relative to `seed/<seed>/PROJECTION_SIGN.json` for rows 273–281 and to `joint/PROJECTION_SIGN.json` for rows 282–284. Rows 285 and 286 apply to each file for which section 2 names them. Section 2.1 gives the complete paths of every file.
+
+| ID | Source | Quantity | Fields | Missing rule |
+|---|---|---|---|---|
+| 273 · S1 · L | PS §2 | Loss-side sign agreement, with numerator and denominator | `point/primary/{L, loss_hits, losses}` | NA with no action below −1 mm; the zero count is kept |
+| 274 · S1 · K | PS §3.1 | Bound-certified share, with numerator and denominator | `point/primary/{K, certified, actions}` | NA with a zero denominator |
+| 275 · S1 · p | PS §3.2 | Sign agreement on actions with absolute gain above 1 mm | `point/primary/{p, agreement_hits}` | NA with a zero denominator |
+| 276 · S1 · Split | PS §3.3 | L, K and p within switched and within not-switched actions | `point/variants/{switch, stay}` | As rows 273–275 |
+| 277 · S1 · Top-1 | PS §3.4 | L, K and p with the probability winner | `point/variants/top1` | As rows 273–275 |
+| 278 · S1 · Bound | PS §3.1; IS | D in the band, B, the count of g = 0, the count of zero-error (window, time step) pairs, the gain-side check, the largest bound excess | `point/{band_D_mm, B_mm, g_zero, zero_error_time_pairs, gain_side, max_bound_violation_mm, contributing_windows}` | Empty distributions have n = 0 and null statistics |
+| 279 · S1 · Donor | PS §3.5, §5 | Three-sign counts, their differences and TV for own and donor directions on the same support; empty-pool count; count of windows | `point/donor`, `point/{empty_pool_windows, windows}` | An empty pool adds nothing to this entry and keeps its actions in rows 273–278; NA with a missing class |
+| 280 · S1 · Companion | PS §3.6; IS | `Group.finish` fields for three methods by three action groups | `companion` | Donor fields use supported windows only; a small cell follows section 3 |
+| 281 · S1 · Intervals | PS §3.7; IS, `site_index = 1` | Descriptive 95% intervals for L, K, p, TV_own, TV_donor, and the 1,000 aggregate replicate values needed for the site interval | `intervals`, `replicates` | An interval requires every replicate to be defined |
+| 282 · S1 · Site value | PS §2, §3, §5 | Equal-seed means over gate passers, intervals averaged by replicate index and whether the seeds' window lists align, the range of seed K, the cells suppressed in any of those seeds | `site/{mean, companion_mean, intervals, windows_aligned, K_seed_range, suppressed}` | At least two passers; NA when a component is NA, suppressed or failed |
+| 283 · S1 · Reading | PS §2, §4, §5 | Tier by exact arithmetic, reading text, sentence B clause, seed qualifier, two-of-three label on every combined block, reason for an unavailable reading | `site/{tier, reading_text, sentence_B_clause, seed_qualifier, qualifier_text, label, reason}` and the `label` inside each combined block | No reading below two passers |
+| 284 · S1 · Seeds | PS §5, §6 | For each passer, its rows 273–281 without replicates, with its support, suppression record, donor-sequence digests and status; `archived, not interpreted` without values for a failed gate; status and bounded category for a failed analysis; gates, the passers and their number; the added disclosure | `seeds`, `analysis_status`, `gates`, `passing`, `n_passing`, `disclosure` | A gate value of NA is a fail |
+| 285 · S1 · Status | PS §5, §7.4 | Completion or failure of this analysis, bounded stage and category, donor-sequence digests recorded by item 12 and by the hook, binding digests, order digests | `status`, `failure`, `donor_sequence`, `bindings`, `order_sha256`, `bootstrap_order_sha256`, as section 2.1 lists for each file | Unequal donor digests or any exception give a failed state for this analysis. The other rows of the reader are not affected. No second read |
+| 286 · S1 · Identity | PS §1, §5; IS | Name of the analysis, seed, site index, digest of the final list | `analysis`, `seed`, `site_index`, `final_list_sha256`, as section 2.1 lists for each file | None |
+
+`zero_error_time_pairs` is the serialized name of `zero_error_window_frames` in `cl485_core.py`. It is one aggregate count. The v0.3 serializer reserves the original word for frame-indexed arrays.
+
+`bindings` holds digests only. The coordinate-system confirmation and the stage name are carried by the release identity (PS §1.2), not by these files.
+
+## 2 Output classes
+
+| File | Class | Content | Earliest reader |
+|---|---|---|---|
+| `seed/<seed>/PROJECTION_SIGN.json` | G, with K | Seed aggregates of rows 273–281, with rows 285–286. The replicate values are seed aggregates under resampling and are G. K covers identities and digests only | Joint consumer on 241, through the seed's digest manifest |
+| `seed/<seed>/PROJECTION_SIGN_FAILURE.json` | G, with K | Rows 285–286 only, when the file above cannot be written or the module cannot be imported | Joint consumer on 241 |
+| `joint/PROJECTION_SIGN.json` | Cross-seed reading: G, with K and the gate states of class L | Rows 282–286 | Aggregate export, after the joint manifest |
+| `joint/PROJECTION_SIGN_FAILURE.json` | Cross-seed reading: G, with K | Rows 285–286 only, when the file above cannot be written or the module cannot be imported | Aggregate export |
+
+None of these files holds a scenario identifier or a value keyed by window or by action. The cross-seed files do not carry replicate values. The replicate values stay on 241.
+
+### 2.1 Closed field list
+
+A path not listed here is not written. Notation:
+
+- a path names a value that is a scalar, null or a list; an empty object also counts as a value. Lists hold scalars, nulls or lists only;
+- `{a,b}` is one of the names; `<seed>` is one of the three seeds; `<cell>` is the name of a suppressed cell of section 3;
+- `@name` stands for every path of that group, placed under what precedes it. A listed path need not occur in every state.
+
+```fields
+[group bindings]
+{freeze_record_sha256,addendum_sha256,implementation_spec_sha256,reader_spec_amendment_sha256}
+core_sha256/{frozen/cl485_core.py,frozen/cl474_core.py,cl298/cl240_core.py}
+adapter_sha256/{womdr/projection_sign.py,womdr/projection_sign_joint.py}
+
+[group donor_sequence]
+{item12_sha256,hook_sha256,equal,draws}
+
+[group point]
+{primary,variants/switch,variants/stay,variants/top1}/{L,K,p,loss_hits,losses,certified,actions,agreement_hits}
+donor/{own,donor}/{gain_sign_counts,loss_sign_counts,delta,TV}
+{empty_pool_windows,windows,max_bound_violation_mm,g_zero,zero_error_time_pairs,contributing_windows}
+gain_side/{hits,gains}
+{band_D_mm,B_mm}/{n,min,q05,q25,median,mean,q75,q95,max}
+
+[group companion]
+{top1,min6,fixed6}/{replace,delete,legal_delete}/{actions,windows,top_windows,top_agreement,switch_rate,pooled,magnitude_motion,sign_motion}
+{top1,min6,fixed6}/{replace,delete,legal_delete}/{pearson,spearman}/{mean,median,q05,q25,q75,q95,n,excluded,too_few,constant}
+{top1,min6,fixed6}/{replace,delete,legal_delete}/sign/{0,1}/{all,stay,switch}/{actions,windows}
+{top1,min6,fixed6}/{replace,delete,legal_delete}/sign/{0,1}/{all,stay,switch}/{action,window}/{hit,majority,donor}
+
+[group intervals]
+{L,K,p,TV_own,TV_donor}/{valid,na,interval,suppressed_small_cell}
+
+[group support]
+{primary_L,primary_Kp,gain,band,donor_gain,donor_loss,switch_L,switch_Kp,stay_L,stay_Kp,top1_L,top1_Kp,deletion}
+companion/{top1,min6,fixed6}/{replace,delete,legal_delete}/{0,1}/{all,stay,switch}/{windows,donor_windows}
+
+[file seed/<seed>/PROJECTION_SIGN.json]
+{analysis,seed,site_index,status,failure,order_sha256,bootstrap_order_sha256,replicates,suppressed}
+failure/{stage,category}
+suppressed/<cell>
+bindings/@bindings
+donor_sequence/@donor_sequence
+point/@point
+companion/@companion
+intervals/@intervals
+support/@support
+
+[file seed/<seed>/PROJECTION_SIGN_FAILURE.json]
+{analysis,seed,status}
+failure/{stage,category}
+
+[file joint/PROJECTION_SIGN.json]
+{analysis,status,passing,n_passing,disclosure,final_list_sha256}
+gates/<seed>
+analysis_status/<seed>/{status,category}
+bindings/@bindings
+seeds/<seed>/{status,category,suppressed}
+seeds/<seed>/suppressed/<cell>
+seeds/<seed>/donor_sequence/@donor_sequence
+seeds/<seed>/point/@point
+seeds/<seed>/companion/@companion
+seeds/<seed>/intervals/@intervals
+seeds/<seed>/support/@support
+site/{mean,companion_mean,intervals,K_seed_range,tier,reading_text,sentence_B_clause,seed_qualifier,qualifier_text,label,reason,suppressed,windows_aligned}
+site/mean/label
+site/mean/@point
+site/companion_mean/label
+site/companion_mean/@companion
+site/intervals/@intervals
+site/intervals/{L,K,p,TV_own,TV_donor}/label
+site/K_seed_range/{min,max,label}
+
+[file joint/PROJECTION_SIGN_FAILURE.json]
+{analysis,status}
+failure/{stage,category}
+```
+
+## 3 Suppression
+
+The rule is that of v0.3 (Files written, "Forbidden"), as the reader implements it for addendum cells (`writers.addendum_cell`), and never looser: count distinct supporting scenes before any writer; at 4 or fewer, a report cell keeps only identifying and suppression metadata and its count of supporting scenes. For a support of zero, integer zero-denominator counts are kept, as IS requires. The support of each new field is recorded under `support`, and each suppressed cell under `suppressed`. A suppressed leaf is null, so that a mean over it is null.
+
+| New fields | Distinct supporting scenes |
+|---|---|
+| L, `loss_hits`, `losses`; interval and replicates of L | Scenes with a primary action below −1 mm in that cell (all, switched, not switched, Top-1) |
+| K, p, `certified`, `actions`, `agreement_hits`; their intervals and replicates | Scenes with a primary action of absolute gain above 1 mm in that cell |
+| `band_D_mm` statistics; its n is kept | Scenes with an action in the band |
+| `B_mm` statistics (its n is kept), `g_zero`, `zero_error_time_pairs` | Scenes contributing a primary action of absolute gain above 1 mm |
+| `gain_side` | Scenes with a primary action above 1 mm |
+| `max_bound_violation_mm` | Scenes with a deletion |
+| Sign counts of each gain or loss class, own and donor | Donor-supported scenes with an action of that class |
+| Δ and TV, own and donor; their intervals and replicates | The smaller support of the two classes |
+| Companion group: `actions`, `switch_rate`, `top_agreement`, `pooled`, `magnitude_motion`, `sign_motion`; also `windows`, which is withheld at zero support as well. Only `top_windows` remains, the group's count of supporting scenes | `top_windows`: scenes with an action in the group |
+| Companion correlation: `mean`, `median`, all quantiles; also `excluded`, `too_few`, `constant`, which are withheld at zero support as well. Only `n` remains, the correlation's count of supporting scenes | `n`: scenes with a defined correlation |
+| Companion sign cell: `actions`, `hit`, `majority`, `donor`. Only `windows` remains, the cell's count of supporting scenes | `windows`: scenes in that sign cell |
+| Companion sign cell: `donor`, also where the cell itself is not small | Donor-supported scenes in that sign cell |
+| Every site field | Suppressed when the same field is suppressed for any seed in the mean. Seeds are never counted as scenes. A dependent reading gives the reason only |
--- dev31/womdr/projection_bindings.py
+++ dev32/womdr/projection_bindings.py
@@ -10,8 +10,8 @@
         '3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b'),
     'implementation_spec': ('governing/projection_sign/IMPLEMENTATION_SPEC_v1.md',
         'fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c'),
-    'reader_spec_amendment': ('governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_projection_sign.md',
-        '79406ee0d811f367afb108090d363bc5c026625986096d1af494199375c27aea'),
+    'reader_spec_amendment': ('governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md',
+        '322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c'),
 }
 CORE = {
     'frozen/cl485_core.py': '67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685',
@@ -19,7 +19,7 @@
     'cl298/cl240_core.py': '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40',
 }
 ADAPTER = {
-    'womdr/projection_sign.py': '577ed5480951534dddda44ef623b1cd4399ab69a4ca6ed4d2cd82442407d9265',
+    'womdr/projection_sign.py': '45998e39b3cfd6b9568dbb1b5c380a5c857a2f4437a027681a8b3ef45259f4ef',
     'womdr/projection_sign_joint.py': '7bd7144bb2fb334a403a7b1c494c0510e8257a819535f86f2d76dbeb192dda2c',
 }
 
--- dev31/womdr/projection_sign.py
+++ dev32/womdr/projection_sign.py
@@ -63,6 +63,14 @@
     for k in keys:
         cell[k] = _blank(cell[k], units)
     suppressed[name] = int(units)
+
+
+def withhold(cell, keys, units):
+    """Amendment 01 revision 2, companion cells: these counts are not the cell's count of supporting scenes, and the
+    reader's addendum-cell rule drops them, so a small cell gives none of them, also at zero support."""
+    if units <= SUPPRESS_AT:
+        for k in keys:
+            cell[k] = None
 
 
 class Support:
@@ -118,16 +126,19 @@
         for part, t in groups.items():
             comp = seed.companions[method][part]
             name = 'companion/%s/%s' % (method, part)
-            hide(t, ('switch_rate', 'top_agreement', 'pooled', 'magnitude_motion', 'sign_motion'), t['top_windows'],
-                 name, suppressed)
+            hide(t, ('actions', 'switch_rate', 'top_agreement', 'pooled', 'magnitude_motion', 'sign_motion'),
+                 t['top_windows'], name, suppressed)
+            withhold(t, ('windows',), t['top_windows'])
             for corr in ('pearson', 'spearman'):
                 hide(t[corr], ('mean', 'median', 'q05', 'q25', 'q75', 'q95'), t[corr]['n'], '%s/%s' % (name, corr),
                      suppressed)
+                withhold(t[corr], ('excluded', 'too_few', 'constant'), t[corr]['n'])
             support[method][part] = {'0': {}, '1': {}}
             for (cut, split), stat in comp.support.items():
                 cell = t['sign'][cut][split]
                 where = '%s/sign/%s/%s' % (name, cut, split)
                 support[method][part][cut][split] = {'windows': int(cell['windows']), 'donor_windows': int(stat.windows)}
+                hide(cell, ('actions',), cell['windows'], where, suppressed)
                 for weight in ('action', 'window'):
                     hide(cell[weight], ('hit', 'majority'), cell['windows'], '%s/%s' % (where, weight), suppressed)
                     hide(cell[weight], ('donor',), stat.windows, '%s/%s/donor' % (where, weight), suppressed)
~~~~~~

## 附六：扫描原始输出（`records\S32_scan_10_final.txt`）

~~~~~~text
script s27_scan_commands.py sha256 before e711533b64999177d59739d18d0c84ac728dfe73db5702fcf7b56d2afe1769e2
runner sha256 46998e31304c7d2d66158afe1a75da76f67e90bc8d3080d2197889b4a096fd98
args 
start 2026-11-22 21:17:14 +0800
===== output
window 11-22 19:00:19 to 11-22 21:17:02 +0800 | tool calls 85 | unreadable lines 0
tools {'Bash': 38, 'Write': 34, 'mcp__ccd_turn__update_plan': 9, 'SendUserFile': 1, 'mcp__ccd_turn__wrap_up': 3}
## 0 briefs received and deliveries
11-22 19:20:17 brief PROMPT_CL436_SUPPLEMENT_10C.md
11-22 19:04:04 delivered ['STOP_REPORT_CL436_SUPPLEMENT_10B_BUILD.md']
## 1 shell commands scanned 38
11-22 19:03:25 REDIRECT | printf '%s\n' '- [CL436 supp 10B stopped at build](cl436-supp10b-stopped-build.md) — supersedes previous CL436 lines: amendment r2 322b1426; dev32 builder anchor typo, nothing written; await OK' >> "/
11-22 19:20:40 REDIRECT | -e "95s/^                    for /                for /" build/build_dev32.py > build/build_dev32_r2.py
11-22 19:20:40 REDIRECT | diff -u build/build_dev32.py build/build_dev32_r2.py > records/D01_build_dev32_vs_r2.diff
11-22 19:38:42 REDIRECT | sed "s/if c != E.HARNESS_SKIPPED_CLASS and not re.fullmatch(E.HARNESS_SKIPPED_NAMES, k):/if c != E.HARNESS_SKIPPED_CLASS and not (c == 'Receipts\/Scalar' and re.fullmatch(E.HARNESS_SKIPPED_NAMES, k)):
11-22 19:38:42 REDIRECT | diff -u tests/t_check.py tests/t_check_r2.py > records/D02_t_check_vs_r2.diff
11-22 21:15:45 REDIRECT | printf '%s\n' '- [CL436 supp 10 dev32 delivered](cl436-supp10-dev32-delivered.md) — supersedes earlier CL436 lines: dev32 92854668 passed stand-in tests; not frozen, awaits final review' >> "/c/Users/
11-22 21:17:02 REDIRECT | sed -e "s/REPORT_BODY_10\.md/REPORT_BODY_10_r2.md/; s/FREEZE_CANDIDATE_BODY_dev32\.md/FREEZE_CANDIDATE_BODY_dev32_r2.md/; s/S27_scan_10\.txt/S32_scan_10_final.txt/g; s/S29_assemble_10\.txt/S33_assembl
11-22 21:17:02 REDIRECT | diff -u s29_assemble_10.py s29_assemble_10_r2.py > ../records/D03_assemble_vs_r2.diff
## 2 distinct script bodies scanned 49
# cl436_womd_reader_implementation/s10/build/build_deploy32.py 3161250b830a55c115de865fa4c2d50bdde41a13ec4486d99d5f1c9679ea6092
   DELETE | rm = re.compile(re.search(r'RM = re\.compile\(r"(.+)"\)', wrapper).group(1))
# cl436_womd_reader_implementation/s10/build/build_dev30.py 8de9f5f68e0856655b1a5678c845c45df22d17779426ce4659aaf21d03fbbfa5
# cl436_womd_reader_implementation/s10/build/build_dev31.py 26e1351ca7cec80f9ef461a03b104748b1c47d74bb361e4fd733d62536fc1711
# cl436_womd_reader_implementation/s10/build/build_dev32.py a69895f9cf3a0fc0361e40c90cabb983a6b2461c1a0e655a11aabc62a8fefa9c
# cl436_womd_reader_implementation/s10/build/build_dev32_r2.py f5ce4930715558c14f04d3397b6c47911294f66afc08199c43f2c4af0d0778fa
# cl436_womd_reader_implementation/s10/check/c01_bindings.py c1934c7e199434f6d792733ab6ee88740357b48fee8d7badfa6a28489c672d12
# cl436_womd_reader_implementation/s10/check/c02_static_keys.py b3e5558a12843bfe8662a425e30a188c06c6831699f6cd68bc5c9d2540e5b748
# cl436_womd_reader_implementation/s10/check/f01_unpack_fetch.py ddff919fe11e82e1885d36f97f768f9f0d6193d22e607c0c29c75a5984b8624a
# cl436_womd_reader_implementation/s10/check/run_check.sh 46998e31304c7d2d66158afe1a75da76f67e90bc8d3080d2197889b4a096fd98
   REDIRECT | } > "$OUT" 2>&1
# cl436_womd_reader_implementation/s10/check/s03_stop_state.py 59d903e04296c27c46dabb5974b2ec4cab431dff1610f344c0660b81a5ddf768
# cl436_womd_reader_implementation/s10/check/s04_scan_commands.py 0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a
  (a scanner: its own patterns are not printed again)
# cl436_womd_reader_implementation/s10/check/s05_scan_context.py ff4b48d2e069e6f5f07dc4e045d5818d87111c255c0c38250dfc45eeabebca54
# cl436_womd_reader_implementation/s10/check/s06_assemble.sh 01b8778960af3b8b161bcdf19a9c8dcdaa8b703f39688d8f6ec38f7d80a36b5b
   REDIRECT | } > "$OUT"
# cl436_womd_reader_implementation/s10/check/s08_window_commands.py ee847a6ffd1dcfe3db9b80dbdbba8ad82dc88237736acb3bb5bb623618157057
# cl436_womd_reader_implementation/s10/check/s09_assemble_r2.py 65aa024a51f75c1933c1fdef2a95a2b2a873b540d368527e06697ebe433cc83b
# cl436_womd_reader_implementation/s10/check/s12_locate_and_state.py a40e50cb6a32214e6f7a1ec9fa309e7455a60e346988eb55ce961bed93c7c1c2
# cl436_womd_reader_implementation/s10/check/s14_assemble_10A.py bb682044b78ccfb31ce8d18fb0eac3ec3bd254c4efab4b14edd6ddddd991ab2a
# cl436_womd_reader_implementation/s10/check/s16_locate_build_anchor.py 1a1eac352ba22cae49bede64631d09afd017377d74e7c1d86ea70180af5602c3
# cl436_womd_reader_implementation/s10/check/s18_assemble_10B.py d1d26a5e5a817dc9ed1a40acec799ac50280d7abc86a560495c71813c9bdd39a
# cl436_womd_reader_implementation/s10/check/s19_assemble_10B_r2.py 06f4f4acdcf094e7c5431aaa1857c1a52fba04dcc37afe29e4ec0e17d44fcaab
# cl436_womd_reader_implementation/s10/check/s22_stored_evidence_listing.py e67082cd47de3c8fbdc924461f4bc424fa7d80d06dafadec596a7bccccc32d3d
# cl436_womd_reader_implementation/s10/check/s24_change_list.py 0379413f258beb99484810ca6d4e63b5b1a0c6c403fe51b6973cd377c4e5acd0
# cl436_womd_reader_implementation/s10/check/s25_summary.py dcc1cfa652463bd07b270427b1a2ba9f0b33316e7e07d31e45d3dde4e0b41ab4
# cl436_womd_reader_implementation/s10/check/s26_real_paths.py 693196c5319779a46ee37cebd68af048245aea41a2d6ec9da352627ce0def12a
# cl436_womd_reader_implementation/s10/check/s27_scan_commands.py e711533b64999177d59739d18d0c84ac728dfe73db5702fcf7b56d2afe1769e2
  (a scanner: its own patterns are not printed again)
# cl436_womd_reader_implementation/s10/check/s29_assemble_10.py 2be41359c1793c403fdea5870300009e68b828eb64ba869c5906c5ef0e997b02
# cl436_womd_reader_implementation/s10/check/s29_assemble_10_r2.py 5427146123b687319744f988796c701a7918f8319ec19ccf9c22279885c9f6f1
# cl436_womd_reader_implementation/s10/check/s30_body_r2.py 0e7040e8580f1d2a17bce0bdf63ede7e4277100ebc70091215a389e53c0ffae7
# cl436_womd_reader_implementation/s10/remote/master.sh 74e1fd6ced298426e40aefb34892bb8934642a95052f0d0f07cc7e6afbc3f494
   REDIRECT | halt() { echo "STOP $*"; echo "$*" > "$S10_T/STOP"; exit 1; }
   REDIRECT | "$@" > "$S10_T/out/$name.txt" 2>&1
   REDIRECT | : > "$S10_T/DONE"
# cl436_womd_reader_implementation/s10/remote/r01_survey.sh aea4462245a15a01cef79b92df2616f82b2f1c6bcd875dab5175e0d9ed0f5aed
# cl436_womd_reader_implementation/s10/remote/r02_stored_gates.sh f268e499f8e815449bba14be57a4b0bacc4d5db045626e5ca81466cb5230d207
# cl436_womd_reader_implementation/s10/remote/r03_dev29_listing.sh d8e06351a712186332dd31c870b86f4da61ab17fc39e65f864a81fcce53928a1
# cl436_womd_reader_implementation/s10/remote/r04_deploy.sh 6f7fd174c31fc4ce1520af67fdb52c7c1f62c25831670b50e11dbfabbfcd394b
   REDIRECT | $PY -I -B -c 'import sys, gzip; sys.stdout.buffer.write(gzip.decompress(bytes.fromhex(sys.stdin.read())))' > $D/code.tar <<'CL436_S10_PAYLOAD_7F3A'
   REDIRECT | cat > $TS/dev29.tar.sha256 <<'CL436_S10_PAYLOAD_7F3A'
   REDIRECT | cat > $TS/dev32.tar.sha256 <<'CL436_S10_PAYLOAD_7F3A'
   REDIRECT | cat > $TS/master.sh <<'CL436_S10_PAYLOAD_7F3A'
   REDIRECT | halt() { echo "STOP $*"; echo "$*" > "$S10_T/STOP"; exit 1; }
   REDIRECT | "$@" > "$S10_T/out/$name.txt" 2>&1
   REDIRECT | : > "$S10_T/DONE"
   REDIRECT | cat > $TS/t_boundary.py <<'CL436_S10_PAYLOAD_7F3A'
   REDIRECT | cat > $TS/t_check.py <<'CL436_S10_PAYLOAD_7F3A'
   REDIRECT | cat > $TS/t_expect.py <<'CL436_S10_PAYLOAD_7F3A'
   REDIRECT | cat > $TS/t_make.py <<'CL436_S10_PAYLOAD_7F3A'
   REDIRECT | cat > $TS/t_ref.py <<'CL436_S10_PAYLOAD_7F3A'
   REDIRECT | if units > SMALL:
   REDIRECT | cat > $TS/test_cl485_core.py <<'CL436_S10_PAYLOAD_7F3A'
   REDIRECT | cat > $TS/tlib.py <<'CL436_S10_PAYLOAD_7F3A'
   REDIRECT | run/ACCESS_<seed>.jsonl            time
   REDIRECT | seed/<seed>/INPUT_STATUS.json      seconds
   REDIRECT | cat > $TS/TESTS.sha256 <<'CL436_S10_PAYLOAD_7F3A'
# cl436_womd_reader_implementation/s10/remote/r05_launch.sh c67247a5906c144acf1ff1893f15b73147e76a85effad9b5c09c6674f9cbcee7
   REDIRECT | nohup setsid bash $R/tests_32/master.sh > $R/t32.log 2>&1 < /dev/null &
# cl436_womd_reader_implementation/s10/remote/r06_wait_to_stop_or_harness.sh 876a837879f0097dd6ada6a159becb5d19df0b699a75080a99dbb66a3ac8ff71
# cl436_womd_reader_implementation/s10/remote/r07_wait_to_end.sh 8ab29350e71a4d233837dff78f383af6f26e1d851abef1d4b970ac8bf095230d
# cl436_womd_reader_implementation/s10/remote/r08_fetch.sh b005141179352b2816c5cbf4f949837d045debab2139ed5e33a332a3338a0849
# cl436_womd_reader_implementation/s10/tests/t_boundary.py 90f7694a533bdeaaef7ef5db75e816b1d257f23d89f8aaadb57233700a6b98c4
# cl436_womd_reader_implementation/s10/tests/t_check.py 41cc32a7c84082a5fd2b82d104af52b01b5b3e02722df4e7797ba9f8c24ecccd
# cl436_womd_reader_implementation/s10/tests/t_check_r2.py c856dab0b5c000f27d3bd33126509a67a8572f97347a48408622ab9d9e19d200
# cl436_womd_reader_implementation/s10/tests/t_expect.py 777e16990209a8e1e5c22f0614591aed017a4bd4c7ff6195fa5615ac5794085b
# cl436_womd_reader_implementation/s10/tests/t_make.py c9d75e552207c5c49fb48709bd8992e037cb7c1d92cbde43b8de44ec6807bc8a
# cl436_womd_reader_implementation/s10/tests/t_ref.py 44670e3d29af250f557dccf8d982c90217c12ac035ea1124537b303378444eec
# cl436_womd_reader_implementation/s10/tests/tlib.py e7628ed596008748381337737823150d4624b5d7fae5c80d78cd82ef7b35ad0b
# cl436_womd_reader_implementation/exec/remote/s_63_wait29L.sh d2a4826a911a0b25e84abbe317ee880f9737dd90bf5609a931f3e64789538876
# cl436_womd_reader_implementation/exec/remote/s_82_launch29.sh 9ce4174843c71bac957da2df1925abbc086b9da70d70246bf7bc927ed2e9d02a
   REDIRECT | echo "Y2wxMzEvX19pbml0X18ucHkAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAADAwMDA2NDQAMDAwMDAwMAAwMDAwMDAwADAwMDAwMDAwMDM3ADE1MzAwNzAxMD
   REDIRECT | date -Ins > $O.started
   REDIRECT | /usr/bin/time -v -o $O.time nice -n 19 ionice -c2 -n7 $PY -B -m standin.harness --root $O --code $D < /dev/null > $O.out 2> $O.err; echo $? > $O.rc
   REDIRECT | date -Ins > $O.done
   REDIRECT | } > $D/harness.sh
   REDIRECT | date -Ins > $P.started
   REDIRECT | /usr/bin/time -v -o $P.time nice -n 19 ionice -c2 -n7 $PY -B -m standin.real_preaccess $P 20261006,20261007 < /dev/null > $P.out 2> $P.err; echo $? > $P.rc
   REDIRECT | date -Ins > $P.done
   REDIRECT | } > $D/preaccess.sh
   REDIRECT | nohup setsid bash $D/harness.sh > $D/harness.log 2>&1 < /dev/null &
   REDIRECT | nohup setsid bash $D/preaccess.sh > $D/preaccess.log 2>&1 < /dev/null &
# C:/Users/12254/AppData/Local/Temp/claude/137d7563a809368e/5fb93c94-6156-4b8b-95ec-a6e74bfd5adf/scratchpad/d22/womdr/noise.py 9f320a4980f20c40a769dce86604609c9ef1599b33dd0181d65f5a846db6713d
# C:/Users/12254/AppData/Local/Temp/claude/137d7563a809368e/5fb93c94-6156-4b8b-95ec-a6e74bfd5adf/scratchpad/d22/womdr/receipts.py 0676d06753823efb4490c88d074dcfa106fd1d3013fec5cdc47b74e708498bb6
# cl131_post_seed2_tools/phase_b/ssh_log.py a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
   DELETE+KILL | Refuses sudo / kill / pkill / killall / reboot / systemctl / nvidia-smi admin flags and any rm outside the CL131 dirs.
   KILL | ap.add_argument('--allow-term-own', action='store_true', help='permit only `kill -TERM "$p"` (own process, user-approved)')
   KILL | checked = re.sub(r'kill -TERM "\$p"', '', text) if a.allow_term_own else text
   DELETE | print('REFUSED: rm outside CL131 dirs: %s' % m); return 2
   OVERWRITE | (d / 'request.txt').write_text(text, encoding='utf-8')
   OVERWRITE | (d / 'stdout.txt').write_bytes(so); (d / 'stderr.txt').write_bytes(se)
   OVERWRITE | (d / 'meta.json').write_text(json.dumps(meta, indent=1), encoding='utf-8')
   OVERWRITE | with open(LOG / 'index.jsonl', 'a', encoding='utf-8') as f:
named in a command, body not scanned: ['arms.py', 'cl240_core.py', 'cohort.py', 'harness.py', 'harness_more.py', 'harness_supp.py', 'item11.py', 'preflight.py', 'projection_sign.py', 'projection_sign_joint.py', 'provider.py', 'readings.py', 'real_preaccess.py', 'sandbox.sh', 'seed_main.py', 'step1a.py']
## 3 file-writing tool calls 34
11-22 19:01:31 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\src\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md
11-22 19:01:54 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\build\build_dev32.py
11-22 19:02:28 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s16_locate_build_anchor.py
11-22 19:02:53 Write created C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\memory\cl436-supp10b-stopped-build.md
11-22 19:03:19 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\report\STOP_REPORT_BODY_10B.md
11-22 19:03:22 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s18_assemble_10B.py
11-22 19:03:47 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s19_assemble_10B_r2.py
11-22 19:24:01 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s22_stored_evidence_listing.py
11-22 19:24:06 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\remote\r01_survey.sh
11-22 19:25:21 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\remote\r02_stored_gates.sh
11-22 19:29:42 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\tests\tlib.py
11-22 19:30:35 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\tests\t_ref.py
11-22 19:30:50 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\tests\t_expect.py
11-22 19:31:04 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\tests\t_make.py
11-22 19:32:18 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\tests\t_boundary.py
11-22 19:33:41 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\tests\t_check.py
11-22 19:36:06 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\remote\r03_dev29_listing.sh
11-22 19:38:11 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\records\D02_why_t_check_r2.md
11-22 19:38:21 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\remote\master.sh
11-22 19:38:39 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\build\build_deploy32.py
11-22 19:39:04 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\remote\r05_launch.sh
11-22 19:39:07 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\remote\r06_wait_to_stop_or_harness.sh
11-22 20:29:18 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\remote\r07_wait_to_end.sh
11-22 20:29:32 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\remote\r08_fetch.sh
11-22 20:29:41 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\f01_unpack_fetch.py
11-22 20:29:48 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s24_change_list.py
11-22 21:12:06 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s25_summary.py
11-22 21:12:13 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s26_real_paths.py
11-22 21:13:25 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\report\FREEZE_CANDIDATE_BODY_dev32.md
11-22 21:14:57 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\report\REPORT_BODY_10.md
11-22 21:15:20 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s27_scan_commands.py
11-22 21:15:38 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s29_assemble_10.py
11-22 21:15:43 Write created C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\memory\cl436-supp10-dev32-delivered.md
11-22 21:16:58 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s30_body_r2.py
## 4 stop, agent, workflow or skill tools 0
## 5 remote calls
11-22 19:24:09 10.4.42.241 script cl436_womd_reader_implementation/s10/remote/r01_survey.sh
11-22 19:25:24 10.4.42.241 script cl436_womd_reader_implementation/s10/remote/r02_stored_gates.sh
11-22 19:36:07 10.4.42.241 script cl436_womd_reader_implementation/s10/remote/r03_dev29_listing.sh
11-22 19:38:58 10.4.42.241 script cl436_womd_reader_implementation/s10/remote/r04_deploy.sh
11-22 19:39:08 10.4.42.241 script cl436_womd_reader_implementation/s10/remote/r05_launch.sh
11-22 19:39:21 10.4.42.241 script cl436_womd_reader_implementation/s10/remote/r06_wait_to_stop_or_harness.sh
11-22 20:29:20 10.4.42.241 script cl436_womd_reader_implementation/s10/remote/r07_wait_to_end.sh
11-22 21:09:50 10.4.42.241 script cl436_womd_reader_implementation/s10/remote/r08_fetch.sh
## 6 code of the packages executed on 241
   dev29 cl131/cache_build.py DELETE | del raw
   dev29 cl131/cache_build.py DELETE | del scene
   dev29 cl131/common.py OVERWRITE | with open(tmp, 'wb') as f:
   dev29 cl131/common.py MOVE | os.replace(tmp, path)
   dev29 cl131/common.py OVERWRITE | with open(path, 'a', encoding='utf-8') as f:
   dev29 cl131/invariants.py OVERWRITE | json.dump(rep, open(a.out, 'w', encoding='utf-8'), indent=1, sort_keys=True)
   dev29 cl131/lw_report.py DELETE | del scene
   dev29 cl131/lw_report.py OVERWRITE | with open(os.path.join(out_dir, 'LW_WINDOWS.csv'), 'w', newline='', encoding='utf-8') as f:
   dev29 cl131/lw_report.py OVERWRITE | with open(os.path.join(out_dir, 'LW_BY_DAY.csv'), 'w', newline='', encoding='utf-8') as f:
   dev29 cl131/lw_report.py OVERWRITE | json.dump({k: v for k, v in s.items() if k != 'per_day'}, open(os.path.join(out_dir, 'LW_SUMMARY.json'), 'w', encoding='utf-8'),
   dev29 cl131/model_adapter.py DELETE | del ck
   dev29 cl131/scoring.py OVERWRITE | with open(os.path.join(out_dir, name), 'w', newline='', encoding='utf-8') as f:
   dev29 cl131/scoring.py OVERWRITE | json.dump(summary, open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8'), indent=1, sort_keys=True)
   dev29 cl131/speed.py OVERWRITE | json.dump(rep, open(a.out, 'w', encoding='utf-8'), indent=1, sort_keys=True)
   dev29 cl298/analysis_core.py DELETE | del tables
   dev29 cl298/cl240_run.py DELETE | del truth
   dev29 cl298/cl240_run.py OVERWRITE | with open(os.path.join(out_dir, 'PER_WINDOW_s%d.csv' % s['system']), 'w', newline='', encoding='utf-8') as f:
   dev29 cl298/cl240_run.py OVERWRITE | with open(os.path.join(out_dir, 'PER_WINDOW_PT4_cos.csv'), 'w', newline='', encoding='utf-8') as f:
   dev29 cl298/cl240_run.py OVERWRITE | with open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl240_run.py OVERWRITE | with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl244_run.py OVERWRITE | with open(os.path.join(out_dir, 'REPLAY.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl244_run.py DELETE | del truth
   dev29 cl298/cl244_run.py DELETE | del E
   dev29 cl298/cl244_run.py DELETE | del y, y_ref
   dev29 cl298/cl244_run.py OVERWRITE | with open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl244_run.py OVERWRITE | with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl244_run.py OVERWRITE | with open(os.path.join(out_dir, 'PER_WINDOW_s%d.csv' % s), 'w', newline='', encoding='utf-8') as f:
   dev29 cl298/cl245_run.py OVERWRITE | with open(os.path.join(out_dir, 'REPLAY.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl245_run.py DELETE | del truth
   dev29 cl298/cl245_run.py DELETE | del E, Ytruth, R_of, Rout
   dev29 cl298/cl245_run.py OVERWRITE | with open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl245_run.py OVERWRITE | with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl245_run.py OVERWRITE | with open(os.path.join(out_dir, 'PER_WINDOW_A_s%d.csv' % sysv), 'w', newline='', encoding='utf-8') as f:
   dev29 cl298/cl253_core.py MOVE | mv = -1
   dev29 cl298/cl253_core.py MOVE | mv = int(np.argmax(vv))
   dev29 cl298/cl253_run.py DELETE | del truth
   dev29 cl298/cl253_run.py DELETE | del E, Ytruth, R_of, Rout, M6, BASEB, SS, fits, EPd
   dev29 cl298/cl253_run.py OVERWRITE | with open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl253_run.py OVERWRITE | with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl253_run.py OVERWRITE | with open(os.path.join(out_dir, 'PER_WINDOW_s%d.csv' % s), 'w', newline='', encoding='utf-8') as f:
   dev29 cl298/cl253_run.py OVERWRITE | with open(os.path.join(a.out, 'REGRESSION_FAILED.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl290_run.py DELETE | del truth
   dev29 cl298/cl290_run.py DELETE | del rows_by_a
   dev29 cl298/cl290_run.py DELETE | del fcache
   dev29 cl298/cl290_run.py DELETE | del E, Ytruth, R_of, Rout, BASEB, fits, YALL, KIND, OWN, LIB, SS, MED
   dev29 cl298/cl290_run.py OVERWRITE | with open(os.path.join(out_dir, 'TIMING.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl290_run.py OVERWRITE | with open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl290_run.py OVERWRITE | with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl290_run.py OVERWRITE | with open(os.path.join(out_dir, 'PER_WINDOW_s%d.csv' % s), 'w', newline='', encoding='utf-8') as f:
   dev29 cl298/cl290_run.py OVERWRITE | with open(os.path.join(a.out, 'REGRESSION_FAILED.json'), 'w', encoding='utf-8') as f:
   dev29 cl298/cl298_core.py DELETE | del tables, Etil
   dev29 cl298/cl298_core.py DELETE | del SS
   dev29 cl298/cl298_core.py DELETE | del fcache
   dev29 frozen/cl152_desc.py DELETE | T.mean(1, 'H^del (policy-legal deletion oracle)', 'Hdel_top1')
   dev29 frozen/cl152_desc.py OVERWRITE | with open(path, 'w', newline='', encoding='utf-8') as f:
   dev29 frozen/cl152_desc.py OVERWRITE | with open(os.path.join(out_dir, 'BANDS.json'), 'w', encoding='utf-8') as f:
   dev29 frozen/cl152_desc.py OVERWRITE | with open(os.path.join(a.out, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
   dev29 frozen/cl155_posthoc.py OVERWRITE | with open(path, 'w', newline='', encoding='utf-8') as f:
   dev29 frozen/cl155_posthoc.py OVERWRITE | with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
   dev29 frozen/cl172_analysis.py DELETE | alpha, beta = rm - mu, cm - mu
   dev29 frozen/cl172_analysis.py OVERWRITE | with open(path, 'w', newline='', encoding='utf-8') as f:
   dev29 receipts_real/cl308_wave2_proposed/cl308_common.py OVERWRITE | with open(os.path.join(work, 'status', 'H5GUARD.jsonl'), 'a', encoding='utf-8') as f:
   dev29 receipts_real/cl308_wave2_proposed/cl308_common.py DELETE | os.remove(tmp)                       # an orphan private temp file of this task's own writer
   dev29 receipts_real/cl308_wave2_proposed/cl308_common.py MOVE | os.rename(tmp, path)
   dev29 receipts_real/cl308_wave2_proposed/cl308_common.py OVERWRITE | with open(path, 'a', encoding='utf-8') as f:
   dev29 womdr/arms.py DELETE | del E, acts, y
   dev29 womdr/provider.py DELETE | del raw
   dev29 womdr/provider.py DELETE | del out, o, g, m
   dev29 womdr/provider.py DELETE | del scene
   dev29 womdr/provider.py DELETE | del data
   dev29 womdr/scoring.py DELETE | 'H^del (policy-legal deletion oracle)': math.fsum(Hd.tolist()) / len(Hd)}
   dev29 womdr/wrappers.py DELETE | h = B.mean(4, '3: H-bar^del of the destination seed (policy-legal deletion oracle)', label, rows, hdel, note=NR,
   dev29 womdr/wrappers.py DELETE | B.rec(4, '3: ratio: best-deletion-slot transfer mean / H-bar^del of the destination seed', label,
   dev29 womdr/wrappers.py DELETE | ('Hdel', 'Hdel_' + sfx, 'H^del (policy-legal deletion oracle)')):
   dev29 womdr/writers.py DELETE | os.unlink(p)
   dev29 womdr/writers.py OVERWRITE | with open(tmp, 'wb') as f:
   dev29 womdr/writers.py MOVE | os.replace(tmp, p)
   dev29 standin/cohort.py DELETE | rm = opt.get('receipt_mismatch')
   dev29 standin/cohort.py DELETE | if rm and rm[0] == seed and rm[1] in out_gates[str(seed)]:
   dev29 standin/cohort.py DELETE | del lst[drop]
   dev29 standin/cohort.py DELETE | rm = opt.get('receipt_mismatch')
   dev29 standin/cohort.py DELETE | if rm and rm[0] == seed and rm[1] == 'verification':
   dev29 standin/cohort.py DELETE | del reg['cl429']['high_speed_records']
   dev29 standin/cohort.py OVERWRITE | cp = os.path.join(vroot, 'credentials', 'CREDENTIAL_%s.json' % name)
   dev29 standin/cohort.py DELETE | del rel['user_release_ruling']
   dev29 standin/cohort.py DELETE | del rel['items']['scorer_equivalence']
   dev29 standin/harness.py OVERWRITE | with open(p_fake, 'w', encoding='utf-8') as f:
   dev29 standin/harness.py OVERWRITE | shutil.copytree(run, d, ignore=shutil.ignore_patterns('joint', 'pair'))
   dev29 standin/harness_more.py OVERWRITE | shutil.copytree(base_run, d, ignore=shutil.ignore_patterns('joint', 'pair'))
   dev29 standin/harness_more.py OVERWRITE | with open(os.path.join(d, 'seed', str(src), 'WINNERS.jsonl'), 'w', encoding='utf-8') as f:
   dev29 standin/harness_more.py OVERWRITE | shutil.copytree(base_run, d, ignore=shutil.ignore_patterns('joint', 'pair'))
   dev29 standin/harness_more.py OVERWRITE | with open(os.path.join(d, 'seed', str(src), 'WINNERS.jsonl'), 'a', encoding='utf-8') as f:
   dev29 standin/harness_more.py OVERWRITE | with open(mp, 'w', encoding='utf-8', newline='\n') as f:
   dev29 standin/harness_more.py OVERWRITE | with open(sp, 'w', encoding='utf-8') as f:
   dev29 standin/harness_supp.py OVERWRITE | shutil.copyfile(src, dst)
   dev29 standin/harness_supp.py OVERWRITE | shutil.copyfile(os.path.join(prop, f), os.path.join(c2, f))
   dev29 standin/real_preaccess.py OVERWRITE | with open(ep + '.tmp', 'w', encoding='utf-8') as f:
   dev29 standin/real_preaccess.py MOVE | os.replace(ep + '.tmp', ep)
   dev29 standin/ref_core.py DELETE | return {'R2': (1 - sse / sst) if sst > 0 else None, 'alpha': rm - mu, 'beta': cm - mu, 'sse': sse}
   dev29 standin/rehearse_real.py OVERWRITE | cp = os.path.join(rdir, 'credentials', 'CREDENTIAL_%s.json' % nm)
   dev32 standin/cohort.py DELETE | rm = opt.get('receipt_mismatch')
   dev32 standin/cohort.py DELETE | if rm and rm[0] == seed and rm[1] in out_gates[str(seed)]:
   dev32 standin/cohort.py DELETE | del lst[drop]
   dev32 standin/cohort.py DELETE | rm = opt.get('receipt_mismatch')
   dev32 standin/cohort.py DELETE | if rm and rm[0] == seed and rm[1] == 'verification':
   dev32 standin/cohort.py DELETE | del reg['cl429']['high_speed_records']
   dev32 standin/cohort.py OVERWRITE | cp = os.path.join(vroot, 'credentials', 'CREDENTIAL_%s.json' % name)
   dev32 standin/cohort.py DELETE | del rel['user_release_ruling']
   dev32 standin/cohort.py DELETE | del rel['items']['scorer_equivalence']
   dev32 standin/harness.py OVERWRITE | with open(p_fake, 'w', encoding='utf-8') as f:
   dev32 standin/harness.py OVERWRITE | shutil.copytree(run, d, ignore=shutil.ignore_patterns('joint', 'pair'))
   dev32 standin/harness_supp.py OVERWRITE | shutil.copyfile(src, dst)
   dev32 standin/harness_supp.py OVERWRITE | shutil.copyfile(os.path.join(prop, f), os.path.join(c2, f))
   dev32 standin/rehearse_real.py OVERWRITE | cp = os.path.join(rdir, 'credentials', 'CREDENTIAL_%s.json' % nm)
   dev32 womdr/writers.py DELETE | os.unlink(p)
   dev32 womdr/writers.py OVERWRITE | with open(tmp, 'wb') as f:
   dev32 womdr/writers.py MOVE | os.replace(tmp, p)
package members scanned, distinct 99
## counts {"1:REDIRECT": 8, "2:DELETE": 3, "2:KILL": 3, "2:OVERWRITE": 4, "2:REDIRECT": 35, "3:created": 34, "5:remote": 8, "6:DELETE": 51, "6:MOVE": 7, "6:OVERWRITE": 59}
===== end rc 0 2026-11-22 21:17:15 +0800
script sha256 after e711533b64999177d59739d18d0c84ac728dfe73db5702fcf7b56d2afe1769e2
~~~~~~
