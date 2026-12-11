# REPORT_CL173：真实标签到标签表的转换器、系统切片与 v1.1 读表入口

- 派发：`PROMPT_CL173_label_converter.md`（本机 SHA ee841887822a149810524006859712c2eefba8115aab9be6058cbb3647497ba9）；补充派发 01（用户消息中给出，未落成文件；针对停止报告 `REPORT_CL173_STOP_01.md` 7687b1f3…a43）。2026-11-14，UTC+08:00。
- 开工核对：`FREEZE_RECORD_v1.md` 6b5529f0…cf0c 一致；241 `code_s2` 部署 tar 55c17427…5751 与冻结候选第 9 节逐文件 SHA 一致（#147、#149 各核对一次）。
- 远程调用都经 `phase_b/ssh_log.py`，只连 241：#147（停止前的表头核对）、#149（部署与启动）、#150、#151（等待脚本超时，无影响）、#156、#157（状态）、#158（取回）。其间的编号由并行会话使用。
- 全部在 CPU 上运行（`CUDA_VISIBLE_DEVICES` 置空，`nice -n 19`）。没有动 GPU 上的任何进程。

## 0. 做了什么、没做什么

- 做了：
  - 写了转换器：逐种子"系统切片" + 组装器。
  - 写了 v1.1：只改 `cl162/labels.py` 的读表入口。
  - 生成种子 2、种子 3 的真实切片（各两次），并逐项核对。
  - 测试 1：三种合成表（heavy/planted/noise）反向写出 → 转换 → 组装 → 比较。
  - v1.1 的单元测试、全规模读表测试，以及 6 个 CL162 第 2 阶段合成运行的逐字节重跑。
- 没做：
  - 没有对任何真实切片或真实表运行冻结流程（拟合、阈值选择、评估、报告都没跑）。
  - 没有计算、打印或保存任何策略（S0 以外）的收益或出手率。
  - 没有计算特征与标签之间的任何相关或拟合。
  - 没有读真值，没有组装真实表（种子 1 未到）。
  - 没有冻结 v1.1。
- 真实切片留在 241，没有取回。取回本机的只有日志、核对 JSON 与各切片和表的 `HEADER.json`。这些头信息只含 SHA、路径、计数，没有标签值。
- 核对输出只含计数、不一致个数与最大绝对差。H 与 Hdel 核对也只报差值，不报 H 本身。

## 1. 转换器

### 1.1 结构

- **`cl173.convert`（一颗种子 → 系统切片）**
  - 输入：该种子的 `actions.csv`、`windows.csv`（`cl131.scoring` 输出），CL169 store，cache_v2（无标签，只取各可替换窗口的候选 ID 顺序，即 v1.0 特征所用的顺序），v1.0 特征表。
  - 输出：切片目录，内含 `D.npy` (3, 1,647,996)、`Gdel.npy` (3, 34,370)、`JS0.npy` (3, 2,915)、`switch.npy` (2,915) int8 与 `HEADER.json`。
  - `HEADER.json` 记录：格式、kind、系统、特征表绑定、各来源文件 SHA（`actions_csv`、`windows_csv`、`store`、`cache_header`，以及 store 头信息里的 `ledger_header_sha256`）、数组 SHA、转换器 SHA。
- **`cl173.assemble`（三份切片 → 冻结格式的表）**
  - 写表的前提：恰好给出 20261006/07/08 三份切片，顺序正确，kind 一致，每份都通过 `validate_slice`，且来源 SHA 两两不同。
  - `validate_slice` 核对：格式、标记、特征表绑定、数组文件 SHA、形状与 dtype、有限值、switch ∈ {−1, 0, 1}；真实切片还要求三类来源 SHA 都在。
  - 缺任何一份就拒绝，不用占位值。241 上用两份切片组装：rc = 1，报"need exactly three slices … got 2"。
  - 表头 = 冻结 `write_label_table` 的各键，加 `slices`（每个系统的切片头 SHA、四个数组 SHA、来源）和 `assembler_sha256`。
  - 合成切片组装出 `"synthetic": true` + CL162 合成标记的表；真实切片组装出 `"synthetic": false` + `REAL_MARKER` 的表。

