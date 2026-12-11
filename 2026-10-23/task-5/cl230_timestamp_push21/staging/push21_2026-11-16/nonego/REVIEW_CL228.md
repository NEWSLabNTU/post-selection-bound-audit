# REVIEW CL228：非自车登记草稿 v0.3 的确认复审

- 派发 `PROMPT_CL228_nonego_v03_confirm.md`，本机实测 SHA `de08f773366c7f10fb6e49f258fcdfca372e64d7dbb1afb1d362642f61fb48e3`，与用户消息一致。2026-11-16，+08:00。
- 只读本机文件。没有联网，没有连接服务器，没有运行任何训练、前向、账本或评分代码，没有读真值或真实标签，没有修改已有文件。本目录只新写了本文件。
- 三份输入逐个重算 SHA，全部一致（第 5 节）。
- 下文 `v0.3:N` 指 `NONEGO_ORACLE_REGISTRATION_v0_3_DRAFT.md` 第 N 行，`v0.2:N` 指 v0.2 草稿第 N 行。
- 分级：**甲** = 会导致实施分歧、可事后挑选或无法计算；**乙** = 文字不清，但不改变结果；**丙** = 无法确认。
- **独立性说明**：派发要求"Codex 新会话，不用做过 CL227 的会话"。本复审由 Claude（Opus）在一个新会话中完成，不是做 CL227 的那个会话。但同一账户的自动记忆里有一条 CL227 结论的摘要（6 个甲项的标题），开工时已在上下文中。逐项核对时我以 REVIEW_CL227 原文为准，没有依赖那条摘要。是否算满足派发的独立性要求，请审查方判断。

---

## 0. 一页结论：**改后可冻结**

- **问题 1**：REVIEW_CL227 的甲 1–6、乙 1–17 共 23 项，在 v0.3 中**全部已落实**。替换文字几乎逐字采纳。只有两处是等价改写，不改变含义：甲-1 的 `bound_seed2.json` 全长 SHA 移进第 2 节表；甲-4 第 5 步的"分析候选窗口"改为"第 1–3 步后的候选窗口"。丙 1–3 写进了第 9 节。
- **问题 2**：除上述各项与版本说明外，还有 5 处措辞或绑定上的改动，都不改变规则（第 2 节）。规则组合 **R1、E-c、T-b、V-a、历史照收、阈值 2,400 未被改变**：
  - R1 的哈希串逐字等价（v0.2 的 `window_id` 就是 v0.3 的 `ego_window_id`）；
  - E-c、V-a、历史照收三条与 v0.2 逐字相同；
  - 2,400 照旧；
  - T-b 只是写定了实施细节。
- **问题 3**：第 2 节两张表共 36 个 SHA。
  - 33 个已重算本机副本，**全部相符**；
  - 3 个只在 241 上：dev H5、`provenance.jsonl`、两份 B6 `records.csv`。它们以 `SHA256SUMS_CL133.txt` 与 REPORT_CL178 第 92–93 行为依据，**也都相符**；
  - 没有不符项。
- **问题 4**：发现 **2 处新的甲级问题**。两处都来自 v0.3 新增的第 6.5 条那句"经 `wrap_cl168.py` / `wrap_cl176.py` 调用……期望 SHA 来源照 CL183 v5 的做法"。v0.2 只写"照 CL168 / CL176 的定义"，两处问题当时都还隐着，CL227 也没有指出。
  1. **甲-A**：`wrap_cl168.py` 的 `--m-mm` 是必填参数（`wrap_cl168.py:113`），决定 CL168 表 4 第 2 项的分类。v0.3 没有给值，而 v0.3:110 又说 Δ 不作为非自车的实用边际。执行方只能自己选。
  2. **甲-B**：`wrap_cl176.py` 必需每颗种子的 B7 逐窗表（`--b7-a/--b7-b`，`wrap_cl176.py:160–169`），`cl176_cross.py` 还自己核对 `cl172_sampler.py` 的 SHA（`cl176_cross.py:31`）。这张表由 `cl172_run.py` 生成，它同时写出 B8 表。但 `cl172_run.py` 与 `cl172_sampler.py` 都不在 v0.3 第 2 节，B8 输出算不算本实验的结果也没有写。

  另有 5 处乙级问题（第 4 节）。最需要先改的是第 7A.4 条与第 7.5 条前半在"冻结之后、读真值之前"这一段的口径不一致。

  第 3.4 条与第 8.2 条之间没有矛盾：第 8.2 条的等式按代码是恒成立的（第 4 节"已核无矛盾"）。第 5 节与第 7A 节之间也没有矛盾。

