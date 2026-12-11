# REPORT CL166：种子 3 的最低可用性门（只算门，不看任何动作收益）

- 派发 `PROMPT_CL166_seed3_usability_gate.md`，本机实测 SHA `82d69c4b6baf7c293d2bba1fcaedeb6eb3cdacd6667ca3d618e3287f3dc0862d`，与用户消息一致。2026-11-14，+08:00。
- 依据（先核 SHA）：CL149 派发 `d0117138…`、`REPORT_CL149.md` `64de5d73…b639`（与该目录 `SHA256SUMS_CL149.txt` 一致）、裁定 `RULINGS_2026-11-13_1137_authority_timestamps.md` `358af7b1…`、登记冻结稿 `9bc95cf8…fd`（本机与 241 副本都已核）。
- VPN：开始时 NEWSLAB442 已连接，全程没有重连。
- 远程调用都经 `phase_b/ssh_log.py`（密钥，BatchMode），只连 241：**#125**（第 0 步）、**#126**（部署与 A1）、**#127**（A2）、**#128**（取回结果），rc 都为 0。
- 只用 CPU（`CUDA_VISIBLE_DEVICES` 置空，`nice -n 19`）；每次连接先 `nvidia-smi`：两张卡都空闲（各约 20 MiB，只有 Xorg），没有用 GPU。
- **没有触发任何停止条件。**

## 结论

**最低可用性门：通过。** 两项比较都可计算；日均差的均值都 < 0，双侧 95% 区间上界也都 < 0。按派发，到此停下，不做任何后续步骤。

| 比较 | vehicle-day 数 | 日均差的均值（mm） | 双侧 95% 区间上界（mm） | 可计算 | 通过 |
|---|---|---|---|---|---|
| Top-1 ADE：模型 − 常速度参照 | 40 | **−363.11** | **−297.87** | 是 | **是** |
| minADE@6：模型 − K=6 参照 | 40 | **−363.44** | **−318.65** | 是 | **是** |

- bootstrap：配对 vehicle-day，不分层，10,000 次，PCG64 种子 20261021，百分位法；上界取下标 9749。由 `ego_scorer.minimum_usability_gate` 计算（`score` 内部调用）。

## 0. 补充核对：训练所用模型源码 SHA 与 `bound_seed2.json` —— **通过**

- 种子 3 训练记录（只读，#125）：`code/task_CL129_formal_s20261008/job/job_payload.json`，SHA `2a9fb6bedcdbdc093475e48be9de8ffe5b932b85ad8911b8df42ea39d71244ce`，与本机 CL129 发射时留存的 `job_payload.00000000_02_00.0.json` 相同。`RUN_LINEAGE.jsonl` 的 run_start 行没有直接列出源码，只有 `manifest_sha256`、`binding_config_sha256` 等字段，所以取 payload 中 `common.bound_source_sha256`。按 payload 模板的说明，训练入口用 `train_entry.check_bound_sources` 读取这一项。
- 241 上 `formal_s20261008/code/bound_seed2.json` 的 SHA 为 `f8ef0dcb…c0b6`，与 CL131 报告登记的一致。
- 比较结果：16 个文件，文件名集合相同，**16/16 的 SHA 逐项相同**，没有不同的文件。
- 说明：核对脚本 `s0_bound_check.sh` 末行打印了 `DIFFERENT_OR_MISSING`，原因是脚本匹配范围写宽了。它把 payload 里另一个同名键 `template.fields.bound_source_sha256` 也拿去比较；那是字段说明（内容为 `read_by`、`source` 等，`value` 为 `__PENDING_DECISION__`），不是源码清单。真正的源码清单只有 `common.bound_source_sha256` 一处，比较结果见上一条。除了这一项判断外，原始输出都已保存在 ssh_log #125。

## 1. 允许输出的各项（CL149 派发 §5）

**覆盖**
- 评估名单 795 个窗口；H5 有记录 795 个，覆盖缺口 0；不在名单里的记录 0 个。

**共同子集**
- 795 个窗口，40 个 vehicle-day，40 条 recording。
- 被排除 0 个：两个参照都可用的有 795 个，原因计数为空；参照速度对的滞后都为 0 帧；零速度窗口 0 个。

**共同子集上的日等权均值**（窗口 → recording → vehicle-day 三级聚合，由 `score` 计算）

| 量 | 值（mm） |
|---|---|
| 模型 Top-1 ADE | 297.25 |
| 常速度 ADE | 660.36 |
| 模型 minADE@6 | 121.74 |
| K=6 参照 minADE@6 | 485.18 |

**全部已评分窗口**（795 个，与共同子集相同）

| 量 | 值（mm） |
|---|---|
| 模型 Top-1 ADE | 297.25 |
| 模型 minADE@6 | 121.74 |
| 模型 FDE（最后一个有效评分帧） | 768.28 |

- 掩码核对（`score` 的 `mask_checks`）：`checked` 795，`all_equal` True，即 795/795 相同。
- 没有计算、打印或保存任何动作（删除、替换、D、H、W 等）的损失或收益。账本里 S0 以外的行没有用于计算。

## 2. 入口脚本与测试