### 1.2 取值的来源与映射（按冻结代码的实际读取行为）

| 数组 | 行 / 列 | top1 | pw | min6 |
|---|---|---|---|---|
| D | 特征表行序（窗口字节序、槽位 o = 1..14、候选按 cache 顺序）；替换动作按 (window, `o_slot`, `i_id`) 定位到行，并核对 `index_oi` 该行的 (widx, o, i) | `D_mm` | pw(S0) − pw(a)（store） | minADE(S0) − minADE(a)（`minADE_mm`） |
| Gdel | widx × 14 + o − 1（可替换窗口的 14 个删除） | `G_del_mm`（等于删除行的 `D_mm`，已核对） | 同上 | 同上 |
| JS0 | `eval_windows.csv` 顺序（2,915 个窗口） | `J_S0_mm` | store 中 S0 动作的 pw | `minADE_S0_mm` |
| switch | 同上 | `H_w_mm` > 0 时取打分器的 `best_swap` 动作的 `mode_switch`（1/0），否则为 −1 | — | — |

- 正负号：D = J(S0) − J(a)，正为改善，与 `cl131.scoring` 和合成生成器一致。
- 在真实数据上核对过：`D_mm` 与 `J_S0_mm − J_top1_mm` 逐值相等，两颗种子都是 0 个不一致。所以 top1 与 pw、min6 用的是同一种相减口径。
- 转换器在出错时停下，不会写出切片。它自己检查的项目：
  - store 与 `actions.csv` 的 Top-1 ADE、minADE、Top-1 模态逐值相等；
  - 每个窗口恰有一个 S0；
  - 每个可替换窗口恰有 14 个删除；
  - 每个替换动作映射到唯一的特征行，所有行恰好填满；
  - `H_w_mm` = max(0, 替换的 max `D_mm`)；
  - `best_swap` 是第一个最大的替换；
  - `mode_switch` = (`top1_mode` ≠ `m0`)；
  - 槽位 ID 与 cache 一致。
- **单位**：转换器不做任何缩放，标签表里是 mm。冻结流程在构造训练目标时自己除以 100：`core.train` 里 `yt = tt.y / 100.0`（CL162 冻结候选第 4 节"训练目标 y/100"）；预测时再乘回 100（`core.predict`）。
- **来源约束**（预部署审查后加入）：
  - 合成标记的切片只能由 split 为 `synthetic` 的 store 生成（反向写出器写的 store 是这种）。真实打分输出（store split `dev`）因此不可能被打上无需解锁就能读的合成标记。
  - 真实 store 必须带 `--expect-actions/windows/store/cache` 四个登记 SHA，否则拒绝。

## 2. 测试 1：合成表的往返

做法：从 CL162 的三张合成表（heavy、planted、noise，每张 3 个系统）反向写出 `cl131.scoring` 格式的 `actions.csv`、`windows.csv` 与 CL169 格式的 store，再正向转换、组装，与原表比较。
- 反向写出用真实的 cache 候选 ID 与真实的窗口结构，每个系统 1,688,922 个动作。
- 窗口内的动作顺序故意不同于特征顺序：S0，删除 o = 14..1，再按 i 为主序排替换。

**为什么不能全部逐字节相同**：反向一步必须把每个 pw、min6 的收益 d 写成 J(S0) − J(a)。J(S0) 约 10³ mm，J(a) = fl(J(S0) − d) 丢掉了 d 的末位，正向的 J(S0) − J(a) 因此与 d 差至多约 1 ulp。top1 不受影响，因为正向直接取 `D_mm` 列。所以测试分两层：
- top1 列、JS0、switch：要求与原表逐值、逐字节相同；
- pw、min6 列：要求与反向一步的精确期望 J(S0) − (J(S0) − d) 逐位相等（这一层检查的是正向转换器本身），并报告与原表的最大差。