两处甲级的改法都只是补一句话和两行绑定，不需要再做可行性检查。改完即可冻结。

---

## 1. 问题 1：逐项落实

| 项 | 结论 | v0.3 行号 | 说明 |
|---|---|---|---|
| 甲-1 账本数值协议 | 已落实 | 52；33（`bound_seed2.json` 全长 SHA）；116（7.3 增头部核对）；136（8.3） | 替换文字逐字采纳。"（f8ef0dcb…，填全长 SHA）"改为在表中给全长 SHA，等价 |
| 甲-2 H̄^del 两种口径 | 已落实 | 93；107 | 第 62 行替换与第 70 行补句均逐字采纳 |
| 甲-3 指定中心模式 | 已落实 | 69–74；75（头部含两种模式的规则） | 逐字采纳。执行时还需注意的细节见乙-D |
| 甲-4 执行顺序与代码冻结 | 已落实 | 121–130（第 7A 节）；115（7.2）；118（7.5 补句）；137（8.4）；46（`cl169_store` 绑定，对应 (e)） | 第 7A 节第 5 步把"分析候选窗口"改为"第 1–3 步后的候选窗口"，第 7 步多列了"分层"，都等价或更清楚。与第 7.5 条的口径问题见乙-A |
| 甲-5 计数复现来源 | 已落实 | 59；114（7.1 指向第 3.4 条）；134 | 逐字采纳，并补了 173 |
| 甲-6 绑定不全 | 已落实 | 29–30；33–36；38；43–49 | 所列各项均已给全长 SHA；第 38 行"新代码只能包装调用"逐字采纳。新暴露的缺口见甲-B |
| 乙-1 窗口主键 | 已落实 | 61；58（`ego_window_id`） | |
| 乙-2 scenario_id / sdc_id 来源 | 已落实 | 56 | |
| 乙-3 等式断言 | 已落实 | 135 | |
| 乙-4 B6 对账 | 已落实 | 83 | |
| 乙-5 无效原因优先级 | 已落实 | 81 | 括号内"H 按 0"同时改成了"替换类量按 0"，见乙-C |
| 乙-6 V-a 写进解释边界 | 已落实 | 141 | |
| 乙-7 速度分层 | 已落实 | 106 | |
| 乙-8 涉及自车的分层 | 已落实 | 104 | |
| 乙-9 `H_same` 出处 | 已落实 | 96 | |
| 乙-10 W̄ 与 E_rand 公式 | 已落实 | 94 | |
| 乙-11 可加性读法 | 已落实 | 97 | |
| 乙-12 跨种子定义域与带 | 已落实 | 99、101 | |
| 乙-13 解锁绑定 | 已落实 | 82 | |
| 乙-14 运行次数 | 已落实 | 130（第 7A 节第 8 步） | |
| 乙-15 打乱未来帧测试口径 | 已落实 | 135 | |
| 乙-16 "策略阶段结束" | 已落实 | 10 | |
| 乙-17 停止之后的去向 | 已落实 | 119 | |
| 丙 1–3 | 已写入 | 144 | 按 REVIEW_CL227 的处理建议 |

---

## 2. 问题 2：v0.2 → v0.3 的全部改动

逐行 `diff` 的结果：v0.2 第 1、3–5、10、18、24、26–28、30、34–38、43、46–47、51、53–55、59、61–65、67、69–70、77–81、85–88、92 行有改动，第 94 行后新增一行（v0.3:144）。

### 2.1 有对应依据的改动

| v0.3 行 | 改动 | 归属 |
|---|---|---|
| 1、3、4、5 | 版本号；状态改为"待用户同意后冻结"；依据中加 REVIEW_CL227；版本说明 | 版本说明 |
| 10 | 乙-16 | 乙-16 |
| 18 | 节名改为"输入与代码绑定" | 甲-6 |
| 29–30、33–36、43–45、47–49 | 新增绑定行 | 甲-6 |
| 46 | `cl169_store.py` | 甲-4(e) |
| 52 | 数值协议 | 甲-1 |
| 56–61 | 第 3 节重排：3.1 补乙-2；3.3 改用 `ego_window_id`；新增 3.4（原 3.3 后半）；原 3.4、3.5 顺延为 3.5、3.6 | 乙-1、乙-2、甲-5 |
| 69–75 | 第 4.5、4.6 条 | 甲-3 |
| 81–83 | 第 5.3–5.5 条 | 乙-5、乙-13、乙-4 |
| 89、93–94、96–97、99、101 | 第 6 节各量 | 甲-2、乙-9 至乙-12 |
| 104、106–107 | 分层与同窗对照 | 乙-8、乙-7、甲-2 |
| 114–119 | 第 7 节 | 甲-5、甲-4、甲-1、乙-3、乙-17 |
| 121–130 | 第 7A 节 | 甲-4、乙-14 |
| 134–137 | 第 8 节 | 甲-5、乙-3、乙-15、甲-1、甲-4 |
| 141、144 | 第 9 节 | 乙-6、丙 1–3 |

