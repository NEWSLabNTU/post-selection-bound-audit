# CL429 回报：C-train 偏差表与第 12b 项训练集表（WOMD，三颗种子）

执行方：Claude Code（写出 `REPORT_CL268.md` 的同一会话），2026-11-20 20:28–20:4x（UTC+08:00）。依据：派发 `PROMPT_CL429_womd_train_tables.md`（`2ea65762…07a14`，开工时核对一致）。没有使用工作流，没有派生子代理。

**本回报不含任何偏差或位移数值。** 下文出现的数字只有记录数、各层与各格子的记录数、九个切点（只来自历史帧）、检查结果与文件 SHA。

## 结论

- 三颗种子的 C-train 表与 12b 训练集表都已算出，写在 241 `/home/thsxw/cl429_womd_train_tables/out/`。
  - 每颗种子三个文件：`C_TRAIN_<seed>.npz`、`C_TRAIN_<seed>_META.json`、`TABLE_12B_<seed>.json`。
  - 另有 `TABLES_SHA256SUMS.txt`。
  - 输出已设为只读：文件 400，目录 500。
- **没有触发任何停止条件。**
  - 十层都至少 3,173 条记录。
  - 表里全部为有限值，形状正确：切点 (9,)，表 (10, 30, 2)。
- **独立复算逐位相同。** 三颗种子的切点与表都与主实现 float64 逐位相同。
- **`CorrectionTable` 载入检查通过。** 三张表都能直接载入，通过它自己的检查；查表结果符合「v0 ≥ 0.5 m/s 取所在层、低于 0.5 不修正」。
- **合成数据四项全部通过。**
- **输入未改。** `RECORDS.npz` 前后的 SHA 相同，修改时间与大小未变。
- 12b 表三颗种子各 12 个格子、324 个数，全部有限；没有单位数 ≤ 4 的格子。

## 依据的核对

开工前核对了 SHA，全部与派发一致：

| 文件 | SHA-256 |
|---|---|
| `cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md` | `73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff` |
| `cl243_stratum_prior_lower_bound\code\cl243_core.py` | `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8` |

另外原样复制并核对了以下被调用的代码（部署到 241 后又以 `sha256sum -c` 逐个核对）：

