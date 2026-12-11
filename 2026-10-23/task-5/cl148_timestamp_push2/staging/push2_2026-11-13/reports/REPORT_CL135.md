# REPORT CL135：种子 2 最终 checkpoint 的正式运行（只做 label-free 部分）

- 派发 `PROMPT_CL135_seed2_formal_labelfree.md`，SHA 实测 `408346488d1e8d58e8b733efb55e450689d8acff32ff698d049d98d1cc63a9b0`，与用户消息一致。时间 2026-11-13，+08:00。
- 工具：CL131 工具包。开工前逐个核对了 `tools/cl131/*.py` 的 SHA，与 CL131 的 A、B 两份清单一致，期间没有未登记的改动。
- 远程调用一律经 CL131 的记录包装器 `phase_b/ssh_log.py`，序号接着 CL131 往下排。

## 1. 种子 2 正常结束，取最终 checkpoint —— **通过**

**结论**：种子 2 已正常结束，冻结的 checkpoint 为 epoch 100，SHA `e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645`，副本的 SHA 与 lineage 一致。

| 检查（ssh_log #23–#25，只读） | 结果 |
|---|---|
| 训练进程 | 已退出：没有任何命令行含 `task_CL125_formal_s20261007` 的进程；GPU1 上无计算进程 |
| 结束记录 | `job/terminal.json`：`state completed_finished`，`terminal_state finished`，reason "the run ended finished and its records pass the checks…"；`run_end_record.json`：completed_epochs 100，`controlled_stop null`；stderr 末行 `Trainer.fit stopped: max_epochs=100 reached` |
| `RUN_LINEAGE.jsonl` | 101 行 = run_start 1 行 + checkpoint_complete 100 行；epoch 1–100 连续，prev 链逐行相接，每行指向的文件都存在；文件 SHA `cc2e129e…bc0d` |
| `checkpoints/` | 100 个文件（epoch 001–100），没有 `.part` |
| 错误日志 | `job.err` 0 B；`logs/formal-s20261007-v1.stderr` 6,849 B，末尾 20 行里没有 error 或 Traceback，只有 `weights_only` 提示和结束行 |
| 冻结规则 | 训练配置裁定 `RULINGS_2026-10-30_1357_training_config.md` 第 11 行："主检查点仍是最后 epoch"；同文件第 14 行写明 monitor=None、每个 epoch 都保存、不按 dev 指标淘汰。与派发一致，取 epoch 100 |
| 复制 | `cp -p` 到 `/home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt`，18,228,455 B，SHA 与 lineage 最后一行一致（`SHA_OK`） |

**读到的值**（只报告读到的内容）：
- 总训练时长：`terminal.json` 的 `elapsed_s` 为 228,940.5 s，约 63.6 小时（11-10 14:47 启动，11-13 06:23 结束）；共 551,500 步，global_step 551,500。
- epoch 100 的 loss 均值（`step_log_rank0.jsonl` 中 `loss_hex` 按 float32 解码，5,515 步，全部为有限值）：逐步平均 **−14,632.18**，按样本数加权 **−14,632.19**。对照：epoch 99 为 −14,631.59，epoch 1 为 −12,040.70。AutoBot 的损失是 NLL 型，所以为负。
- 学习率：epoch 100 为 `0x1.89374bc6a7efap-16` = **2.34375e-5**，即 0.00075 / 2⁵（里程碑 10/20/30/40/50，gamma 0.5）。
- GPU 显存峰值（`run_events.jsonl`）：max_allocated 8,900,942,336 B，max_reserved 9,873,391,616 B。
- **`terminal.json` 里有 `disturbed: true`**：`affected_epochs` 记录了 epoch 10 有 1 个、epoch 11 有 50 个他人 PID 在卡上出现过，按 `others_policy continue_disclose` 照实披露。这里只报告，不作判断。

## 2. 7b-T 测速窗口名单 —— **已生成并写定哈希（在任何前向之前）**

**结论**：训练前没有生成过这份名单，所以现在照 V1.2 §4.3 的原规则生成。
- 名单：`THROUGHPUT_7bT_WINDOWS.csv`，SHA **`01b3d9c8525d4d667b5741185813981adb621948e25530ffd44b2fe09976b238`**；
- 纯窗口 ID 列表：`THROUGHPUT_7bT_WINDOWS.txt`，SHA **`cc7d9d5d92180c753437182d5f1b7a50d487d17f9de88b421e8d4b2b694217de`**。