### 2.2 REVIEW_CL227 没有要求、版本说明也没有提到的改动

1. **v0.3:26 与 28–32**：表中写入器一行加了文件名；cache_v2 一行删去"（提供窗口集合与 window_id）"；两行 checkpoint 删去"的"。SHA 与 v0.2 逐字相同。只是措辞。
2. **v0.3:42、50**：补绑了 `cl131` 工具包 8 个文件与 `s0_readonly_stats.sh`。REVIEW_CL227 甲-6 没有列这两项，但它们与 REVIEW_CL227 第 4 节所记的 SHA 相同，本机重算也相符。属于补绑，不改变规则。
3. **v0.3:66（第 4.2 条）**：
   - 改动：候选池的说法由"锚点帧及以前有有效帧的全部对象减去中心"改为"重算得到的历史有效对象减去中心"，补了代码出处和"断言 `|E_w| == L_w`"，"候选顺序"并入同一句。
   - 判断：两种说法按代码是同一集合。`native_rows.count_pool` 数的是历史段任一帧有效的对象（`native_rows.py:166–180`），`cache_build.py:221` 断言重算池的大小与它相等。所以这是措辞对齐代码，不改变定义。
4. **v0.3:79（第 5.1 条）**：注明"（`cl131.scoring`）"，与第 7A 节第 6 步一致，不改变定义。
5. **v0.3:87、98（第 6 节导言与第 6.5 条）**：
   - 导言注明了 `cl152_desc.agg` / `band` 与城市表。
   - 第 6.5 条新增"经 `wrap_cl168.py` / `wrap_cl176.py` 调用冻结的 `cl168_cross.py` / `cl176_cross.py`，期望 SHA 来源照 CL183 v5 的做法，调用前核条目出现次数"。这句不来自 REVIEW_CL227。它本身不改变规则，但带出了甲-A、甲-B 和乙-B。

另有两处由甲-3 替换文字带来的细微变化，在 REVIEW_CL227 的建议之内：

- T-b 的触发条件在"T1 不过"之外加了"或重算报错"。这与自车 `cache_build.py:189–193` 的做法相同。
- v0.2 第 4.6 条的"打乱未来帧"测试移到了第 8.2 条。

**建议**（乙-E）：在 v0.3:5 的版本说明里补一句，列出以上 5 处。

### 2.3 规则组合核对

| 规则 | v0.2 | v0.3 | 结论 |
|---|---|---|---|
| R1 | 36：`"cl225|" + window_id + "|" + center_id`，window_id = cache_v2 原样 | 58：`"cl225|" + ego_window_id + "|" + center_id`，ego_window_id = cache_v2 原样 | 哈希输入逐字相同；平局规则相同 |
| E-c | 45 | 68 | 逐字相同 |
| T-b | 46：允许退回原生 | 69–74：先指定中心，T1 不过或报错再试原生，都不过记无效 | 规则不变，只写定了实施细节 |
| V-a | 52 | 80 | 逐字相同 |
| 历史照收 | 37 | 60 | 逐字相同 |
| 阈值 2,400 | 78 | 115 | 数值与"或任何一个 vehicle-day 没有有效窗口"均不变 |

其他固定数值也逐个核对了，与 v0.2 一致：2,915、2,742、1,683,374、600.6 / 605.7 / 594.9 mm、98.75%、1e-5 m、1e-3 m（= 1.0 mm）、20 窗重复前向、Δ = 3.1852250056378315 mm、30,763。173 是新写入的数，2,742 + 173 = 2,915。

---

## 3. 问题 3：第 2 节 SHA 表核对

依据一栏中，"本机重算"给出的是本机副本路径（`T5` 相对路径，另注明者除外）；"241"一栏写明以哪份清单或报告为准。

### 3.1 数据与模型（v0.3:24–36）