| 文件 | SHA-256 | 本机来源 | 用途 |
|---|---|---|---|
| `cl254_core.py` | `e1457b22…0ec0` | `cl254_training_split_bias\code\` | 12b 表：`cells`、`mean_median`、`hsm`、`T_IDX` |
| `cl244_core.py` | `97c93bf4…db04c` | 同上 | `stratum_median` |
| `cl240_core.py` | `00ddbf73…f7af40` | 同上 | 被 cl243 / cl247 / cl254 导入 |
| `cl247_core.py` | `4234d407…65a4db` | 同上 | 被 cl254 导入 |
| `analysis_core.py` | `7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267` | `cl279_womd_analysis_port\port\`（与 `SHA256SUMS_CL279.txt` 第 4 行及 `cl279_part_b.tar` 内的副本相同） | `CorrectionTable` |
| `cl245_core.py`、`cl248_core.py`、`cl253_core.py` | `d41f915f…`、`2257ac4f…`、`e04ffb3f…` | `cl253_swap_information_final_and_cg_f1\code\`（与 `cl279_womd_analysis_port\SHA256SUMS_BOUND.txt` 相同） | 只因 `analysis_core` 在模块顶层导入 |

## 输入的前后核对

`/mnt/evo/thsxw/womd_train/cl268_trbias/stage2/sealed/RECORDS.npz`：

| 时点 | SHA-256 | 权限 / 大小 / 修改时间 |
|---|---|---|
| 运行前（shell，#750） | `4e95462a0ca88eb6c0402fddb0892ee4640e9081736f6470238bebf2a079b681` | 600 / 131,351,354 B / 2026-11-20 11:52:06 |
| 主程序读前、读后（程序内） | 同上；`unchanged: true` | — |
| 全部步骤之后（shell，#750） | 同上 | 600 / 131,351,354 B / 2026-11-20 11:52:06 |

- 只用 `numpy.load(allow_pickle=False)` 读取，打开方式是只读，没有写入或改权限。
- 同一个值也列进了 `TABLES_SHA256SUMS.txt`。

## 记录数、十层与九个切点

三颗种子相同，因为 v0 是同一份历史量：

- 记录 36,854 条；v0 ≥ 0.5 m/s 的 31,736 条；v0 < 0.5 m/s 的 5,118 条。与 CL268 的把关记录一致；程序里以 `--expect-n 36854 --expect-fast 31736` 断言。
- 存进 `RECORDS.npz` 的 `tier_p3` 与 `cl243_core.stratum_p3(v0)` 重算的逐条相同。

**九个切点（m/s，float64 的 repr）。** 由 `cl243_core.decile_cuts` 在 v0 ≥ 0.5 m/s 的记录上算出。与 `REPORT_CL268.md` 中 v0 ≥ 0.5 记录的十分位切点相同。

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| 1.5360221768132294 | 2.678222221512624 | 3.9122557341901967 | 5.20339303543598 | 6.674113961193461 | 8.382243974168567 | 10.503636116629966 | 13.15604536689959 | 16.55229398194117 |

**十层的记录数**（`stratum_p10`，层号 = 不大于 v0 的切点个数），三颗种子相同：

| 层 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 合计 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3,174 | 3,173 | 3,174 | 3,173 | 3,174 | 3,173 | 3,174 | 3,173 | 3,174 | 3,174 | 31,736 |

**12b 表的格子记录数**（三颗种子相同）。a0 不可估的记录为 0，所以 P3 × a0 九格的合计等于 P3 三层的合计：

| P3 层 | 合计 | a0 减速 | a0 平稳 | a0 加速 |
|---|---|---|---|---|
| static（< 0.5） | 5,118 | 526 | 4,577 | 15 |
| mid（0.5–5） | 12,268 | 4,255 | 4,013 | 4,000 |
| high（≥ 5） | 19,468 | 6,476 | 7,680 | 5,312 |

- 最小的格子是 static × 加速，15 条。
- 没有单位数 ≤ 4 的格子，也没有空格子，所以第 7 节小格子规则（只报个数）的实现没有被触发。

## 合成数据四项（241，#749）

`code/cl429_synth.py`。合成数组的字段、dtype 与形状和 `RECORDS.npz` 相同，没有碰封存文件。结果写在 `synth/SYNTH_RESULT.json`（`14202887…f2fe`），`all_pass: true`。

| 项 | 做法 | 结果 |
|---|---|---|
| 1. 切点处的层号归属 | 1,000 条快车 + 200 条慢车。在每个十分位的位置造 12 条并列值，使九个切点恰为样本值，共 108 条记录落在切点上。 | 通过（三颗种子都是）：<br>• 切点等于构造的并列值；<br>• META 的十层计数等于「不大于 v0 的切点个数」规则下的计数，且这与「并列归下层」的计数不同，说明这一项能分辨两种规则；<br>• 独立复算与主实现逐位相同。 |
| 2. 某层不足 5 条即停 | 40 条快车，每层 4 条 | 通过：rc 3，停止码 `E411`（层 0），没有写出任何表 |
| 3. 非有限值即停 | 种子 20261006 的一条快车记录的 e 放入 NaN | 通过：rc 3，停止码 `E412`，没有写出任何表 |
| 4. `CorrectionTable` 载入 | 用第 1 项的三张表，`CorrectionTable(**np.load(…))` 后在全部记录的 v0 上调用 | 通过：载入成功，通过它自己的检查，`minimum_speed` = 0.5，查表结果与规则逐位一致，低速记录的修正全为 0 |

## 独立复算（#750）

`code/cl429_recompute.py`：
- 只导入 numpy，不导入 `cl243_core`、`cl244_core`、`cl254_core` 或主实现；
- 切点用冻结件指定的 `numpy.quantile`（线性）；
- 层号用逐条比较计数（不用 `searchsorted`）；
- 中位数用显式排序取中间值（偶数个时取两数之和除以 2，不用 `numpy.median`）；
- 与主实现分文件。

| 种子 | 切点逐位相同 | 表逐位相同 | npz 成员恰为 `cuts`、`values` | 复算的十层计数 |
|---|---|---|---|---|
| 20261006 | 是 | 是 | 是 | 与上表相同 |
| 20261007 | 是 | 是 | 是 | 与上表相同 |
| 20261008 | 是 | 是 | 是 | 与上表相同 |

`all_bitwise_equal: true`，rc 0。

## `CorrectionTable` 载入检查（#750）

`code/cl429_ctcheck.py` 先核对 `analysis_core.py` 与它导入的 7 个核心文件的 SHA，然后对每颗种子：
- 以 `CorrectionTable(**{k: np.load(path)[k]})` 载入；
- 在全部 36,854 条记录的 v0 上调用一次，这会触发它自己的形状、有限性与切点单调检查；
- 把结果与「v0 ≥ 0.5 取 `values[层]`、低于 0.5 取 0」逐位比较。

| 种子 | 载入 | 自身检查通过 | `minimum_speed` = 0.5 | 查表与规则逐位一致 | 低速记录不修正 |
|---|---|---|---|---|---|
| 20261006 | 是 | 是 | 是 | 是 | 是 |
| 20261007 | 是 | 是 | 是 | 是 | 是 |
| 20261008 | 是 | 是 | 是 | 是 | 是 |

**读取器的载入方式。** `CorrectionTable(**numpy.load("C_TRAIN_<seed>.npz"))`。npz 里只有 `cuts`（9,）与 `values`（10, 30, 2）两个 float64 数组；`minimum_speed` 取接口默认的 0.5，同一值另记在 META 里。

## 12b 表的形状与有限性（#752）

每颗种子一个 JSON，4 个来源 × 12 个格子 × 3 个时刻：
- 来源：Top-1 的 e、混合均值的 e_mix、常速度外推的 e（= −u）、u；
- 格子：P3 三层 + P3 × a0 九格；
- 时刻：输出帧 10、20、30，即 1、2、3 s；
- 统计量：e 的三个来源各为个数、均值、中位数；u 另加半样本众数。

| 种子 | 格子 | 数值个数 | 非有限值 | 结构与个数一致 |
|---|---|---|---|---|
| 20261006 | 12 | 324 | 0 | 是 |
| 20261007 | 12 | 324 | 0 | 是 |
| 20261008 | 12 | 324 | 0 | 是 |

实现细节：
- 函数原样调用 `cl254_core.cells`、`mean_median`（记录等权）与 `hsm`。
- 时刻下标为 `cl254_core.T_IDX`，即 9、19、29。
- 第 7 节小格子规则写在代码里：单位数 ≤ 4 的格子只留个数与均值，不写中位数与半样本众数。这次没有这样的格子。

## 输出文件的 SHA-256

241 `/home/thsxw/cl429_womd_train_tables/out/`：

| 文件 | SHA-256 |
|---|---|
| `C_TRAIN_20261006.npz` | `783a2a9ad5b392d4dfe13919d7d343b3af65789adac51d43567c3d1350e9a085` |
| `C_TRAIN_20261007.npz` | `f5b1514d84b4df6991fd747ad6e60c6f4c0ecfa9b37bd53190593bc7783ea639` |
| `C_TRAIN_20261008.npz` | `c1fbe2aa0d94177eeed3711f2a44f34ddd3d71c7c384b502f0129b97be600b66` |
| `C_TRAIN_20261006_META.json` | `a2999014862f835fc0518fa7736043f35ceb5da261a87f18c44df71980c7183c` |
| `C_TRAIN_20261007_META.json` | `8a4c97478270cc139f717a54237059155622f47e814ce054cfa4a6bb2a738e4a` |
| `C_TRAIN_20261008_META.json` | `755f9f5d28eff99f6d9916060a9dd990230127ca7124f15f6cd5c29e3a0d3362` |
| `TABLE_12B_20261006.json` | `c435fae799333312651ce7686334cb41ea2ec3174c36aa767b69ab85bcd872e1` |
| `TABLE_12B_20261007.json` | `4f2f175dfe95d95bf66bfbde335910476ba4afdb815c5163f52408ce212612f9` |
| `TABLE_12B_20261008.json` | `569603fdee6facd3b910e68fe37be9d25bb72dea40ddb8f6787b33a9454e75b1` |
| `TABLES_SHA256SUMS.txt`（列出以上 9 个与输入 `RECORDS.npz`） | `f2b79434f24b54660343277b619ce4d1903757f6af36b1f0f25fd332d3792458` |

**日志**（241 `logs/`，只读，只含计数、切点、布尔值与 SHA）：
- `tables.stdout` `cb406394…0758`
- `recompute.stdout` `771be0a7…a5ae`
- `ctcheck.stdout` `eb0ab619…98a4`

三个 stderr 都是 0 字节。

**部署包**：`deploy.tar` `d2715e95786eb1492e22f186ae239309ea6fdf347941ed0205f69bfb54987441`，逐文件 SHA 见本机 `deploy_cl429.sha256`。新写的四个文件：

| 文件 | SHA-256 |
|---|---|
| `cl429_tables.py` | `8ef634b4e560877d0cb3d58ef41f423e09323e46bfbf3c63c06663cb2138d42d` |
| `cl429_recompute.py` | `daa7a09bcaf6daf7858109ff1f2286a63c844e16d1c5eddce2fe3b4f29968f6e` |
| `cl429_ctcheck.py` | `539cdef517d1962f2dc787f4068aa9dfa71926981de7cb4dd675d6ca1c1cab25` |
| `cl429_synth.py` | `3c683fadc9f4945bd35ad9cdeb4ea6fd4327c3aede5c795151f654719d7e64f8` |

## 访问过的路径

**241**（ssh_log #749–#752）：
- `/mnt/evo/thsxw/womd_train/cl268_trbias/stage2/sealed/RECORDS.npz`：stat、SHA、只读载入。同一目录的其他文件没有打开。
- `/home/thsxw/cl429_womd_train_tables/`：新建，700；下有 `code/`、`synth/`、`out/`、`logs/`。
- Python 环境 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`（3.10.22，numpy 2.2.6）。
- 每次连接都只读执行了 `nvidia-smi`。