- **搜索**：在 `T5` 与 `D:\Codex\NewsLab RTX5090\` 下全文搜索 `swap-throughput-v1`，命中的只有：
  - 协议 V1、V1.1、V1.2 的规则原文；
  - 7a 工具 `pretraining_readiness_2026-10-21\code\seven_a_tools.py`（`b895a371…`）及其输入契约 `SEVENA_INPUT_CONTRACT.md`；
  - CL67 `INVENTORY.md` 第 37 行（"逐窗 N 的登记文件：未找到……工具未被喂入数据"）；
  - CL134 登记修订稿 A5；
  - 本派发。
  - **没有训练前已生成并写定哈希的名单。**
- **生成方式**：`make_7bT_list.py`（`51f88c4c…`）**直接调用 7a 工具自己的 `throughput_sample`**，不重写规则：
  - 只取 L_w ≥ 1 的窗口，按 (L, window_id 的 UTF-8 字节序) 排序；
  - 用 `divmod(n,4)` 分成 4 个连续层，前 r 层各多 1 个；
  - 每层按 `SHA256("swap-throughput-v1|"+window_id)` 升序取前 min(25, 层大小) 个，同值时按 window_id 字节序。
- **输入**：只用 `LW_WINDOWS.csv`，SHA `b2b21a64…2754`，已核对。`city` 不在输入里，留空；它只是输出列，规则不用它。
- **结果**：L_w ≥ 1 的窗口共 2,455 个，每层约 614 个；取出 4 × 25 = **100 个窗口**。各层 L 的范围：第 0 层 2–20，第 1 层 21–37，第 2 层 39–60，第 3 层 65–212。脚本跑两次，名单的 SHA 相同。

### 2.1 用登记的 7a 计数工具对账（用户补充）—— **逐窗一致；登记值以 7a 工具的输出为准；名单不变**

- **工具**：
  - `T5\cl86_training_gate_prep\sevena\cl78_window_counts_v2.py`，SHA `c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9`，与登记一致；
  - 它调用 `seven_a_tools.py`，SHA `b895a37136231f4ad37d57b1e810c4b6e902b51b6964ef87e49c6ca9fa382d40`，与登记一致。
  - 两者都没有改动，原样部署到 `/home/thsxw/cl131/formal_s20261007/sevena/`（`deploy_sevena.tar`，`419b0111…`）。
- **绑定输入**（工具内部按 SHA 核对）：
  - 窗口清单模板 `window_manifest_template.csv`（`f4f7f0f5…`）；
  - 读取配置 `c99862…`；
  - split_registration_v2 的 `train_pool_v2_recordings.csv`（`ce7d2a1f…`）和 `development_v2_full_recordings.csv`（`8998cbaa…`）；
  - dev ego 清单 `dev_targets_ego.csv.gz`（`b8437ddb…`）。
- **场景路径的处理**：工具直接使用 manifest 里的 `path`，没有改根目录的选项，而原 manifest（`31a32838…`）里写的是 243 的绝对路径。
  - 做法：在 241 上生成副本 `dev_scene_manifest_241paths.json`（`8b6ee1db…`），**只**把每个场景 `path` 的前缀从 243 的场景目录换成 241 的 `dev_cl133/.../scenarios/`；脚本逐项断言其余字段（含逐场景 SHA）与原件相同。
  - 工具读每个场景时，仍按这些 SHA 核对，并核对 `scenario_id`。
  - 工具代码没有改动。
  - 运行配置 `cl78_config.json`（`61bc0648…`）。
- **运行**（ssh_log #29，08:36:36–08:37:06）：CPU，`nice -n 19`，只读场景，label-free。`rc=0`，`dev_all_scoring_ego` 共 2,915 个窗口。
  - `dev_h5_ego` 这一组没有枚举：配置里没有绑定 H5 身份集合，这一组不需要。
  - 输出（取回本机 `results/sevena/`）：

| 文件 | SHA-256 |
|---|---|
| `window_details_dev_all_scoring_ego.csv` | `46241fb10578f1acacb24d0e14b6461ae1bd2f30ad8e78e07aeef648264ad1f6` |
| `window_manifest_dev_all_scoring_ego.csv` | `6c1c01cc2a156982bfd7ca9c81c96d462716cc91d6d6cd2471fbf9e25e35e083` |
| `CL78_COUNT_REPORT.json` | `770f1363aa3789ed37e9a9efba8dbec54e90545243b995f8bd4a6c1f2deb7fef` |
| `seven_a_dev_all_scoring_ego/seven_a_summary.json` | `90225382c6f28d914f71814116b57c0d25f3a6a346da9f553c3e208f740e2fdd` |
| `seven_a_dev_all_scoring_ego/throughput_sample.csv` | `97b52944f8ffc76250f435cf9dd3213e700c39cec794b745b5587363559f891d` |

- **逐窗对照**：与 `LW_WINDOWS.csv`（`b2b21a64…`）比较，窗口集合相同，2,915 个窗口：
  - N = N_w：差异 **0**；
  - 锚点帧无效候选数（7a 的 `anchor_invalid_candidates` 对 `pool_cur_invalid`）：差异 **0**；
  - vehicle_day 与 recording_id：差异 0。
  - 另外：全部窗口 `eligible=1`、`target_valid_history=1`，没有场景需要前补帧。
  - **登记值以 7a 工具的这份输出为准**；`LW_WINDOWS.csv` 与它逐窗相同。
- **7a 汇总**（autobot，K=14）：
  - 窗口 2,915，可评估 2,915；合法 swap 窗口 2,455，分布在 146 个 recording、40 个 vehicle-day；
  - 动作总数 1,647,996，与 A6 的 Σ K·L_w 相同；
  - L 分位：最小 0 / 25% 9 / 中位 31 / 75% 55 / 90% 92 / 95% 123 / 99% 200.3 / 最大 292。
- **测速抽样**：`seven_a_tools.py` 已经实现了 V1.2 §4.3 的抽样（`throughput_sample`，跑完自动写出 `throughput_sample.csv`）。
  - 我的名单本来就是调用同一个函数生成的。
  - 7a 工具这次自己输出的 autobot 部分共 100 行，与 `THROUGHPUT_7bT_WINDOWS.csv` 对照：stratum、层内名次、window_id、L、selection_sha256 **逐行完全相同**，只多了 `city` 列，取自 split 映射。
  - **名单不变**，SHA 仍是 `01b3d9c8…`，后续步骤不用重跑。

## 3. 全量输入缓存 —— **最终通过（`cache_v2/`，见 §3.2）；第一次构建在第 729 个窗口停下，经裁定改工具后重建**

**第一次构建的结论**（保留原文，作为停下报告的记录）：
- 前 728 个窗口全部 `cached`，T1 逐位通过。
- 第 729 个窗口 `2021.06.15.15.06.36_veh-47|1623785339999616|ego`（场景 `2a05939279cf5a3d`）在 ego 单中心重算下，`map_polylines` 有 2 行顺序不同。原因是距离并列的多段线顺序不同，多段线集合本身相同，其余字段逐位相同。
- 工具设计的退路是"原生中心模式"，但用的是 `8eb457b6`，它的过滤会把这个慢速 ego 滤掉，所以退路不可用。
- 改用构建新 H5 的写入器 `651d3030`、原生中心模式重算，10 个字段**全部逐位相同**。
- 要让工具用 `651d3030` 作原生退路，需要改工具的绑定（见 §8 待裁定），所以停下。缓存构建没有继续；GPU 步骤（第 4–7 步）都没有开始。

**输入核对（REPORT_CL131_B §8 的四项）**（ssh_log #26）：
1. 新 H5 带 `provenance.jsonl`：SHA `06a8e24c…3173`，33,678 行，ego 2,915 行，覆盖 2,915 个场景。
2. 场景清单 `31a32838…`、窗口清单 `b8437ddb…`；241 上场景 2,915 个。新 H5 `ab698b23…` 由 `sha256sum` 实测，构建时工具又按 `--h5-sha256` 核对了一次。
3. **写入器版本**：新 H5 由 CL133 的 `base_dataset_provenance_cl133.py`（`651d3030…`）写出，它只比 `8eb457b6` 多一行 ego 过滤豁免（`B1_EXEMPTION.diff`）。工具绑定的是 `8eb457b6`。我原先的判断是：ego 单中心模式不调用 `trajectory_filter`，两者生成的行相同，由 T1 把关。前 728 个窗口确实如此；第 729 个窗口没有成立，见下。
4. 2,915 个窗口应当全部 `cached`：没有完成。

**运行情况**：
- 部署：`deploy_cl135.tar`（`1f277813…`），241 上 `/home/thsxw/cl131/formal_s20261007/code/`，工具文件 SHA 与 CL131 一致。`base_dataset_provenance.py` 用本机 `8eb457b6` 副本，读取配置用本机 `c99862…` 副本。metadrive 和 scenarionet 按 CL133 已批准的做法，只读引用 `/home/thsxw/cl133/src/`。
- #27，08:25:58 启动，PID 3711224，`nice -n 19`，只用 CPU，单进程。
- **08:31:15 进程退出，已写到第 728 个窗口**：日志与 `WINDOWS.jsonl` 的最后一次写入都在 08:31:15。日志尾部没有 Traceback，`cache/w/` 下没有 `.part`。退出原因**无法确定**：我没有 dmesg 权限；进程内存约 0.85 GB；当时机器可用内存约 74 GB。从日志看不像是第 729 个窗口的异常导致的，因为那样会留下 Traceback。
- 已完成的 728 个窗口都是 `cached`，T1 逐位通过（每片带 SHA）。

**单独重跑第 729 个窗口**（#34–#37）：
- **前三次都被工具自己的头部保护拒绝，原因都在我这边**。拒绝发生在任何写入之前，三次之后 `WINDOWS.jsonl` 仍是 728 行，缓存没有变化。
  - **#34（08:43:58）**：单窗口脚本 `s3_one.sh` 漏了 `--h5-sha256`。新头部里 `h5_sha256` 为 null，与已有缓存头部记录的 `ab698b23…` 不同，工具报 `cache dir … holds a cache with a different header` 并退出（rc=1，用时 5.6 s）。
  - **#35（08:44:12）**：我用 `sed` 补参数，但替换文本里含有与分隔符相同的 `|`，sed 报 `unterminated 's' command`，文件没有改动。我没检查 sed 的结果就在同一条命令里提交了脚本，于是同样被拒绝。
  - **#36（08:44:23）**：改用嵌在 bash heredoc 里的 Python 去替换，转义没对上，断言失败，文件仍没有改动。我又一次没先确认就提交，同样被拒绝。
  - 之后我停下来，先用 `cat -A` 和 `repr` 看清文件的实际文本，再用编辑工具修改，并核对参数集合与原启动命令只差 `--windows`，然后才提交 #37。
- 第四次（#37）报 `InvariantFailed: sdc 'ego' is centre in 0 records`。工具的流程是：ego 模式 T1 不过 → 退到原生中心模式 → `8eb457b6` 的过滤把慢速 ego 滤掉 → 无法重算。内存峰值 884 MB。

**只读诊断**（`diag_t1.py`，`cc5af321…`；#38）：
- 只打开白名单内的 H5 字段，场景读入后清零未来帧。
- 这个场景属于 783 个缺口（FILTER_SILENT），在 `MAP_TIE_ORDER_403_RECORDS.csv` 里有它的两条非 ego 记录。新 H5 中这个场景有 7 个中心。

| 重算方式 | 智能体 4 个字段 | `map_polylines` | 其余地图字段、中心状态、`track_index` |
|---|---|---|---|
| ego 单中心，`8eb457b6` | 逐位相同 | **80 个元素不同 = 2 行互换；多段线集合相同** | 逐位相同 |
| 原生中心，`8eb457b6` | — | — | 报错：ego 被过滤，不是中心 |
| 原生中心，`651d3030`（7 个中心） | 逐位相同 | **逐位相同** | 逐位相同 |

- **机制**（与 CL133 §5 同类，但这次不是跨机器）：
  - `get_map_data` 对一个场景的所有中心向量化处理；每个中心的候选多段线段数取所有中心里的最大值，不足的补零。
  - 只算 ego 一个中心时，候选数组的列数不同，`np.argsort` 是不稳定排序，距离并列的多段线顺序就可能不同。
  - 前 728 个窗口没有出现，是因为它们恰好没有距离并列、又被不同排序影响的多段线。
- **影响**：
  - 缓存中的 S0 张量和地图张量本来就**直接取自 H5**，重算的行只用来生成截断外候选 E_w。E_w 依赖的智能体字段在 ego 单中心模式下逐位相同。
  - 但按派发，T1 必须对全部窗口逐位通过，所以停下。

### 3.1 用户裁定（甲）与工具改动

- **裁定**：选甲。给 `cache_build` 加参数绑定"构建这份 H5 的写入器"的 SHA，本次传 `651d3030`（CL133 的 `base_dataset_provenance_cl133.py`）。T1 判据不变，全部字段逐位相同；动作定义、白名单、盲态开关不动；补测试后在新目录重建全部 2,915 个窗口。
- **改动**：只改 `tools/cl131/cache_build.py`。diff 存档在 `tool_change/CACHE_BUILD_WRITER_BINDING.diff`（`122212e4…`），改动前的副本是 `tool_change/cache_build.py.before_cl135`（`fdafc9f0…`）。
  1. 新增必填参数 `--provenance-base-dataset-sha256`，传给 `native_rows.load_native_class`；文件的 SHA 不等于这个值就拒绝加载。不设默认值，每次构建都必须写明写入器。
  2. 每个窗口的 meta 新增 `t1_attempts`：记录 ego 单中心和原生中心两次尝试各自失败的字段；若 `map_polylines` 不同，再记录多段线集合是否相同。只多记录，判据不变。
  3. 原生中心重算本身报错时（例如写入器的过滤排除了这个 ego），记为该窗口 `t1_fail`，并写明原因，不再让整个构建崩掉。`t1_fail` 的窗口不生成张量，也不进入账本。
- **新的 SHA**：`cache_build.py` 由 `fdafc9f0…` 变为 **`b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3`**；工具包 `tools_sha256` 由 `778aaa16…` 变为 **`914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26`**。新缓存和后面的账本头部绑定的都是这个新值。
- **测试**：新增 `tests/test_cache_writer_binding.py`（`514318dd…`），共 4 项，夹具里放了 CL133 写入器的副本（`651d3030`）：
  - 用 CL133 写入器写出的慢速 ego 场景，ego 单中心即可逐位通过；
  - 让 ego 单中心那次的地图交换两行（模拟并列顺序问题），会退到原生中心模式，并用同一写入器逐位通过；`t1_attempts` 记下了失败的是 `map_polylines`，而且多段线集合相同；
  - 换成 `8eb457b6`，慢速 ego 被过滤，结果记为 `t1_fail`，构建不崩；
  - 写入器 SHA 不符时拒绝加载。
  - 第一次运行有 1 项失败，原因是测试的预期写错了：交换的两行掩码相同，所以交换后掩码不会变。改了断言，工具代码没改。
  - CL131 全套 35 项通过（`test_results/run6_cl135_writer_binding.txt`）；CL135 辅助脚本 3 项通过。

### 3.2 重建结果（新目录 `cache_v2/`）—— **验收全部通过**

**结论**：
- 2,915 个窗口全部 `cached`，全部有张量；T1 对全部窗口逐位通过。
- N_w、L_w、锚点帧无效候选数与 7a 工具输出逐窗一致。
- 打开过的 H5 字段都在白名单内。
- 2,847 个窗口在 ego 单中心模式下直接逐位通过；**68 个**要退到原生中心模式才通过，这 68 个在 ego 单中心那次**都只差在 `map_polylines`，多段线集合都相同**，即全部是并列顺序问题。

- **运行**（#39 启动，08:57:03；#40、#41 读进度）：
  - `nohup setsid sh cache_v2_run.sh`（`e1ccf059…`），stdin 接 `/dev/null`，外包 `/usr/bin/time -v`；
  - 退出码文件 `rc=0`；time 记录 `Exit status: 0`，用时 19:42，内存峰值 1,279,972 kB；
  - 这次没有无声退出。
- **头部**（`HEADER.json` `b3beef9b…`）：`tools_sha256 914a27ae…`，`native_base_dataset_sha256 651d3030…`，`h5_sha256 ab698b23…`，`provenance_sha256 06a8e24c…`；读取配置、场景清单、窗口清单的 SHA 与输入核对一致。
- `WINDOWS.jsonl` 为 `0cf18363…`。缓存共 2,357,324,640 B，放在 `/home/thsxw/cl131/formal_s20261007/cache_v2/`。
- **打开过的 H5 字段**（工具最后打印）：`center_objects_id, center_objects_type, center_objects_world, map_center, map_polylines, map_polylines_center, map_polylines_mask, obj_trajs, obj_trajs_last_pos, obj_trajs_mask, obj_trajs_pos, scenario_id, track_index_to_predict`，都在白名单内，没有任何未来字段。
- **验收**：逐窗表 `results/s3_cache_v2_windows.csv`（`5455716d…`）在 241 上生成，生成时逐片按 SHA 读取 meta 和 npz。

| 验收项 | 结果 |
|---|---|
| 窗口数 / `cached` / `no_h5_record` / `t1_fail` | 2,915 / 2,915 / 0 / 0 |
| T1 全部字段逐位通过 | 2,915 / 2,915 |
| ego 单中心模式直接通过 | **2,847** |
| 退到原生中心模式（写入器 `651d3030`）才通过 | **68** |
| 这 68 个在 ego 单中心那次失败的字段 | 全部只有 `map_polylines`（68/68） |
| 这 68 个的多段线集合是否相同 | 全部相同（68/68），即全部是并列顺序问题 |
| 这 68 个与已知集合的重叠 | 12 个属于 783 缺口；22 个的场景在 CL133 的 403 条并列清单里出现过 |
| N_w 与 7a `window_details`（`46241fb1…`）逐窗比较 | 差异 0 |
| L_w 与 `LW_WINDOWS.csv` 逐窗比较 | 差异 0 |
| 锚点帧无效候选数与 7a 逐窗比较 | 差异 0 |
| 引擎动作数 Σ(1+n_occ+K·L_w) | 1,688,922。比公式值 Σ(1+K+K·L_w) = 1,691,721 少 2,799，差在 S0 不满 14 个对象的 423 个窗口 |

- **ego 锚点速度 v0 的逐窗表**：`EGO_V0_BY_WINDOW.csv`（`334c7ccc…`），列为 window_id、vehicle_day、recording_id、v0、历史路程、历史有效帧数、L_w。
  - v0 分位（m/s）：最小 0 / 10% 0 / 25% 0.002 / 中位 3.83 / 75% 8.00 / 90% 10.72 / 最大 18.68。
  - 速度取自 obj_trajs 锚点帧的速度列，只依赖历史。
- 旧目录 `cache/`（728 个窗口，旧绑定）保留作对照，没有被后续步骤使用。

## 4. 不变量测试（最终 checkpoint，GPU1，highest）—— **全部在容差内**

**结论**：
- T1、T2、T4：在名单 100 个窗口的全部 71,276 个动作上通过。
- T5：逐位一致。
- 置换：最大差 2.29e-5 m，批次翻转：最大差 2.82e-4 m，都 ≤ 1e-3 m，Top-1 一次都没变。
- T3 在名单窗口上不适用（0 个窗口有完全无效的槽位）。
- 没有超出容差，所以继续第 5 步。

- **运行**（ssh_log #45，09:23:21–09:23:59）：
  - GPU1 bus `00000000:04:00.0`，空闲 32,132 MiB，**GPU1 上没有他人进程**；
  - `CUDA_VISIBLE_DEVICES=1`，`CUBLAS_WORKSPACE_CONFIG=:4096:8`，`matmul_precision highest`，确定性算法开启；
  - checkpoint `e5faf007…`，缓存 `cache_v2`，`cl135_steps.py` 为 `cbba03e2…`。
- **结果文件**：`results/s4_check.json`（`2ae9dd9e…`）、`results/s4_invariants.json`（`95482a7b…`）。

| 测试 | 范围 | 最大差 | 出现最大差的窗口 | Top-1 变化 | 容差 | 判读 |
|---|---|---|---|---|---|---|
| T1（S0 路径）、T2（写回）、T4（身份） | 100 个窗口的全部 71,276 个动作（T2 写回 1,400 次），不做前向 | — | — | — | 逐位 / 集合相等 | **通过** |
| T5（同一输入跑两次） | 100 个窗口 | 轨迹 0 m，分数 0 | — | 0 | ≤1e-5 m，≤1e-6，Top-1 同 | **通过（逐位一致）** |
| 置换（每窗 4 种固定置换） | 400 次 | **2.29e-5 m**；分数 1.5e-8 | `2021.07.06.18.22.12_veh-35\|1625596800001353\|ego` | 0 / 400 | ≤1e-3 m 且 Top-1 同 | **通过** |
| 批次翻转（批首 / 批尾 / 中间） | 300 次 | **2.82e-4 m**；分数 1.0e-6 | `2021.05.13.22.14.41_veh-35\|1620946335000161\|ego`（位置：批首） | 0 / 300 | ≤1e-3 m 且 Top-1 同 | **通过** |
| T3（只改完全无效槽位的数值） | 0 个窗口适用 | — | — | — | 结果照录 | **不适用** |

- T3 不适用的原因：名单只取 L_w ≥ 1 的窗口，这些窗口的 S0 必然 15 个槽位满员，没有完全无效的槽位可以扰动。派发规定在名单窗口上测，所以这里如实记为不适用，没有另外换窗口。
- 工具输出的 `perm_within_tol` 和 `batch_flip_within_tol` 是 CL131 原来按 1e-5 计算的字段，这里显示为 false。按 11-11 的裁定，这两项的判读用 ≤1e-3 m 且 Top-1 不变，上表就是按这个口径判读的。

## 5. 7b-T 正式测速（GPU1）—— **完成，没有 OOM**

**结论**：
- 在批大小 128（账本固定使用）下，总吞吐 1,092 次前向/秒，显存峰值 2.10 GB；
- dev 全量 1,688,922 个动作，【估计】约 **0.43 小时**；
- confirmation【估计】约 281 万个动作，0.71 小时。
- 测速时 GPU1 上没有他人进程，但主机 CPU 负载较高（种子 3 和他人进程），速率随批大小不单调。
- 这一步没有查看或汇总任何模型输出的数值。

- **运行**（#46，09:24:10–09:28:14）：`cl135_steps.py speed`。
  - 对名单 100 个窗口，逐窗流式枚举全部动作（共 71,276 个），分项计时：读盘、构造加 T1/T2/T4 检查、GPU 前向（含主机与 GPU 之间的拷贝，前后都同步 CUDA）、结果写入（npz 序列化加写盘加 fsync，写完删除）。
  - 批大小依次为 64、128、256、512，没有出现 OOM。临时文件已全部删除，`speed_tmp` 下剩 0 个文件。
  - 前后两次列出 GPU1 上的他人进程：**都没有**。
- **结果**：`results/s5_speed.json`（`e45f9586…`）为原始逐窗计时；`results/s5_7bT_summary.json`（`b75ab5e4…`）由 `analyze_7bT.py`（`24b485ff…`）生成。

| 批大小 | 总吞吐（次前向/秒） | 显存峰值（已分配 / 已保留） | 耗时占比：读盘 / 构造检查 / 前向 / 写入 | 各层吞吐（第 0–3 层，次/秒） | dev 全量【估计】 |
|---|---|---|---|---|---|
| 64 | 1,025 | 1.07 GB | 6.0% / 1.4% / 74.6% / 18.0% | 556 / 901 / 1,091 / 1,130 | 0.46 h |
| **128** | **1,092** | **2.10 GB** | 0.4% / 2.0% / 78.8% / 18.8% | 1,066 / 1,238 / 1,011 / 1,097 | **0.43 h** |
| 256 | 1,589 | 4.16 GB | 0.4% / 1.8% / 67.0% / 30.8% | 947 / 1,341 / 1,651 / 1,765 | 0.30 h |
| 512 | 1,216 | 8.28 GB | 0.3% / 1.5% / 71.9% / 26.3% | 867 / 1,260 / 1,030 / 1,357 | 0.39 h |

- **冷读与暖读**：第一轮（批大小 64）的读盘是缓存建成后的第一次读，每窗中位 39 ms；之后三轮约 2 ms，已在页缓存里。没有 sudo 无法清空页缓存，所以第一轮只能称为"首次读取"，**不能保证是冷读**。
- **外推方法**【估计】：
  - 按 7a 规则把 dev 全部 L_w ≥ 1 的窗口分进 4 层，用对应层在该批大小下实测的速率（含读盘、构造、前向、写入）计算；
  - L_w = 0 的窗口只有 S0 和删除动作，**假设**按第 0 层速率计；
  - 动作数用引擎实际计数 Σ(1+n_occ+K·L_w) = 1,688,922。
- **confirmation**【估计】：
  - 假设 confirmation 为 243 个 recording（每个 vehicle-day 一个），每个 recording 的动作数取 dev 146 个 recording 的平均值 11,568，共约 2,811,014 个动作；速率取该批大小的总吞吐。
  - 结果：批大小 64 为 0.76 h，128 为 0.71 h，256 为 0.49 h，512 为 0.64 h。
  - confirmation 的真实计数要到 7b 之后才知道。
- 吞吐随批大小不单调，前向耗时也随层波动，说明同机 CPU 负载有干扰（`uptime` 负载约 17–20）。正式时长应以账本实际运行（§7）为准。

## 6. 403 条并列顺序记录的对照（GPU1）—— **403/403 输出逐位一致，没有超出容差**

**结论**：
- 新 H5 与旧 H5 中这 403 条记录的 `map_polylines` 全部不同（并列多段线顺序不同），智能体输入全部相同；
- 用最终 checkpoint 各做一次 S0 前向，**输出 403/403 逐位一致**：最大轨迹差 0 m，分数差 0，Top-1 变化 0，超出容差 0；
- 原因已核实：403 条记录的地图 xy 通道（AutoBot 实际读的通道）新旧完全相同，差异只在 AutoBot 不读的通道上。

- **清单**：`MAP_TIE_ORDER_403_RECORDS.csv`，SHA `af0c27354fe9609c8274f7fc355a50e37c27e57aeb5145b509c8e4a8d99885dc`，与派发一致。
- **输入**：
  - 新 H5 `h5_b1/0.h5`：23,043,800,111 B，mtime 1794389719；
  - 旧 H5 `dev_cl133/data/h5/dev-v1-autobot-full/0.h5`：22,508,087,979 B，mtime 1793212812，与 CL82 一致。
  - 只读白名单内的输入字段，按清单中的 `new_group_name` 和 `old_group_name` 定位；逐条核对两边的 `scenario_id` 和 `center_objects_id` 相同。
- **脚本**：`cl135_steps.py cmp403`（`cbba03e2…`）。
  - 每条记录在两份 H5 上各做一次批大小为 1 的 S0 前向：用记录自己的 `track_index_to_predict`，可以读非 ego 中心的记录；没有改 CL131 工具。
  - 用 `invariants.compare` 比较；判读按置换容差（≤1e-3 m 且 Top-1 相同）。
  - 本机有 2 项相关测试：同一记录逐位一致，配错记录时拒绝；地图两行互换时能报告输入不同。
- **运行**：#48，09:28:55–09:29:14。

| 项 | 结果 |
|---|---|
| 记录数 | 403 |
| `map_polylines` 输入新旧不同 | 403 |
| 智能体输入（`obj_trajs`、`obj_trajs_mask`）不同 | 0 |
| 最大轨迹差 / 分数差 | **0 m / 0** |
| Top-1 变化 | 0 |
| 超出置换容差的记录 | **0** |
| 输出逐位一致 | **403 / 403** |

- **核实**（#49，只读 `map_polylines` 和 `map_polylines_mask`）：403 条记录 `map_polylines[..., :2]` 新旧全部相同（403/403）。
  - AutoBot 的 `forward` 只取地图的 xy 和掩码（`autobot.py` `ab3e1f1e…` 第 366 行：`roads = torch.cat([inputs['map_polylines'][..., :2], inputs['map_polylines_mask'].unsqueeze(-1)], dim=-1)`）。
  - CL133 §5 说的差异，即两条几何重合、类型不同的线互换，或距离相等的多段线互换，都只落在 AutoBot 不读的通道（类型独热、z、方向）上，所以输出逐位一致。
  - 这个结论只适用于 AutoBot。读取其他地图通道的模型（如 Wayformer）不一定如此。

## 7. 全量动作账本（label-free，GPU1）—— **验收全部通过**

**结论**：
- 2,915 个窗口全部写入，每片都有 SHA；动作总数 **1,688,922**，等于 Σ(1+n_del+K·L_w)，逐窗也相等。
- 第二遍执行同一命令，2,915 个窗口全部校验后跳过。
- 账本头部绑定：新工具包 `914a27ae…`、最终 checkpoint `e5faf007…`、`cache_v2` 的头部。
- 账本留在 241 上；本机只取回索引和分片 SHA 清单。

- **运行**（#50 启动，09:29:52）：
  - `nohup setsid sh ledger_run.sh`（`d67efdc9…`），stdin 接 `/dev/null`，每遍外包 `/usr/bin/time -v`；
  - `cl131.ledger --cache cache_v2 --out ledger --matmul-precision highest --batch-size 128 --store full`；
  - `CUDA_VISIBLE_DEVICES=1`，`CUBLAS_WORKSPACE_CONFIG=:4096:8`，确定性算法开启。
  - **GPU1 上的他人进程**：启动时（#50）、09:48（#51）、10:13（#52）三次都**没有**，只有本任务的进程（约 4.4 GB）。
- **体积检查**（工具在写入前做）：估计 12,435,532,686 B，上限 551,116,659,097 B（`/home` 剩余空间的 10%），通过。实际 12,452,154,388 B。
- **两遍运行**：

| 遍 | 结果 | 用时 | 内存峰值 | 退出 |
|---|---|---|---|---|
| 第 1 遍 | 写入 2,915 个窗口，1,688,922 个动作，`not_cached` 0 | 35:47 | 1.80 GB | rc=0 |
| 第 2 遍（同一命令） | **2,915 个窗口全部按 SHA 校验后跳过**，写入 0 | 5:27 | 1.11 GB | rc=0 |

- 实际第 1 遍用时 35.8 分钟，比第 5 步按批大小 128 外推的 0.43 小时（约 26 分钟）长约 38%。同机负载、读盘和写盘（`/home` 为机械盘）都可能是原因，这里不细分。
- **账本头部**（`ledger/HEADER.json`，`26583fe3…`）：
  - `version cl131-ledger-1`，`split dev`，`batch_size 128`，`store full`；
  - **`tools_sha256 914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26`**（新工具包）；
  - `cache_header_sha256 91c191dc…`，本机按规范化 JSON 复算 `cache_v2/HEADER.json` 得到相同值；
  - 模型：checkpoint `e5faf007…`，epoch 100，global_step 551,500，`matmul_precision highest`，`deterministic true`，torch 2.11.0+cu128，CUDA 12.8，cuDNN 91900，`autobot.py` `ab3e1f1e…`。
- **验收**：
  - 窗口数 2,915（`LEDGER.jsonl` 2,915 行，2,915 个不同窗口）；
  - 动作总数 1,688,922。逐窗验证 `n_actions = 1 + n_occ + 14·L_w`，2,915/2,915 成立，n_occ 取自 `cache_v2` 的逐窗表。
  - 与 A6 的关系：A6 的 1,691,721 是按公式 Σ(1+K+K·L_w) 算的，每个窗口都按 14 个删除计；423 个窗口的 S0 不满 14 个对象，实际删除数少，合计少 2,799，所以 1,688,922 = 1,691,721 − 2,799。其中替换动作 Σ K·L_w = 1,647,996，两边相同。
  - 分片 SHA：在 241 上对 2,915 个分片重新计算（`out/s7_ledger_shard_sha.txt`，`928c84e0…`），与 `LEDGER.jsonl` 中每行记录的 SHA **全部一致**；每行绑定的缓存分片 SHA 与 `cache_v2/WINDOWS.jsonl` **全部一致**。
  - 每个窗口写入前，工具都会检查 T1（S0 路径）、T2（写回）和 T4（身份），任一不过就停止；第 1 遍没有停止。
- **取回本机**（`results/s7/`）：

| 文件 | SHA-256 |
|---|---|
| `ledger/HEADER.json` | `26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e` |
| `ledger/LEDGER.jsonl` | `c872e38861939093cd8cd47ce296bf305d6b0d84220ed40b95647da21486ca2d` |
| `out/s7_ledger_shard_sha.txt` | `928c84e068a9f4a6c35f52ee26be63c6483b1ea7186f62de677460bc2e35239b` |
| `out/s6_cmp403.json`（第 6 步逐条结果） | `7225f52e9eb65b2f8ac6fe25bbc5fa5c9e0ad998b30e14fdbf258f0c31515565` |
| `cache_v2/HEADER.json` | `b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002` |
| `cache_v2/WINDOWS.jsonl` | `0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57` |

- 分片本体（2,915 个 npz，12.45 GB）留在 241 的 `/home/thsxw/cl131/formal_s20261007/ledger/w/`。

## 8. 约束遵守情况

- **没有跑任何 dev 打分**：`scoring.py` 和 `predictor_quality.py` 没有部署或运行。没有读 dev 的未来真值字段：每一步打开的 H5 字段都在白名单内，第 3 步与第 6 步的核实都打印了实际打开过的字段。场景文件读入后都清零了未来帧。
- 没有读或列出 confirmation 和 sealed。
- **只用 GPU1**：所有 GPU 步骤都设 `CUDA_VISIBLE_DEVICES=1`，开跑前核对 bus `00000000:04:00.0` 和空闲显存不少于 8 GiB。GPU1 上没有出现过他人进程。
- **种子 3 和种子 1 没有碰**：GPU0 只在 `nvidia-smi` 输出里看到过。243 在本任务里没有连接过。
- **种子 2 的写域只读**：只用过 `ls`、`stat`、`tail`、`cat`、`sha256sum` 和 `grep` 读文件，并 `cp -p` 复制了一个 checkpoint。
- **一律 highest**：账本、不变量测试、测速和第 6 步都通过 `load_checkpoint_model(..., 'highest')` 设置，确定性算法开启，`CUBLAS_WORKSPACE_CONFIG=:4096:8`。
- 每次连接服务器先跑 `nvidia-smi`（包装器记录在 `phase_b/ssh_log/` #23–#53，全部只连 241，rc 均为 0）；没有用 sudo，没有安装任何东西；SSH 都用密钥加 `BatchMode=yes`；没有向已有终端发送输入。
- 241 上只写了 `/home/thsxw/cl131/formal_s20261007/`。本机只写了 `T5\cl135_seed2_formal_labelfree\`，以及经裁定的工具改动和测试（`T5\cl131_post_seed2_tools\tools\cl131\cache_build.py`、`tests\test_cache_writer_binding.py`、`tests\fixtures\base_dataset_provenance_cl133.py`、`test_results\run6_*.txt`）。
- 删除：只删过本任务自己生成的测速临时文件（`work/speed_tmp/`），以及本机生成名单时的临时文件。

## 9. 工具改动

- 只改了 `cache_build.py`。改动内容、diff（`tool_change/CACHE_BUILD_WRITER_BINDING.diff`，`122212e4…`）、新 SHA 和测试结果见 §3.1。
- 新工具包 `tools_sha256` 为 `914a27ae…`，账本头部绑定的就是它。
- 本任务新增的辅助脚本都放在任务目录，没有修改 CL131 工具的语义：
  - `cl135_steps.py`（`cbba03e2…`）：T1/T2/T4 全动作检查、分项测速、403 条对照；本机测试 `test_cl135_steps.py` 3 项通过；
  - `make_7bT_list.py`（`51f88c4c…`）：调用 7a 工具生成名单；
  - `analyze_7bT.py`（`24b485ff…`）：测速汇总；
  - `diag_t1.py`（`cc5af321…`）：第 729 个窗口的只读诊断。

## 10. 需要用户裁定或注意的事项

- **D1（已裁定，甲）**：缓存构建绑定构建 H5 的写入器，已执行并通过。
- **D2（原因仍不明，只报告）**：第一次缓存构建在 08:31:15 无声退出，见 §3。重建时用 `time -v` 包住，正常结束（`Exit status: 0`），没有复现。
- **T3 在 7b-T 名单窗口上不适用**（§4）：名单只含满员的 S0。如果需要对 T3 作判读，要另定在哪些窗口上测（例如 L_w = 0、S0 不满的窗口）。
- **68 个窗口需要原生中心模式才能通过 T1**（§3.2），全部只是地图并列顺序的问题。缓存中的 S0 和地图张量本来就直接取自 H5，这一点不影响账本的输入。建议把"T1 的原生退路使用构建 H5 的写入器"写进登记修订。
- **第 6 步的结论只适用于 AutoBot**：地图 xy 通道新旧相同，所以输出逐位一致。Wayformer 读取更多地图通道，到时要另行对照。

## 11. 附：第 3 步停下时的待裁定原文（已由用户裁定为甲）

**D1（阻塞第 3 步及之后）：T1 的原生退路用哪个写入器**

- **甲（建议）**：给 `cache_build` 加一个参数，绑定"构建这份 H5 的写入器"的 SHA，本次传 `651d3030`。
  - ego 单中心路径不变：两版代码在这条路径上相同。T1 仍然要求全部字段逐位相同。
  - T1 不过时，退到原生中心模式，用的是与 H5 相同的写入器，第 729 个窗口已用诊断脚本证明能逐位重现。
  - 动作定义、白名单、盲态开关都不动。
  - 补测试：用合成场景（慢速 ego，原生过滤会排除）验证退路能工作；再验证 SHA 不符时拒绝运行。
  - 缓存头部会记录新的写入器 SHA，所以要换一个新目录**重建全部 2,915 个窗口**，估计 40–60 分钟。已有的 728 个窗口保留作对照，不混用。
- **乙**：不改工具绑定，把 CL133 裁定的第二类允许差异（多段线集合相同，掩码和中心逐位相同）用到 T1 的 `map_polylines` 判据上。
  - 这改变的是 T1 的判据，等于改了不变量的定义，所以我不建议。

**D2（只报告）**：08:31:15 缓存构建进程无声退出，原因无法确定，见 §3。选甲重建时，我会用 `/usr/bin/time -v` 包住进程，记录退出码和内存峰值。
