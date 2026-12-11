# CL436 补充 10B 停止报告：dev32 构建脚本的断言失败

2026-11-22（+08）。依据补充 10B（`ef4e2ee16958171bf6c112276839cb90aaec13b7560a498bcc5f425f096049ec`）与核对纪律 v2 第 1 条（"任何核对、**断言**或比较报了……失败……停下报告"）。**本文件不是补充 10 的交付报告。** 相对路径以 `cl436_womd_reader_implementation\` 为根。未使用工作流与子代理。

## 0 结论

- 19:01:59 运行 `s10\build\build_dev32.py`，它自己的"替换锚点恰出现一次"断言失败，退出码 1。
- **原因是我的笔误：** 一处锚点写成前导 20 个空格，dev31 第 131 行是 16 个。我照记忆写了缩进，运行前也没有先核各锚点。
- 没有写出任何 dev32 文件；dev31 的 97 个成员与摘要表相同。
- 这与被测代码的对错无关，也不牵涉数据。但第 1 条写明包括断言，所以我没有改了重跑。补充 10 的测试仍一项未做，也未部署。

## 1 请裁定

| # | 问题 | 建议 |
|---|---|---|
| 1 | 是否同意按第 3 节的三行改动另存 `build_dev32_r2.py` 后运行 | 同意。旧脚本与首次输出原样保留；其余断言与输出一字不改 |
| 2 | 今后同类情况是否要停：我自己的构建或部署脚本在**写出任何东西之前**因自身笔误停下 | 允许按第 2 条另存新文件、写明原因后继续，并在报告里列出两次输出。核对、测试、比较的失败仍一律停 |
| 3 | 10B 第 1 条"任何一处出现 `*_FAILURE.json` 就算不通过"的范围 | 适用于测试 3、替身全流程和所有未注入故障的运行。补充 10 测试 2 故意注入故障的运行除外：它们预期写出失败记录，逐项写明预期与实际 |
| 4 | 测试 4"逐字节相同"如何对待本来就随时间变化的字段 | 只对第 4 节列出的字段例外，运行前写死在比较脚本里 |

第 3、4 项现在一并提出，免得测试跑到那里再停一次。

## 2 失败的断言

| 项 | 内容 |
|---|---|
| 脚本 | `s10\build\build_dev32.py`，运行前后均为 `a69895f9cf3a0fc0361e40c90cabb983a6b2461c1a0e655a11aabc62a8fefa9c` |
| 首次原始输出 | `s10\records\B03_build_dev32.txt`，`5198e304a8bc0817652610648f73ff8ec316fa64100d993cd6931fa758c5f738` |
| 不一致的项 | `STOP: replacement in womdr/projection_sign.py: "                    for weight in ('action', 'window'):\n" occurs 0 times` |
| 定位 | `s10\records\S16_locate_build_anchor.txt`（脚本 `1a1eac352ba22cae49bede64631d09afd017377d74e7c1d86ea70180af5602c3`，退出码 0） |

S16 的范围：该脚本的全部 7 个锚点各自在 dev31 中的出现次数（6 个为 1，1 个为 0），5 个输出路径（均不存在），dev31 树的 97 个成员（差异 0）。它没有替换，也没有试建，所以没有核替换之后的文件是否正确。

## 3 拟做的改动（未写成文件，未运行）

`build_dev32.py` 第 93–97 行这一个 `sub` 调用里，三行各去掉 4 个前导空格，别无改动：

~~~~diff
-sub(H, '''                    for weight in ('action', 'window'):
-''', '''                    hide(cell, ('actions',), cell['windows'], where, suppressed)
-                    for weight in ('action', 'window'):
+sub(H, '''                for weight in ('action', 'window'):
+''', '''                hide(cell, ('actions',), cell['windows'], where, suppressed)
+                for weight in ('action', 'window'):
 ''')
~~~~

改后仍由原有各项断言把关：各锚点恰一次，只改两个成员、换一个修订文件，Python 语法可解析，树与 tar 一致，dev31 前后不变。

## 4 测试 4 拟用的例外（先于任何运行声明）

| 文件 | 例外 | 原因（代码行号指 `s10\stage\dev31\`） |
|---|---|---|
| `run/STATUS.json` | 各种子的 `time`、`products_sha256` | 时间戳；后者随清单变（`writers.py:174`、`seed_main.py:324`） |
| `run/ACCESS_<seed>.jsonl` | `time` | 时间戳（`provider.py:46`） |
| `seed/<seed>/INPUT_STATUS.json` | `seconds` | 耗时（`seed_main.py:321`） |
| `joint/DONE` | 时间串 | 时间戳（`joint_main.py:299`） |
| 种子与跨种子的 `SHA256SUMS.txt` | `INPUT_STATUS.json` 那一行，以及新增的 S1 行 | 随上述内容变；其余各行逐行相同，清单另对磁盘文件重算 |

除此之外逐字节相同；新增文件只能是 S1 的文件。

## 5 已完成与未做

**规格修订第 2 版草案已写：** `s10\src\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md`，`322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c`，取代 `79406ee0…`，后者未动。它未进任何包，也未经测试。审查方可以先看两点：

- **第 2.1 节**是每个文件的穷尽字段清单，测试时由脚本从修订原文解析后核对真实写出的文件。
- **第 3 节**对伴随表小格子只留支持场景数：组留 `top_windows`，相关留 `n`，符号格留 `windows`。`actions` 在支持为 0 时按实现规格留整数 0；组的 `windows` 与相关的 `excluded`、`too_few`、`constant` 在支持为 0 时也不写值。

**未做：** dev32、测试 1–4、冻结核心测试、替身全流程、冻结候选、`REPORT_CL436_SUPPLEMENT_10.md`。

**通读没有覆盖的模块**（10B 要求列出；补充 10 报告里会再列）：

- `womdr`：`arms`、`noise`、`readings`、`receipts`、`preflight`、`draws`、`scoring`、`items18`、`item11`、`step1a`、`wrappers`，以及 `census`、`inputs`、`provider`、`release`、`seed_main` 中上次报告未列的部分；
- `standin`：各检查项的内部；
- 其余冻结或捆入的模块（`cl131`、`cl298`、`frozen` 中除 `cl485_core`、`cl474_core` 以外者，`scorer`）。

**时间记录：** 10B 文内写于 18:58，本机 18:56:59 已读到它，文件时间是 18:54。SHA 与你给的一致，故照此执行，仅作记录。

## 6 破坏性命令扫描（纪律第 12 条）

沿用原字节的扫描脚本（`0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a`），窗口自 13:00:00 至运行时刻，覆盖上次交付（10A 停止报告，约 18:52）以来的全部工具调用。原文见附。

- **上次交付以来的写入：** 新建修订草案、构建脚本、核对与报告文件、一个记忆文件；向记忆索引追加一行。
- **上次交付以来没有：** `rm`、`mv`、`kill`、覆盖写、远端执行，以及对已交付文件或已运行脚本的改动。
- 18:52 之前的命中已在前两份报告说明。
- 扫描之后只有三步不在窗口内：`s10\check\s18_assemble_10B.py` 拼成新文件（输出记入 `S18_assemble_10B.txt`）、计算 SHA、发送。

---
