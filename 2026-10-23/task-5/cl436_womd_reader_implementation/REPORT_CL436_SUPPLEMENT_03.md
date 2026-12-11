# REPORT_CL436_SUPPLEMENT_03 — 复核后的收尾七项（未冻结）

2026-11-21（UTC+08:00）。派发 `cl461_cl436_supplement_03\PROMPT_CL436_SUPPLEMENT_03.md`（`373de1ea…`），依据 `cl460_resolution_check_cl436\RESOLUTION_CHECK_CL436_DEV19.md`（`a36b880c…`），起点 `dev19.tar`（`af8ee618…`）。只做派发列出的七项；CL308 回执绑定（`receipts.py` 的那部分与 `noise.py` 的 `Seal`）按派发未动。**仍未冻结。**

## 约束执行

- 没有用 workflow skill、子代理或多代理编排。
- 没有读或列任何 WOMD 评估真值、标注内容、确认集或封存集。真实提供者的演练只指向训练侧：源文件在 `/mnt/evo/thsxw/womd_train/converted_v2/`，原生代码与生成的 proto 在 `/home/thsxw/cl131/cl196_womd_stage0/`，UniTraj 源码在其固定路径；评估侧目录一次也没有列出或配置过。
- 冻结核心与规格未改；40 个冻结成员与 `dev19` 逐字节相同（`cl308ref/cl308_kernel.py` 也未变）。
- 241：每次先 `nvidia-smi`；`nice -n 19 ionice -c2 -n7`；没碰别人的进程，没用 sudo。全部测试都在 241 上跑。ssh 记录 #1074–#1178。

## 七项

**1. 无需真值的初始化移到访问记录之前。** 真实提供者的构造函数 `RealProvider.__init__` → `_prepare`（`provider.py:232-276`）现在在写 ACCESS 之前完成全部无标签准备，`consume_attempt` 仍紧贴第一次查找之前（`provider.py:282`）。准备工作包括：
- 检查 `real.stage0_code`、`real.unitraj_root` 两个配置键；
- 检查三份文件存在：Stage0 模块、`config.yaml`、`autobot.yaml`；
- 导入 CL196 Stage0 模块，并核它绑定的 UniTraj 根就是配置的那个；
- 解析两份 YAML，设好配置键，构造 `Stage0Dataset`；
- 检查生成的 `causal_labels_pb2.py` 存在并导入 `CausalLabels`；
- 检查标注文件存在（只看是否存在，不打开、不算摘要）。

任一步失败都按 `provider_setup` 停下，不写 ACCESS。`check_source_metadata`（`provider.py:79-112`）现在要求可信计数图覆盖整个普查：每个场景都有条目，条目是非空映射，键是字符串，值是 ≥1 的整数（布尔不算），且 SDC 本身计数为 1。空图、空条目、缺场景、字符串计数都在 ACCESS 之前停。原生 `preprocess/process` 包在 `_quiet()` 里（`provider.py:175-188, 308`），它打到 stdout/stderr 的东西在调用边界直接丢弃。

**2. 在 241 上用训练侧数据实跑真实提供者。** 演练脚本是 `standin/rehearse_real.py`，由替身干跑在独立子进程里调用，演练根是 `harness_<run>/rehearsal_real`。生产代码没有为演练做任何改动，只换了配置、放行与根目录。
- **数据：**
  - 训练分片 `00008`、`00020` 各取前 30 个可用场景（SDC 为车辆、第 20 帧有效），共 60 个真实训练场景。
  - 这两个分片里没有任何场景的 SDC 在第 21–50 帧出现无效帧，于是另取两个训练场景，在演练根里各存一份把一个 SDC 有效位（第 25 帧、第 50 帧）清零的副本，专门走"不合格"分支。合计 62 个场景。
  - 这两个训练分片与评估分片格式相同，也带 `raw_identity.jsonl` 与 Track.id 频数；可信计数图就从它取。
  - 训练侧没有 CausalLabels 文件，标注一步读的是演练脚本用真实生成 proto 在训练场景 ID 上写的合成 TFRecord。它检验的是分帧、解析、标注者并集、畸形字符串去重和可信连接，不涉及任何真实标注。
- **路径：** 定位 → 认证字节 → 精确顶层 ID 与 SDC → 30 个有效位 → 只有缓存且全有效才走原生路径 → 中心目标、掩码、形状、有限值 → 取 30×2 副本 → 标注。走的是生产的 `verify_release`、`check_source_metadata`、`select_provider`/`RealProvider.scan`/`annotations`。
- **结果：** 62 个场景全部扫描一次，访问记录在扫描开始时恰好写一条，扫描之前没有。