| 合成表 | `JS0.npy` | `switch.npy` | D、Gdel 的 top1 列与原表相同 | D、Gdel 的 pw、min6 列等于往返期望 | pw、min6 与原表的最大差 | 冻结 v1.0 读组装表 |
|---|---|---|---|---|---|---|
| heavy | 逐字节相同 | 逐字节相同 | 4,943,988 / 4,943,988；103,110 / 103,110 | 全部（各 4,943,988、103,110） | 9.09e-13 mm | 接受 |
| planted | 逐字节相同 | 逐字节相同 | 全部 | 全部 | 2.27e-13 mm | 接受 |
| noise | 逐字节相同 | 逐字节相同 | 全部 | 全部 | 2.27e-13 mm | 接受 |

- 因此 `D.npy`、`Gdel.npy` 两个文件与原表不是逐字节相同；`JS0.npy`、`switch.npy` 是。表头中原有各键相同：format、synthetic、marker、systems、metrics、binding。
- 补充派发 01 第 4 条已说明，反向与正向由同一人写，对称的错误这里查不出来，要由第 3 节的交叉核对补上。

## 3. 测试 2：种子 2、种子 3 的真实切片

`cl173.checks` 的代码路径与转换器分开：
- 用 `csv.reader` 按列位置读；
- 候选下标取自账本分片的 `i_index`，不取 cache；
- 特征行用 `index_oi.npy` 建的字典查，不用偏移公式；
- Top-1 argmax 自己重算；
- store 用自己的读取函数，并用 CL169 的指纹算法（blake2b，traj 与 probs 字节）逐动作对账本重算。

只输出计数与不一致个数。比较方式都是 float64 逐位相等（`!=`），CSV 里的数用 `float()` 读入（打分器写出的是可往返的 repr）。

| 核对 | 种子 2（20261007） | 种子 3（20261008） |
|---|---|---|
| 动作行数 / 账本动作数 / store 动作数 | 1,688,922 / 1,688,922 / 1,688,922 | 同左 |
| 窗口数（windows.csv / 账本 / store / 动作块） | 2,915 ×4 | 同左 |
| 动作标识与账本逐动作一致（a_type、o_slot、o_id、i_id；顺序） | 不一致 0 | 0 |
| 窗口顺序 = 评估窗口字节序（账本、store、actions.csv） | 是 | 是 |
| 逐窗动作数 = 账本 `n_actions` | 不一致 0 | 0 |
| cache 与账本的 cand_ids、slot_ids | 不一致 0、0 | 0、0 |
| store 动作指纹对账本重算 | 不一致 0 | 0 |
| store 的 Top-1 ADE / minADE / Top-1 模态对 `actions.csv` | 不一致 0 / 0 / 0 | 0 / 0 / 0 |
| store 头信息的账本 SHA = 该种子账本 `HEADER.json` | 是 | 是 |
| D 逐值（top1 / pw / min6），1,647,996 行 | 不一致 0 / 0 / 0 | 0 / 0 / 0 |
| D 每行恰被一个替换动作命中 | 1,647,996 / 1,647,996 | 同左 |
| Gdel 逐值（top1 / pw / min6），34,370 行 | 不一致 0 / 0 / 0 | 0 / 0 / 0 |
| Gdel 每行恰被一个删除命中 | 34,370 / 34,370 | 同左 |
| JS0 逐值（top1 / pw / min6） | 不一致 0 / 0 / 0 | 0 / 0 / 0 |
| switch（独立重算）/ best_swap 与打分器一致 | 不一致 0 / 0 | 0 / 0 |
| `D_mm` = `J_S0_mm` − `J_top1_mm` | 不一致 0 | 0 |
| 每个可替换窗口的 max(0, max D_top1) 对 `H_w_mm`（容差 1e-9） | 超差 0，最大差 0.0 mm | 超差 0，最大差 0.0 mm |
| 不可替换窗口的 `H_w_mm` = 0 | 不为 0 的 0 个 | 0 |
| 每个可替换窗口 14 个 Gdel_top1 的最大值对 `max_G_del_mm`（容差 1e-9） | 超差 0，最大差 0.0 mm | 超差 0，最大差 0.0 mm |
| 不可替换窗口：删除的 max `D_mm` 对 `max_G_del_mm` | 超差 0 | 0 |
| 同一输入两次转换 | 5 个文件逐字节相同 | 5 / 5 |
| 来源 SHA 与切片头一致；`validate_slice` | 是；通过 | 是；通过 |
| `all_pass` | **true** | **true** |