**本机**：
- 只读：派发、冻结件、CL268 规格与报告、CL254 规格与代码、CL279 的规格片段、`analysis_core.py` 与它的绑定清单、`cl253_swap_information_final_and_cg_f1\code\` 下的三个核心文件、`GATE_RECORD_CL268_STAGE2.md`。
- 写入：只写在 `cl429_womd_train_tables\` 下（`code/`、`remote/`、`records/`、`build_deploy.py`、部署包与本回报）。

**声明。**
- 本任务没有读、没有列 `/mnt/evo/thsxw/womd_eval/` 下的任何东西，也没有读任何评估分片、评估账本、评估预测或 CL308 的任何文件。
- 没有进入 CL279 在 241 上的目录（`/home/thsxw/cl131/cl279_port/`），所需代码由本机副本部署。
- 没有跑模型，没有用显卡。
- 没有动别人的进程，没有用 sudo，没有删除任何文件。
- 偏差与位移数值没有进标准输出、日志、本回报或对话，也没有拷回本机。
- 我自己没有看这些数值；12b 表只做了程序化的结构与有限性检查。

## 记下的工程改动

1. **`CorrectionTable` 与它的依赖由本机副本部署**到 `code/`，逐文件核对 SHA，不从 CL279 在 241 上的目录导入。原因：那里的输出位于评估目录之下，避免任何接触。
2. **输出布局。**
   - `out/` 只放表、META 与 `TABLES_SHA256SUMS.txt`；
   - 合成数据与它的输出在 `synth/`；
   - 运行日志在 `logs/`；
   - `out/`、`logs/` 写完后设为只读（文件 400、目录 500）；`code/`、`synth/` 保持 700 / 600。
3. **C-train 的切点只在 v0 ≥ 0.5 的记录上算。** 冻结件第 5 节如此规定。`cl254_core.fit_t10` 是在全部记录上算切点的，所以没有调用它，而是直接调用 `cl243_core.decile_cuts` / `stratum_p10` 与 `cl244_core.stratum_median`。
4. **12b 表的范围照冻结件第 4 节的字面：**
   - 只有 x 分量；
   - e 的三个来源报均值与中位数，u 报均值、中位数与半样本众数；
   - 格子为 P3 与 P3 × a0；
   - 记录等权。
   CL254 的 T1、T2 另有 y 分量、ADE 均值与 u 的分位数，冻结件没有要求，这里不算。
5. **停止码。** 主实现在任何异常时只打印固定的停止码（`E401`–`E413`、`E499`），不打印回溯或数值。这次运行没有触发。
6. **资源。** 只用 CPU，`nice -n 19`、`ionice -c3`（空闲级）、单线程。主程序、复算与载入检查合计约 3 s（20:34:20–20:34:23）。期间 CL308 等进程在两张卡上运行，本任务没有占卡。

## 没能核实的事

1. **读取器还没写。** `CorrectionTable(**np.load(…))` 的载入方式是按 CL279 `analysis_core.py`（`7f1d6e03…`）的接口验证的；最终读取器若用别的版本或别的载入方式，要在那时再核一次。
2. **切点的独立性。** 复算用的是同一个 `numpy.quantile`（冻结件指定），所以切点不是独立实现；独立的是层号与中位数。
3. **12b 表的数值是否合理。** 按派发不看，只核了结构、个数与有限性。审查方在冻结后可以读。
4. **另两份文件的对应关系。** 冻结件第 4 节说 12b 训练集表是「同一张表」加 u。评估窗口一侧的表还没有代码，两者字段是否一一对应，要等那份代码写出后对照。