| 分支 | 场景数 |
|---|---|
| 走原生路径 | 51 |
| 合格但非缓存（只取有效位） | 9 |
| 有效位不全（派生副本，缓存行也不走原生路径） | 2 |

- 51 个原生目标都是 30×2 float64 的独立副本，全部有限；与独立参照（第 20 帧位置与航向下的旋转平移）最大相差 3.8e−6 m。
- 有效位与源文件一致；原生调用期间没有任何输出到达调用方。
- 标注：最终名单中 17 个场景有合成标注，各场景的选中集合与未解析数和独立期望逐一相同；名单外的记录被丢弃。
- 访问前的拒绝，每一种都在 ACCESS 之前停：
  - `provider_setup`：UniTraj 根缺失、proto 目录缺失、标注文件缺失；
  - `source_metadata`：计数图空条目、字符串计数、缺场景、整图为空、普查 SDC 不符。
- 访问后的单次读取规则：
  - 第三个场景摘要不符时，在已消费的 ACCESS 之后按 `source_authentication` 停；
  - 扫描失败后取标注、扫描前取标注，都按 `annotation_order` 停；
  - 同一运行根的新提供者按 `attempt_consumed` 停；同一提供者的第二次扫描按 `second_scan` 停。
- 演练类 24 项检查全部通过。
- **暴露的问题：** 生产代码在演练中没有出错。真实原生输出的类型都落在提供者的检查之内：场景与中心 ID 为 `numpy.str_`，`center_gt_trajs` 为 (60,4) float32，掩码为 (60,) float32，源 `valid` 为 (91,) bool；原生目标与独立的第 20 帧变换相差 3.8e−6 m（float32 路径）。只有演练脚本自己出过一次错：演练放行没把配置的种子封印列进根封印项，被 `verify_release` 正确拒绝，已在演练脚本里改正（`rehearsal_20a`）。

**3. 小支持格。**
- **联合端读闸：** 第 007 行改用 `.get` 读闸记录（`readings.py:133-136`）。抑制时写无端点行，保留 n 与闸状态。
- **联合端合并量：** 最终窗口数 ≤4 时，合并臂、终点 W1–W4、描述对比都不出点值与带，状态写 `suppressed_small_cell`（`readings.py:106-110, 180, 232`）。
- **step 1a：** 最终窗口数 ≤4 时，各目标只留抑制标记，分量表只写一行抑制行，前缀比对只留定义状态（`step1a.py:206-212`）。
- **种子端：** 历史三分位点的支持数改为贡献历史对象的场景数（`seed_main.py:216, 281-282`）。

**4. 行号与口径。**
- **第 028、033 行：** R² 中位数连同四分位与 F95 中位带记在第 028 行（`readings.py:147-156`），留出 R² 的中位数同样记在第 033 行；第 026、032 行不再出中位数。
- **第 007 行：** 见第 3 项。
- **第 002 行：** 对外的通过数按登记准则：容差与 Top-1 相同全部满足时为 W，否则不报数（`receipts.py:44-48`）；逐位相等的计数照旧另列在备注里。
- **CL429 计数：** 登记总体加 `fast_records = 31,736`（`receipts.py:192`）。预检核 C-train 十层合计等于 P3 中速加高速（`preflight.py:184-185`），并把十层合计交给第 269 行对账（`preflight.py:204`）。第 269 行把 36,854 条、31,736 条移动记录与 19,468 条高速格分三行列出（`readings.py:375-379, 458`）。

**5. N2 的逐键打分等价。** 替身 `harness_s02.keyed_scorer` 现在还比对 N2 两个幅度。每个键（场景、类型、出向槽、入向索引）比三样：ADE 是否逐位相同、相对本账本 S0′ 的增益、可评分状态（全部有限，原生行唯一且在首位）。比对对象是 CL308 独立打分器（`cl308ref/cl308_kernel.py` 原字节）与生产写出的 `eps0/eps1/actions.csv`，并要求两边的键集合完全相同。

**6. 替身的三处真实关系**（`standin/cohort.py`）：
- **对象计数：** stage-0 的 `N`、meta 的 `N_w`、历史特征的 `N_w` 与 `N/100` 都改为 `n_occ + L`，不含 ego。
- **伪真值回执：** 最大 D 为 0.0，与 PASS 一致。
- **CL429：** 计数改用登记值（静止 5,118，中速 12,268，高速 19,468，共 36,854）。十层计数各不相同，合计 31,736，等于中速加高速。同一格同一时刻的 `cv_e` 与 `u` 取自同一个跨种子共享的数组，一负一正；`u` 另有半样本众数。