**`max_G_del_mm` 的支撑**（补充派发 01 第 5 条）：
- 打分器（`scoring.py` 第 129 行）对**每个窗口**的全部删除动作取 `D` 的最大值，不截到 0，窗口没有删除时记 0.0。
- 标签表的 Gdel 只覆盖 2,455 个可替换窗口（N_w > 14）的 14 个槽位。在这些窗口上 `max_G_del_mm` = max(Gdel[top1, widx×14 … widx×14+13])，上表核对的就是这一点。
- 460 个不可替换窗口（共 3,641 个删除）在 Gdel 里没有对应，只核对了 `max_G_del_mm` 与这些窗口删除的 max `D_mm` 一致。
- `H_w_mm` = max(0, 替换的 max D)，L_w = 0 时为 0。

## 4. 测试 3：流程自己的输入检查

- 冻结代码里加载并校验标签表的那一步 `cl162.labels.open_label_table(path, feat_dir)`，可以与拟合分开调用。
- 但它只读完整的三系统标签表。真实表要等种子 1 到齐才能组装，所以它现在**不能对真实数据调用**。
- 真实切片用组装器的 `validate_slice` 校验（第 1.1 节所列各项），两颗种子都通过。
- 冻结 v1.0 的 `open_label_table` 调用过的地方：
  - 三张组装出的合成表：都接受（第 2 节）；
  - 带真实标记的合成内容表：拒收，报"lacks the synthetic marker"（第 5 节）。

## 5. v1.1（只写、只测，未冻结）

### 5.1 差异

- 相对 v1.0 只改了 `cl162/labels.py`：3580845f… → **20be73b6192c2d95dfcdb4c490db7c0311b463cbbb41e101902bdeb3142dc2fc**。
- 其余 25 个文件逐字节相同：本机 `v1_1/FILE_SHA_v1_0_vs_v1_1.txt`；241 上逐文件 `cmp`，只报出 `./cl162/labels.py`。
- 完整差异见 `v1_1/DIFF_v1_0_to_v1_1.patch`（104 行），内容：
  - 模块说明中删掉"没有解锁路径"一句，改为指向新入口；
  - 新增常量 `REAL_MARKER = 'CL173-REAL-DEV-LABELS-FROM-SCORING-OUTPUTS'`、`REAL_UNLOCK_ENV = 'CL162_REAL_LABEL_UNLOCK'`、`REAL_UNLOCK_FORMAT`；
  - 新增两个辅助函数 `_check_real_unlock`、`_check_slice_binding`；
  - `open_label_table(path, feat_dir, real_unlock=None)` 只在入口处分两支，原有的格式、绑定、数组 SHA、形状、有限值检查原样保留，真实表在这些检查之后再加切片绑定检查。
- 合成表的行为与 v1.0 相同：标记判断、报错文本、检查顺序都不变，开关不起作用。

### 5.2 开关

- 真实表只在调用方显式给出开关时接受：
  - 参数 `open_label_table(..., real_unlock=<路径>)`；
  - 或环境变量 `CL162_REAL_LABEL_UNLOCK=<路径>`。冻结的 `run_pipeline.py` 不能改，它的调用不带新参数，所以给它的开关只能走环境变量。
- 路径指向一个解锁文件：`{"format": "cl162-real-label-unlock-v1", "accept_real_labels": true, "label_header_sha256": <该表 HEADER.json 的 SHA>, "slice_header_sha256": [三份切片 HEADER.json 的 SHA，按系统顺序]}`。
- 文件只解锁它点名的那一张表，所以 shell 里残留的环境变量不会解开别的表。
- 不给开关时，真实表与 v1.0 一样被拒收。
- 真实表头必须绑定三份切片，loader 会逐项核对：
  - 每份切片四个数组的 SHA，等于表中该系统子数组的 `np.save` 字节的 SHA；
  - 切片头 SHA 等于解锁文件所列；
  - 三类来源 SHA 都在。
