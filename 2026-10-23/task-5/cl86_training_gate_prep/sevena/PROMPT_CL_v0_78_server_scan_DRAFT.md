# 执行任务 CL v0.78：7a 逐窗计数只读扫描（服务器，只读）——提示草稿

状态：**DRAFT_FOR_REVIEW**，由 CL v0.86 P3 起草，**CL v0.86 不执行**。须用户另行批准，并给出启动粘贴行（拟：「批准 CL v0.78：7a 只读扫描」）后才可执行；未见该行不连服务器。用户的批准原文另存为批准附言并绑定；本提示与附言冲突处以附言为准。

## 0. 依据（执行方先核全 SHA，任一不符即停）

| 文件 | SHA-256 |
|---|---|
| `cl86_training_gate_prep\records\SEVENA_REGISTRATION_v1_DRAFT.md`（C1–C3 与 S 来源；须先经用户批准） | 交付时以 `CL86_REPORT.md` 所列为准 |
| `cl86_training_gate_prep\sevena\cl78_window_counts_v2.py`（扫描工具） | `c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9` |
| `pretraining_readiness_2026-10-21\code\seven_a_tools.py` | `b895a37136231f4ad37d57b1e810c4b6e902b51b6964ef87e49c6ca9fa382d40` |
| `pretraining_readiness_2026-10-21\window_manifest_template.csv` | `f4f7f0f5662554885ea0fca15c60e24f344c34bf5e6dad0758b9becc4bbb1bd1` |
| `split_registration_v2\splits\train_pool_v2_recordings.csv` / `development_v2_full_recordings.csv` | `ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b` / `8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df` |
| 生产读取配置 `autobot_read_config.json`（服务器路径取 v4 配置 `read_config.path`） | `c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103` |
| v4 配置 `cl75_driver_v4\stage_b\SERIAL_CONFIG_v4_BOUND.json`（解释器、路径） | `0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3` |
| SSH 与读取规则来源：`cl82_dev_v1_evidence\PROMPT_CL_v0_82_R1_R2_readonly.md` 第 6–10 行；`APPROVAL_NOTE_CL_v0_82.md` 第 13–20 行 | `47a703ceea72aa7ebbfedd1deff20c54329342b20628daf14d1d1b8c6b8af018` / `0c9c4f4845cd060b12553ef901323289848ac0693caa09deca5bcb01422a0744` |

## 1. 边界（同 CL v0.82，逐条沿用）

- 只读：
  - 不写服务器任何文件，§4 另批的输出写域除外；
  - 账本只经 RPC `status`；
  - 不启动、不终止任何进程；不向已有终端输入；不 sudo；
  - 先 `nvidia-smi`。
- SSH 只用 `-i` + `BatchMode=yes` + `StrictHostKeyChecking=yes`。远端脚本经 stdin 传入，命令行不带产物路径。
- 解释器：v4 配置 `python` 所指解释器，只加 `-B`，不用 `-I -S`。运行前记录 `sys.executable`、`sys.version`、`numpy.__version__` 与各模块 `__file__`。缺依赖即停，不安装、不升级任何包。
- 读取：
  - 场景 pickle 与清单以二进制只读打开；
  - 读前读后对每个文件做 `stat`（size、mtime、inode），不一致即停；
  - 任何读取对象的 SHA-256 先于内容处理记录；
  - 不经 preprocess，不改任何场景文件。
- 不与任何写入任务并行：C-2 驱动、补写、确认外壳等都不在运行。预检须证明无本项目驱动或写入进程、账本无 ACTIVE 预占。
- 缩写 SHA 先解析到既有绑定记录中的完整 SHA，再与实算值核对（CL v0.82 附言第 13 行）。

## 2. 扫描范围与顺序

1. **第一轮**：第 6–20 批与 dev 两个候选总体。
2. **第二轮**：第 2–5、1 批。只在各批 `expected_set.json` 已存在、所在批已 COMMITTED（C-2 回执可核）后进行；第一轮不得等待或推断这些批。

## 3. S 与名单的来源（按 v0.68.1 §C2 取用规则；逐项核 SHA）