- 沿用 `T5\cl149_seed2_usability_gate\cl149_gate.py`（`3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8`），**没有改**，只换了路径参数（账本目录与账本 `HEADER.json` SHA）。部署包与 CL149 的 `deploy_cl149.tar`（`7b3cb573…`）逐字节相同；解包后 241 上的 5 个文件 SHA 都与登记一致：`ego_scorer.py` `2c422b83…`，`reference_predictors.py` `c742eae5…`，`eligibility_v1_0_1.py` `0de57301…`，matched 名单 `fcbe0c2d…`。
- 4 项合成测试：在本机用未改的 `test_cl149_gate.py`（`a8efd905…`）对同一份入口脚本重跑，**4/4 通过**。输出见 `test_cl149_gate.cl166.out.txt`。测试代码写死了本机路径（CL131 夹具、`cl100_f3_scorer`、本机资格模块），CL149 也是在本机跑的，所以这次同样在本机跑。部署到 241 的入口脚本与被测文件 SHA 相同。

## 3. 阶段 A1（不读真值）—— 与 CL149 的 A1 逐项相同

- #126，08:43:46–08:46:42；只用 CPU，`nice -n 19`；用时 1:58，内存峰值 108 MB，Exit 0。
- 输入核对：
  - 种子 3 账本 `HEADER.json` `9657d50f…`；
  - cache_v2 `HEADER.json` `b3beef9b…`；
  - 窗口名单 `b8437ddb…`；场景映射 `31a32838…`；
  - 新 dev H5 全文 `ab698b23…34fa`（只算哈希）；
  - `tools_sha256` `914a27ae…`。
  - A2 开始前另外核对：账本头部含种子 3 的 checkpoint SHA `2fc343be…`。
- **`A1_REHEARSAL.json` 的 SHA 为 `f0bb7b648ddc3a6c42a2187a68bc16e25db328d931a5b0d24831f11a31ac1181`，与 CL149 的 A1 文件逐字节相同**，所以下面各项都与 CL149 相同：

| 核对项 | 结果 |
|---|---|
| matched 名单的 recording / vehicle-day | 40 / 40；每个 vehicle-day 1 条 recording |
| 评估名单的窗口数 | 795 |
| H5 有记录 / 覆盖缺口 | 795 / 0 |
| 不在 matched 名单而被排除的窗口 | 2,120 |
| 两个参照可用 / 不可用 | 795 / 0，原因计数为空 |
| 资格判定通过 | 795 / 795 |
| 30 个评分时刻全部有效 | 795 / 795 |
| 时间戳 51 个，且第 20 帧等于锚点 | 795 / 795 |
| 模型 S0 输出为有限值 | 795 / 795 |
| 评估身份列表的 SHA | `e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35` |

## 4. 阶段 A2（读真值，算门）

- #127，08:47:03–08:47:21；只用 CPU，`nice -n 19`；用时 0:18，内存峰值 109 MB，Exit 0。
- 解锁：
  - 冻结稿复制到 241 的 `formal_s20261008/gate/` 后重算 SHA 为 `9bc95cf8…fd`，一致；
  - 只生成了一个解锁文件 `unlock_minimum_usability_gate.json`（`0a15b681…`），`purpose minimum_usability_gate`，口令格式同 CL149；
  - 由 `H5Truth` 在打开 H5 之前调用 `check_split`，结果 `unlocked: True`。
- 入口先核对评估身份列表的 SHA 等于 A1 的 `e20e418b…`，然后读 795 个窗口的 `center_gt_trajs` 和 `center_gt_trajs_mask`，调用 `score`。
- 51 帧时间戳按 11-13 11:37 的裁定用甲（名义网格），与 CL149 相同。这一偏离沿用 CL149 第 5 节的登记，本次没有新的偏离。
- 结果文件：
  - `results/GATE_RESULT.json`：`score` 的完整返回值，只含 S0 各量；
  - `results/GATE_PER_WINDOW_S0.csv`：由 `make_per_window_csv.py` 从 `GATE_RESULT.json` 的 `score.windows` 写出，列与 CL149 相同。该脚本对 CL149 的 `GATE_RESULT.json` 复现出的 CSV 与 CL149 的 `GATE_PER_WINDOW_S0.csv` 逐字节相同（`c4f3fc93…`）。
- 真值访问已作为第 7 条（种子 3）追加到 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`。

## 5. 约束遵守情况

- 没有运行 `cl131.scoring` 的打分流程，也没有运行 `cl131.predictor_quality`，只用了 `scoring.H5Truth` 这个类。没有为其他用途生成解锁文件。
- 没有读种子 2 门结果以外的任何种子 2 打分或分析输出。种子 2 的 `GATE_RESULT.json` 只用于核对 CSV 转换脚本的格式。没有读或列出 confirmation 与 sealed；没有连接 243，没有碰种子 1。
- 对种子 3 的训练目录只读（`ls`、`sha256sum`、只读 Python 解析 payload 和 lineage 首行）。
- 账本、缓存、H5、checkpoint 和已有工具都只读。241 上只写了新建的 `/home/thsxw/cl131/formal_s20261008/gate/`；本机只写了 `T5\cl166_seed3_usability_gate\`，加上 `DEV_TRUTH_ACCESS_LOG.md` 的第 7 条和 ssh_log 自动生成的 #125–#128 记录。
- 没有 kill 或修改任何进程，没有用 sudo，没有删除文件，没有向已有终端发送输入。
- 门的结果出来后没有重跑，没有换子集、参照或参数。

## 6. 文件

见 `SHA256SUMS_CL166.txt`。