**7. 重启先查重。** `run_seed` 的第一步是 `check_existing`（`seed_main.py:52-64, 100`），先于环境与放行检查：本种子在 `run/STATUS.json` 已有记录或已有 ACCESS 文件，就返回 rc 4，不写任何文件。替身新增 `relaunch_completed_seed_first_check_changes_nothing`：对已完成的种子分别用真实模式不带放行、以及违规线程数重启，STATUS 字节不变，不出 STOP。

## 顺手修掉的同类小问题

- 认证源场景时用精确的顶层 `id` 与元数据 `sdc_id`，与转换器的断言一致，不再截断 ID 或优先取元数据（`provider.py:296-300`）。
- 源 `valid` 若为 (T,1) 先压成一维再取帧（`provider.py:301-303`）。
- 两种提供者都只在本提供者完成扫描后才允许取标注（`provider.py:161-166, 327-332`）；扫描中途失败后，或扫描之前取标注，都按 `annotation_order` 停。

## 干跑结果

241 `/home/thsxw/cl436_womd_reader/harness_22`（部署目录 `dev_22`，就是本候选的部署包），rc 0，墙钟 34 分 37 秒，最大常驻内存约 874 MB。证据 `exec/STANDIN_EVIDENCE_22.json`，SHA-256 `5973088fee424b8823105e42898a0bbb408cb4b928f0cb981e0369f052829365`（241 上与本机一致）。

| 类 | 检查数 | 失败 |
|---|---|---|
| Boundary | 4 | 0 |
| Receipts/Scalar | 235 | 0 |
| Fit/Annotations | 198 | 0 |
| Pair | 136 | 0 |
| Draws | 74 | 0 |
| Placebo/Profile | 84 | 0 |
| Arms | 13 | 0 |
| Step 1a | 31 | 0 |
| Noise | 197 | 0 |
| Literals | 20 | 0 |
| Census/Forecasts | 61 | 0 |
| Rehearsal | 24 | 0 |
| **合计** | **1077** | **0** |

步骤错误记录为空。

**本轮新增的检查：**
- 第 028/033/007/002 行的投影；
- 小支持闸队列 `small_gate_support`：每颗种子 CV 配对只有 3 个，种子写出无端点的闸，联合完成，第 007 行端点为空，保留 n 与闸状态；
- 合并量与 step 1a 的小支持分支：见下文"关于 n ≤ 4"；
- N2 两幅度的逐键打分（6 组，键集合完全相同）；
- 已完成种子带缺失放行或违规线程数重启时，记录不变；
- 第 269 行与 C-train 十层合计 31,736；
- 真实提供者演练（Rehearsal 类）。

**关于 n ≤ 4：** 我先试了一个最终窗口只有 4 个的队列，三颗种子都在 `arms` 阶段以有界的 `unexpected_ValueError` 停下，原因是冻结的臂内核不能对这么少的场景打分。所以已完成的运行到不了 n ≤ 4 的联合端。为了让这些分支真正执行，干跑在进程内对完成的基线运行的副本重跑生产联合程序，只把 readings 与 step 1a 的小格门槛调到大于 n；结果完成，所有合并行无点值无带并带抑制标记，step 1a 只写一行抑制行，目标只留抑制标记，终点全为 NA。

**真实回执检查出现的新情况：** 241 上 CL308 第一波的 `SEED_SEAL_20261006.json` 现在已经产出，20261006 的回执件齐了。现行绑定器读齐后在"gate P code differs from the producer pin"处拒绝，正是复核判断 2 所说的情形（第一波获准沿用的旧共享回执与后来的 pin 逐文件不等）。按本补充，CL308 回执绑定留待第二波派发后处理，本轮没动 `receipts.py` 的这部分；替身把这一已知状态钉成检查，状态一变检查就会失败。20261007 仍缺封印，20261008 仍缺 R，与上一轮相同。

## 新候选

`exec/stage/dev22.tar`，SHA-256 `c08bc01bad0cda6b6743d67fe284d43bcc5f5eb9c1737c69a0844da9abcfb163`；逐文件摘要见 `CODE_SHA256SUMS.txt`（同 `exec/stage/dev22.tar.sha256`）；证据 `exec/STANDIN_EVIDENCE_22.json`（SHA `5973088fee424b8823105e42898a0bbb408cb4b928f0cb981e0369f052829365`），演练证据在其 `rehearsal` 段与 241 的 `harness_22/rehearsal_real/REHEARSAL_EVIDENCE.json`。`FREEZE_CANDIDATE_CL436.md` 已更新。**未冻结。**