| 输入 | v0.3 的 SHA | 依据 | 结论 |
|---|---|---|---|
| dev H5 `0.h5` | `ab698b23…34fa` | 241；`cl133_dev_to_241_and_783/SHA256SUMS_CL133.txt` 中 `/mnt/evo/…/h5_b1/0.h5` 一行 | 相符 |
| `provenance.jsonl` | `06a8e24c…3173` | 241；同上清单 `…/h5_b1/provenance.jsonl` 一行 | 相符 |
| 写入器 | `651d3030…3af7` | 本机重算 `cl133_dev_to_241_and_783/tools/base_dataset_provenance_cl133.py` | 相符 |
| `autobot_read_config.json` | `c9986209…4103` | 本机重算 `cl133_dev_to_241_and_783/deploy/inputs/…` 与 `cl131_post_seed2_tools/tests/fixtures/…` | 相符 |
| cache_v2 `HEADER.json` | `b3beef9b…d002` | 本机重算 `cl135_seed2_formal_labelfree/results/s7/cache_v2/HEADER.json` | 相符 |
| cache_v2 `WINDOWS.jsonl` | `0cf18363…bc57` | 本机重算同目录 | 相符 |
| 场景清单 241 副本 | `8b6ee1db…093c` | 本机重算 `cl135_seed2_formal_labelfree/results/sevena/dev_scene_manifest_241paths.json` | 相符 |
| 场景清单原件 | `31a32838…5e75` | 本机重算 `cl63_serial_driver/dev_inputs/dev_scene_manifest.json`；另见 SHA256SUMS_CL133 | 相符 |
| `dev_targets_ego.csv.gz` | `b8437ddb…8c28` | 本机重算 `cl63_serial_driver/dev_inputs/dev_targets_ego.csv.gz` | 相符 |
| 种子 20261007 checkpoint | `e5faf007…8645` | 本机重算 `cl189_cross_seed_wrappers/ckpt/seed2_epoch=100-b32f9d9371c094e85.ckpt` | 相符 |
| 种子 20261008 checkpoint | `2fc343be…d381` | 本机重算 `cl189_cross_seed_wrappers/ckpt/seed3_epoch=100-b64f61b32ff894cdf.ckpt` | 相符 |
| `bound_seed2.json` | `f8ef0dcb…c0b6` | 本机重算 `cl131_post_seed2_tools/phase_b/bound_seed2.json` | 相符 |
| B6 `records.csv` 种子 20261007 | `428796bd…06e4` | 241；REPORT_CL178（4d5ed957…）第 92 行，`/home/thsxw/cl131/cl178_b6/s2/run1/records.csv` | 相符 |
| B6 `records.csv` 种子 20261008 | `242e06e3…643d` | 241；REPORT_CL178 第 93 行，`…/s3/run1/records.csv` | 相符 |
| 自车 `window_quantities.csv` 种子 20261007 | `bb77c1e1…c767` | 本机重算 `cl152_seed2_oracle_descriptives/results/out/window_quantities.csv` | 相符 |
| 自车 `window_quantities.csv` 种子 20261008 | `31e802aa…127d` | 本机重算 `cl167_seed3_scoring_and_descriptives/results/out/window_quantities.csv` | 相符 |
| 城市表 | `8998cbaa…c2df` | 本机重算 `D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\splits\development_v2_full_recordings.csv`（另有 `task-3\task_B_stage\repro\` 副本，同值）；与 `cl168_cross.py:35` 的 `REGISTERED['city_csv']` 相同 | 相符 |

### 3.2 既有代码（v0.3:42–50）

全部本机重算，全部相符：

| 文件（本机路径） | SHA 前 8 位 |
|---|---|
| `cl131_post_seed2_tools/tools/cl131/cache_build.py` / `common.py` / `ledger.py` / `native_rows.py` / `scoring.py` / `semantics.py` / `model_adapter.py` / `invariants.py` | `b3d4303c` / `26b6cd53` / `45cecb1b` / `a0141efd` / `3c8b4678` / `ca3bd07a` / `24348af8` / `d63d43a6` |
| `cl100_f3_scorer/ego_scorer.py` / `reference_predictors.py` | `2c422b83` / `c742eae5` |
| `cl173_label_converter/v1_1/code/inputs/stat_inference.py`（`cl162_policy_pipeline_code/code/inputs/` 副本同值） | `f102a34b` |
| `cl152_seed2_oracle_descriptives/cl152_desc.py` | `072fa085` |
| `cl169_seed3_posthoc_replication/cl169_store.py` | `cfdd44d3` |
| `cl172_additivity_and_cheap_estimators/cl172_analysis.py` | `60965bf6` |
| `cl168_cross_seed_s2_s3/cl168_cross.py` / `cl176_cross_seed_additivity/cl176_cross.py` | `ed64ad2a` / `20dabc5a` |
| `cl189_cross_seed_wrappers/wrap_cl168.py` / `wrap_cl176.py` | `23967589` / `73866feb` |
| `cl225_nonego_feasibility/s0_readonly_stats.sh` | `aa5c52c4` |

36 个 SHA 全部与 v0.3 表中的全长值逐字相同。**没有不符项，也没有无法核对的项**。241 上的 3 个文件以上述清单或报告为准，未重算。

顺带一条乙级观察（不影响核对）：表中多数代码只给了文件名，没有给路径。本机有多个同名副本（如 `stat_inference.py` 有 3 份），但 SHA 已唯一确定内容，所以不构成歧义。

---

## 4. 问题 4：新矛盾与执行方仍需自行选择之处

### 甲级

#### 甲-A 跨种子包装脚本的 `--m-mm` 没有给值（v0.3:98、110）

- **问题**：
  - `wrap_cl168.py` 的 `--m-mm` 是必填参数，没有默认值（`wrap_cl168.py:110–114`）。它替换 `cl168_cross.M_MM` 与 `classify` 的默认值（`:125`、`:141–142`），决定 CL168 表 4 第 2 项"迁移收益 > m / 在 ±m 之内 / < −m"的计数（`cl168_cross.py:108–110`、`:363–366`）。
  - 第 6.5 条要求经包装脚本运行，第 6.8 条要求全部结果固定报告，但全文没有给 m 的值。v0.3:110 还写明 Δ"不作为非自车的实用边际"。
  - 执行方因此至少有三种选法：沿用 CL168 / CL183 的 3.2495481599264366（CL183 v5 第 13 行的做法）；用 Δ；用非自车 S0 推出的新值。三种选法报出的表 4 第 2 项不同。
  - 表 4 第 1 项（同一动作的窗口数）不依赖 m，`wrap_cl176` 的 `SAME_A_TARGET` 取的就是这一项，所以 m 只影响表 4 第 2 项。
- **原文**（v0.3:98）："经 `wrap_cl168.py` / `wrap_cl176.py` 调用冻结的 `cl168_cross.py` / `cl176_cross.py`，期望 SHA 来源照 CL183 v5 的做法，调用前核条目出现次数"
- **建议替换**（取值由审查方或用户定；下面按 CL183 v5 的现成做法写，不引入新规则）：
  > ……调用前核条目出现次数。`wrap_cl168.py` 的 `--m-mm` 取 3.2495481599264366（同 CL168 原派发与 CL183 v5，只为使 CL168 表 4 第 2 项与自车各种子对可比）；该项只报点值，不作非自车实用边际的解释（见"不做"一节对 Δ 的说明）。

  如果不希望报这一项，另一种写法是："CL168 表 4 第 2 项不进入本实验报告；`--m-mm` 仍取上值，只为使包装脚本可运行。"两种写法选一种即可。

#### 甲-B B7 逐窗表的生成代码与抽样器没有绑定；B8 输出的地位未定（v0.3:47、97、102）

- **问题**：
  - `wrap_cl176.py` 对每颗种子都要求 `--b7-a/--b7-b` 与对应的期望 SHA（`wrap_cl176.py:160–169`）。`cl176_cross.py` 逐窗用它们对账 R²（`cl176_cross.py:135–139`，找不到行即停）。
  - 这张表是 `cl172_run.py` 写出的 `PER_WINDOW_B7_<seed>.csv`（`cl172_run.py:508`）。CL183 v5 第 30 行就是直接运行 `cl172_run.py`，并照 CL172 跑两次、要求逐字节相同。
  - `cl172_run.py` 导入 `cl172_sampler`（`cl172_run.py:19`），`cl176_cross.py` 也在 `REGISTERED['cl172_sampler']` 里核对它的 SHA（`cl176_cross.py:31`）。
  - v0.3 第 2 节只绑定了 `cl172_analysis.py`，没有绑定 `cl172_run.py`（`33310765…`）与 `cl172_sampler.py`（`e4afc1bb…`）。
  - `cl172_run.py` 同时写出 B8（廉价估计）的表与逐窗文件（`cl172_run.py:249–348`、`:509`）。v0.3 既没有说 B8 不做，也没有说要报；第 6.8 条"全部结果固定报告"又会把它卷进来。
  - 执行方因此要自己决定：用 `cl172_run.py` 还是新写代码生成 B7 表；B8 输出报不报；B7 表跑几次。
- **建议**：
  - 在第 2 节"既有代码"表补两行：
    > | `cl172_run.py`（生成 `wrap_cl176.py` 所需的 B7 逐窗表） | `33310765ebf7c760e2b43209b7cb0bfe3d36da2ecc7dd99a6413ca333a78c449` |
    > | `cl172_sampler.py`（`cl172_run.py` 与 `cl176_cross.py` 核对的抽样器） | `e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08` |
  - 在第 6.4 条末尾补一句：
    > 逐窗表由 `cl172_run.py` 直接运行生成（每颗种子跑两次，要求逐字节相同，同 CL183 v5 第 3 节）；其 `PER_WINDOW_B7_<seed>.csv` 作为第 6.5 条的输入。`cl172_run.py` 同时写出的 B8 输出不进入本实验报告。
  - 第 7A 节第 4 步"后续代码"中的"可加性"相应包括 `cl172_run.py` 的调用。

  （本机已重算：`cl172_additivity_and_cheap_estimators/cl172_run.py` = `33310765…c449`，`cl172_sampler.py` = `e4afc1bb…9d08`，与 `SHA256SUMS_CL172.txt` 第 8、9 行相同。）

### 乙级

#### 乙-A 第 7A.4 条与第 7.5 条前半：冻结之后、读真值之前的口径（v0.3:118、126）

- 第 7.5 条前半说"在任何真值读取之前发现的，可按版本记录修复后重做"。第 7A.4 条又说代码冻结后"一律不改；需要改动按第 7.5 条后半处理"，也就是停下由用户裁定。
- 第 7A 节第 4 步之后、第 5 步（掩码预读）之前的这一段，两条给出不同的处理方式。这一段还没有读过任何真值，所以哪种处理都不会造成事后挑选，但执行方要自己选。
- **建议**：把 v0.3:126 的最后一句改为：
  > 此后到交付为止，这些代码一律不改。在第 5 步之前发现需要改动的，按第 7.5 条前半处理：修复后从受影响的步骤起重做，重新冻结并记 SHA；在第 5 步及以后发现的，按第 7.5 条后半处理。

#### 乙-B 期望 SHA 清单没有指名；"出现次数"没有写成"恰好一次"（v0.3:98）

- CL183 v5（第 12 行）写明：种子输入的期望 SHA 从产出任务的 `SHA256SUMS_*.txt` 以 `list::` 读取；中间产物（CL168 表 3 / 表 4、B7 正式表）先只追加写入 `SHA256SUMS_CL183_STAGE.txt`，条目名用 241 绝对路径，调用前按出现次数核为**恰好一次**，不以包装器的去重检查代替。
  - 包装器自己的检查只要求 SHA 去重后唯一（`wrap_cl168.py` `read_sha_list` 中的 `len(set(hits)) != 1`），同一条目重复出现但 SHA 相同仍会通过。
- v0.3 只写了"照 CL183 v5 的做法，调用前核条目出现次数"，没有指名本实验用哪两份清单，也没有写"恰好一次"。这不改变结果。
- **建议**：
  > 种子输入（`actions.csv`、`windows.csv`、逐动作存储、`window_quantities.csv`）的期望 SHA 从产出它们的那一步的 SHA 清单以 `list::` 读取；CL168 表 3、表 4 与 B7 正式表先只追加写入本实验的 STAGE 清单，条目名用 241 绝对路径，调用前核为恰好出现一次。CL168 表 4 没有 `--expect-*` 参数，调用前另从 STAGE 清单核对后再传入（同 CL183 v5）。

#### 乙-C 第 5.3 条"替换类量按 0"与 H̄^{del,all}（v0.3:81、93）

- v0.3:81 的括号写的是"L_w = 0 的照常计入（替换类量按 0）"。第 93 行写定 H^del_w 在 L_w = 0 时也记 0，H^{del,all}_w 则照常取 max(0, 最优删除)。
- 第 93 行已经写得很清楚，两处不会算出不同的数。但第 81 行容易被读成"删除类量在 L_w = 0 时照常计算"。
- **建议**：第 81 行括号改为"（替换类量与 H^del 按 0；H^{del,all} 与 S0 照常计算，见第 6.2 条）"。

#### 乙-D 指定中心模式中 `tracks_to_predict` 的键（v0.3:70）

- 写入器第三分支只用 `tracks_to_predict` 的键，并以 `id in track_infos['object_id']` 过滤（写入器 `:338–345`）。值不被读取，所以"{center_id: …}"里的"…"无关紧要。
- 但如果键的类型或字符串形式与场景轨迹的 `object_id` 不同（例如用 provenance 的字符串，而场景键是别的类型），该中心会被静默过滤掉。结果是每窗都在指定中心模式报错，全部退回原生模式，读 `object_summary` 的窗口范围随之扩大。
- 张量仍受 T1 逐位约束，所以不改变结果，但会改变第 4.5 条要报的计数和未来信息的披露范围。
- **建议**：第 70 行补一句：
  > 键取场景 `tracks` 中该对象的原始键（与写入器 `track_infos['object_id']` 的元素同型同值，构建时断言 `str(键) == center_id`），值不被读取，可置空字典。

#### 乙-E 版本说明不全（v0.3:5）

见第 2.2 节：补列那 5 处改动。

### 已核无矛盾

- **第 3.4 条与第 8.2 条**：
  - 第 3.4 条用自车 meta 复现计数；第 8.2 条在缓存建成后逐窗断言非自车的 `N_w`、`L_w`、`n_occ` 与同窗自车相同，候选池 ∪ {中心} = 自车候选池 ∪ {sdc}。
  - 这些等式按代码恒成立：重算记录里的对象集合是场景中历史段有效的全部对象，与以谁为中心无关（`native_rows.recompute` 的 `order`、`count_pool`，`native_rows.py:150–180`）；`n_valid` = min(对象数, A)（`cache_build.py:223`）。
  - 抽中的中心按合格条件在锚点帧有效，所以本身也在这个集合里。
  - 因此第 8.2 条不会在 T-b 通过的窗口上误停，两条的分工也清楚：前者在构建前，后者在构建后。
- **第 5 节与第 7A 节**：
  - 第 5.2–5.3 条要用掩码，第 7A 节第 5 步给出了读掩码的时点与方式；
  - 第 5.4 条的 `check_split` 与访问记录，对应第 7A 节第 5、6 步；
  - 第 5.5 条的 B6 对账在第 7A 节第 6 步，失败时按第 7.4 条停止、按第 7.5 条后半由用户裁定，两条一致；
  - 第 7A 节第 8 步的第二次复现运行也是一次读真值，照第 5.4 条单独记录即可，不矛盾。
- **第 6.5 条与 CL183 v5 的期望 SHA 做法**：方向一致。v0.3 缺的是 m（甲-A）、B7 表的来源（甲-B）与清单名（乙-B），见上文。
- **第 6.5 条的对账目标**：`wrap_cl168` / `wrap_cl176` 的 RECON 与自迁移目标取自各种子的 `T1_B1.csv`。`cl152_desc.py:482` 原生写出这个文件，第 7A 节第 6 步的"描述量包装"会产出它。不需要另写。

### 丙级

- **丙-A**：`wrap_cl168` / `wrap_cl176` / `cl172_run.py` 在非自车输入上能否不报错跑完（例如是否还有隐含的自车假设），按派发不运行任何代码，无法确认。CL183 v5 第 11 行记"`cl172_run.py` 没有种子专属的写死取值（CL189 已核）"，包装脚本替换的是种子专属值，这只能说明种子维度可以替换。第 7A 节第 4 步要求在合成数据上通过测试，届时会暴露。
- **丙-B**：241 上的 3 个文件（H5、provenance、B6 `records.csv`）未重算，只以清单或报告原文为准（第 3.1 节）。
- **丙-C**：独立性，见文首说明。

---

## 5. 读过的文件及 SHA

派发列出的输入（逐个重算，全部一致）：

| 文件（`T5` 相对路径） | SHA-256 | 核对 |
|---|---|---|
| `cl228_nonego_v03_confirm/PROMPT_CL228_nonego_v03_confirm.md` | `de08f773366c7f10fb6e49f258fcdfca372e64d7dbb1afb1d362642f61fb48e3` | 与用户消息一致 |
| `cl225_nonego_feasibility/NONEGO_ORACLE_REGISTRATION_v0_3_DRAFT.md` | `a3e903d08ca13911cfcc2cff0fef42ee991b8662922913beda6495c6c752e5c1` | 一致 |
| `cl225_nonego_feasibility/NONEGO_ORACLE_REGISTRATION_v0_2_DRAFT.md` | `777c993d6c6882ee0d906e8b8f461b16bfa8606c357970cffbe9197e1c293426` | 一致 |
| `cl227_nonego_registration_cross_review/REVIEW_CL227.md` | `cbbc43acc32a609190fb272182a68140ee7fb1f9f372e8700bdcb8f261bbb8e7` | 一致 |

第 2 节表中的 33 个本机文件：路径与结果见第 3 节，全长 SHA 与 v0.3:24–50 逐字相同，此处不重复。

为第 3、4 节另外读过或核对的文件（只读）：

| 文件 | SHA-256 | 用途 |
|---|---|---|
| `cl183_seed1_cross_seed_and_slices/PROMPT_CL183_seed1_cross_seed_and_slices_v5.md`（第 1–13、22、30 行） | `8f4a4e0fc77c17f4cab0c41f8ef598e6c1489e2801de6c8e3f72074095054363` | 期望 SHA 做法、m 的取值、`cl172_run.py` 的用法 |
| `cl168_cross_seed_s2_s3/REPORT_CL168.md`（第 84–95 行） | `db732e331bca89b1a605b064d09872137fe3a5ccc28587a1fe0de8ba1f262dce` | 表 4 与 m |
| `cl178_b6_ego_vs_nonego/REPORT_CL178.md`（第 88–93 行） | `4d5ed9573bf6c1bce29da967a948c027e1f1261a7111aca80237b5824125945f` | 241 上 `records.csv` 的 SHA |
| `cl189_cross_seed_wrappers/wrap_cl168.py`（全文前 200 行） | `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301` | `--m-mm`、期望 SHA 读取 |
| `cl189_cross_seed_wrappers/wrap_cl176.py`（第 1–30、160–175 行） | `73866feb3d791da302740d5d19af0adf165c57a78e8d34d688c072a647ce1dbf` | B7 输入 |
| `cl168_cross_seed_s2_s3/cl168_cross.py`（第 28–130、380–420 行） | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` | `M_MM`、`REGISTERED`、对账 |
| `cl176_cross_seed_additivity/cl176_cross.py`（检索） | `20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d` | `REGISTERED['cl172_sampler']`、B7 对账 |
| `cl172_additivity_and_cheap_estimators/cl172_run.py`（检索） | `33310765ebf7c760e2b43209b7cb0bfe3d36da2ecc7dd99a6413ca333a78c449` | B7 / B8 输出 |
| `cl172_additivity_and_cheap_estimators/cl172_sampler.py`（只核 SHA） | `e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08` | 甲-B |
| `cl131_post_seed2_tools/tools/cl131/native_rows.py`（第 125–180 行） | `a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa` | 第 8.2 条等式 |
| `cl131_post_seed2_tools/tools/cl131/cache_build.py`（第 180–235 行） | `b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3` | 同上；T-b 触发 |
| `cl133_dev_to_241_and_783/tools/base_dataset_provenance_cl133.py`（第 318–350 行） | `651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7` | 乙-D |
| `cl152_seed2_oracle_descriptives/cl152_desc.py`（检索 `T1_B1`） | `072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59` | 对账目标来源 |