| 批 / 总体 | 来源 | 已知 SHA |
|---|---|---|
| 第 6 批 r2 | CL v0.76.2 阶段 B `C/supplement/c8f9bda2e52743e59083faea2f10922b/run-1793245244169009649/expected_set.json`（`cl81_b0_supplement\STAGE_B_REPORT.md` 第 656 行） | `50fb893878793ae327f5d6a54d0660e844fb1ba754463dbc591d1f43bf3f43f4` |
| 第 7 批 | `C/supplement/12840f22610844b9badbc95aaf087d91/run-1793247736289514083/expected_set.json`（同报告第 647 行） | `49797108e4bec221662fba3c54e68b493e93273dc46ca6a71dbd0892ad88d74a` |
| 第 8 批 | **待裁定**（登记稿 C2.1）：规则字面为"各批产物 `expected_set.json`"，第 8 批唯一的 S 在 B-3 验收控制目录 `C/acceptance/b7e7505aaaf54087aa1aa77c625496bf/run-1793167860839823478/expected_set.json`（`STAGE_B3_REPORT.md` 第 264 行） | `28c539f09a57f9365d3bb68955101edb28d14e704ff17ee1cffbaebb55b680ca` |
| 第 9–20 批 | 各批产物目录的 `expected_set.json` | 本机未找到；扫描前从各批 `BATCH_RECEIPT.json` 核出并绑定。回执 SHA 见 `cl75_driver_v4\stage_c\evidence\receipt_reads\progress.jsonl.server`（`074964ee…`）各行 `receipt_sha256` |
| 第 2–5、1 批 | 同上 | 待 C-2 回执 |
| dev (a) H5 内 ego | H 身份集：CL82 R1 实读结果 `cl82_dev_v1_evidence\R1_H5_IDENTITY_BY_SCENE.csv`（`cdbcbcfe…`）列 `H_in`。转为工具 `h5_identities` 输入的规则待裁定 | — |
| dev (b) 全部评分资格 ego | dev 名单 `inputs/dev_targets_ego.csv.gz` 与 dev 场景清单 `inputs/dev_scene_manifest.json`（部署集，`STAGE_B_REPORT.md` 第 40–41 行） | `b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28` / `31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75` |

各训练批的场景清单：取 `expected_set.json` 中 `inputs.scene_manifest` 所绑定的清单，工具会核对二者一致（`cl78_window_counts_v2.py` `train_windows`）。

## 4. 待裁定（执行前须定）

1. 输出去向：(A) 只经 stdout 回传本机（行数约为窗口数 × 2 模型，体量待估）；(B) 新建服务器写域 `P/runtime/task_CL78_7a_scan/`，写域之外只读。选 (B) 时，写域与 Landlock / 外壳另行写明。
2. 场景 pickle 的读取方式：v1 / v2 工具用 `pickle.load`，场景 SHA 先对清单核过。是否改用 CL v0.82 的受限 Unpickler（允许名单见 `cl84_r14_r2\ERRATUM_CL82_REPORT_r1.md`）：改动会产生 v3 工具，须重跑 §C2.3 的本地测试。
3. 第 8 批 S 来源（§3）；dev (a) 的 H 输入转换规则。
4. 契约第 15 行 `eligible` 语义与 v2"只表示 S 成员资格"的差异如何处理（登记稿 C2.2）。
5. CL80 #21–#23 的用户原文核出（登记稿 C2.2"原文待核"）。

## 5. 预检、运行与停止

- 预检（只读）：
  - `nvidia-smi`；
  - 身份与解释器；
  - 账本 RPC `status` 无 ACTIVE；
  - 无本项目驱动 / 写入进程（进程分类沿用 CL v0.82，账本守护进程按明确例外名单）；
  - 读取配置 c9986209、两份 split CSV、工具与 `seven_a_tools.py`、模板的 SHA；
  - 各批 `expected_set.json` 与场景清单的 SHA。
- 运行：一次 SSH 一个尝试。工具以绑定的配置 JSON 运行，配置自身 SHA 作为第二个参数。按批串行。
- 任一停止条件出现即停，不重试、不现场改代码，保存已有结果并报告：
  - SHA 不符；
  - 场景读取前后 stat 改变；
  - 读取配置或 split 文件被拒；
  - 工具非 0 退出；
  - 输出缺字段。
- 耗时只作参考：v0.77 清单第 13 行"估计 3.2 h（按 EXPECT 实测 0.16 s/场景）"为审查方估计，不作停止条件。

## 6. 须记录

- 每个总体：
  - `window_manifest_<总体>.csv` 与 `window_details_<总体>.csv` 的 SHA；
  - `CL78_COUNT_REPORT.json` 的 SHA；
  - seven_a 汇总，含按模型的 N / L / A 分位数、合法窗 / recording / vehicle-day、动作总数；
  - `h_covered` 计数、`eligible` 计数、`city_counts`、`city_unresolved`、`vehicle_day_mismatch_vs_split_mapping`。
- 每批：
  - 读取的场景数、补帧场景数、`scenes_with_unequal_target_N`、`targets_without_valid_history`；
  - 所用 `expected_set.json` 的 SHA；
  - H 是否可得。
- 读取配置的 `starting_frame` 取值与来源 SHA（工具报告字段 `starting_frame`）。
- 服务器时间（CST，注明时区）与本机对照。

## 7. 交付

本机新目录（名称另定）中的扫描报告：边界落实、预检原文、全部 SHA、逐批与逐总体结果、未决项。交付后停。

本任务不含：
- B 线 40 天的派生登记（C3）；
- 7a 登记批准；
- 任何训练或写入。