- 限制：loader 看不到 241 上的切片文件本身，只能证明"表的内容 = 表头声明的切片数组"。表头声明的切片头 SHA 和来源 SHA 是否真是那些文件的，要由签发解锁文件的人在签发前核对（第 6 节第 3 步）。
- 解锁文件不可读、格式不对、表头结构不对时，都按 `LabelRefused` 拒收。

### 5.3 测试

| 测试 | 结果 |
|---|---|
| CL162 自带 14 项单元测试，在 v1.1 目录下运行（241） | 14 / 14 通过 |
| CL173 单元测试 18 项（241；含 v1.1 的拒收、接受、篡改、开关指向别的表、解锁文件缺切片列表或不可读、来源约束、组装器拒收） | 18 / 18 通过 |
| 全规模（heavy 合成内容，真实标记）：v1.1 不给开关 | 拒收 |
| 同上：冻结 v1.0 | 拒收 |
| 同上：v1.1 用参数给开关 / 用环境变量给开关 | 接受；读出的四个数组与同内容合成标记表（v1.0 读出）逐值相同，dtype 相同 |
| 同上：解锁文件点名别的表 | 拒收 |
| 同上：表头里某个切片 SHA 被改（系统 1 的 Gdel） | 拒收（"slice 1: Gdel differs from the bound slice SHA"） |
| v1.1 读合成标记表 | 与 v1.0 的头信息和数组完全相同 |
| **CL162 第 2 阶段的 6 个合成运行用 v1.1 重跑**（与 v1.0 相同的命令：CPU、6 线程、预算 10,20,40；planted、noise、planted 打乱折 2、noise 重复、planted clip 5.0、heavy） | 6 个运行各 75 个输出文件，与 v1.0 当时的输出 `diff -rq` **0 处不同**；6 个比较输出（cmp_T6、T4、T5_noise、T5_planted、heavy、clip）逐字节相同 |

- 没有重跑的两项：
  - T8：全规模 GPU 运行，本任务只用 CPU；
  - 冒烟运行：用的是阶段 1 的 `code/` 而不是冻结的 `code_s2`，没有可比的 v1.0 输出。
- 重跑耗时 24:52–37:01（两批，每批 3 个并行）。

## 6. 解锁步骤（只写，未做）

前提，全部满足后才执行：
- (a) 种子 1 的打分完成，并按 CL169 的做法做了逐动作存储。这是一次登记用途内的真值访问，另行派发，记入访问日志。
- (b) Δ 已由审查方定下并写进派发。
- (c) 用户已裁定冻结 v1.1（另记冻结记录，绑定 `labels.py` 20be73b6… 与本转换器的 SHA）。
- (d) 运行派发写明解锁文件的完整内容或它的 SHA。

| 步 | 谁 | 做什么 |
|---|---|---|
| 1 | 执行方（241，CPU） | `python -B -m cl173.convert --system 20261006 --kind real --actions … --windows … --store … --cache cache_v2 --features policy_pipeline_v1_0/features --out <切片> --expect-actions … --expect-windows … --expect-store … --expect-cache b3beef9b…`，SHA 取自种子 1 打分报告与存储报告；再跑 `cl173.checks`，要求 `all_pass = true` |
| 2 | 执行方 | 先核对种子 2、3 两份切片的 `HEADER.json` 仍是第 7 节的 SHA；再 `python -B -m cl173.assemble --kind real --features … --out <真实表> <s20261006> <s20261007> <s20261008>` |
| 3 | 审查方（或用户） | 核对表头 `slices[*]` 的切片头 SHA、数组 SHA、来源 SHA 与三份切片和登记输入一致；然后签发解锁文件（第 5.2 节的 JSON），把内容或 SHA 写进运行派发 |
| 4 | 执行方 | 按派发写出解锁文件，核对其 SHA；在运行脚本里 `export CL162_REAL_LABEL_UNLOCK=<解锁文件>`，从 **v1.1** 代码目录运行 `python -B -m cl162.run_pipeline --labels <真实表> --delta <Δ mm> --clip none --band-scope listed --band-strata dev …`（其余参数与 T8 相同）。把解锁文件与它的 SHA 同 `CONFIG.json` 一起存档 |
| 5 | 执行方 | 不设环境变量时流程照旧拒收（与 v1.0 相同），可作为运行前的反向确认 |