用于定位 SHA 的清单（只检索相关行）：

| 清单 | SHA-256 |
|---|---|
| `cl133_dev_to_241_and_783/SHA256SUMS_CL133.txt` | `80e0b42812442bc21e2438c75746de346b869db0ef2be5cc069de668d4a98739` |
| `cl135_seed2_formal_labelfree/SHA256SUMS_CL135.txt` | `55327e954b875a172706b4ed73552bba2bb1c3dbb7a0c22fcdddd32971ac92e3` |
| `cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt` | `ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd` |
| `cl152_seed2_oracle_descriptives/SHA256SUMS_CL152.txt` | `be84506c1b63b561d4cc96e18843ca77c9a1bf5cf417bec73902ea6ef4918130` |
| `cl167_seed3_scoring_and_descriptives/SHA256SUMS_CL167.txt` | `9da5163f1b5bb00e2d6722d63805a8778081d413d912a641fffbbe4e3f5c4435` |
| `cl168_cross_seed_s2_s3/SHA256SUMS_CL168.txt` | `0f883c4dc7e04f802284999d2444e11648a8cd7615c7cf6613b72b400391209f` |
| `cl169_seed3_posthoc_replication/SHA256SUMS_CL169.txt` | `f428b8565e4f2884707a4b0354cb4b34a7b9895e81b51e0b66248bb62ede38be` |
| `cl172_additivity_and_cheap_estimators/SHA256SUMS_CL172.txt` | `853342a5fe3c208069753a18e65018f14efa5acc274f642dfa21ec304ebb8c7a` |
| `cl176_cross_seed_additivity/SHA256SUMS_CL176.txt` | `e442fcd32f6e9be8c8a37073392487796f2d8ce50197ea09192d794ac6ef73b7` |
| `cl189_cross_seed_wrappers/SHA256SUMS_CL189.txt` | `82af0f31c3a455f56658259d85afdbd8b75d60b79ae847c901345d9a25e8e4d2` |
| `cl173_label_converter/SHA256SUMS_CL173.txt` | `a7f489e7440e577d079ad92fb9c50d5d555100a04f5dc10cbbe8b648815bc8a0` |
| `cl197_womd_probe_stage1/SHA256SUMS_CL197.txt` | `40223c5f07ae85818aa8f67fbf0125213f8552f99aefe3bfaf391589efddc581` |