两点注意：
- **必须显式传数值 `--delta`**。`run_pipeline` 的默认值 `--delta synthetic` 会用表中 JS0 推出 Δ，在真实表上那就成了由数据推出的阈值。v1.1 不改 `run_pipeline.py`，这一步只能靠派发和运行脚本保证。
- `run_pipeline` 的日志行仍写"labels opened (synthetic)"。这是未改文件里的固定文字；`CONFIG.json` 的 `label_header` 会记下真实标记。

## 7. 两份真实切片（留在 241 `/home/thsxw/cl131/cl173_converter/slices/`）

| 切片 | `HEADER.json` | `D.npy` | `Gdel.npy` | `JS0.npy` | `switch.npy` | 行数 |
|---|---|---|---|---|---|---|
| `s20261007_slice`（种子 2） | 55893d086de0fdd4ec7c99c1a204d4140e8c71130f5b3e7d127b43a0229a4af2 | 27b350e3526289f35a9bdc1c1b4b6911686230c07fe0a8a6615bd5b90badd157 | cd3fd27659943716968af24cae708081227358f5c6f19b16bd82bbfb3c0c02a9 | 95e69e3c929978239eb36ea76798a076ae77d84c2819bb410634d563ffbdf63b | b28317cce60924ba76d06e7fbfdc8158b7963d98c903ba1b58bea92d5877f799 | 动作 1,688,922；窗口 2,915；D 1,647,996；Gdel 34,370 |
| `s20261008_slice`（种子 3） | 30ce6ac2ec8c2ff00fcfa9e2065854e342df065e38ef9213568a4a08c6fb5f46 | 2c7eca0b0c11ef5be4a5b999ec95bfa3b9f70abfcb6a01b3bfb560cba89f2782 | ff1abdfea35e24222683e56a84fb2e33d4354f2425fa139ce446e45cb1dd8997 | fc26f97a59cca3603f12a51d97221d5ca7f7c0f423fb88c62edf23bf9357ee51 | 38c647c21a2c96872137cbd2b19b85bdcbc790c9af92960f254f30c68b0686c6 | 同左 |

- 两次转换的 `_repeat` 目录与上表逐字节相同。
- 转换各用时 7–12 s，核对各约 3:10。

## 8. 与派发字面的差别

1. **测试 1 的 pw、min6 列不是逐字节相同**（第 2 节）。原因是反向一步的浮点舍入，与正向转换器无关；正向输出与精确期望逐位相等。
2. **v1.1 的重跑不含 T8 与冒烟运行**（第 5.3 节），原因是只用 CPU，以及冒烟运行没有可比的冻结代码输出。
3. **在补充派发之外多做的核对与约束**（来自预部署审查）：
   - store 指纹对账本的逐动作核对：store 没有动作 ID，只比数值相等无法排除相等值之间的错位；
   - 合成标记切片的来源约束；
   - 真实输入必须带登记 SHA；
   - 组装器拒绝重复来源；
   - 解锁文件还要列出三份切片头的 SHA。
4. 补充派发 01 没有落成文件，本报告按用户消息里的原文执行。

## 9. 文件

- 本机 `T5\cl173_label_converter\`：
  - `REPORT_CL173.md`（本文件）、`CONVERTER_BINDING.md`、`REPORT_CL173_STOP_01.md`；
  - `code/`：`cl173/` 与 `tests/`；
  - `v1_1/`：`code/` 全树、`DIFF_v1_0_to_v1_1.patch`、`FILE_SHA_v1_0_vs_v1_1.txt`；
  - `remote/`：部署 tar、启动、状态、等待、取回脚本；
  - `results/`：取回的日志、核对 JSON、切片与表的 `HEADER.json`，取回时按远端 SHA 逐个核对一致。
- 241：
  - `/home/thsxw/cl131/cl173_converter/`：代码、真实切片、合成往返、日志、`run.sh` ea3df264…；
  - `/home/thsxw/cl131/policy_pipeline_v1_1/`：v1.1 代码、6 个重跑的输出与日志。
- 全部本机文件的 SHA：`SHA256SUMS_CL173.txt`。
