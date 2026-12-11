# REPORT CL133：dev 数据搬到 241，并补齐 783 个缺口 ego

派发：`PROMPT_CL133_dev_to_241_and_783.md`，SHA `758509a8…b1971`，开始前已核对一致。日期 2026-11-11（+08:00）。

## 0. 结论

- **第 1 步：完成。** 传输后的核对全部通过，见 §1 和 `STEP1_TRANSFER.md`。
- **第 2 步：完成，三项验收全部闭合**（验收 1 按用户 2026-11-11 的第二次裁定闭合，见 §5、§11）。
  - 新 H5 位于 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`，SHA `ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa`，共 33,678 条记录，其中 ego 2,915 条。
  - **验收 1 的经过：**
    - 第一类允许差异（方案 A 的副作用，783 个场景 × 非 ego 记录 × ego 槽位 × 第 80 帧）：全部按预期出现，新值都等于原生通过过滤后的值。
    - 此外 403 条记录的 `map_polylines` 里多出 13,767 个差异位置，第一次判定时按派发 §4 停下报告。
    - 这些差异的原因是：距离相等（并列）的多段线排列顺序不同，而每条记录的多段线集合、掩码、中心都完全相同。来源是两台机器的 CPU 不同：243 是 AMD Ryzen 9 9950X，支持 AVX-512；241 是 Intel Core Ultra 7 270K Plus，不支持。`np.argsort` 因此选用了不同的排序内核。
    - 这与豁免无关：298 条受影响记录在 783 个场景之外，其中 23 条是旧有的 ego 记录。
    - 用户裁定把它列为第二类允许差异。403 条记录全部满足判据，验收 1 闭合。
  - 验收 2、3：通过。
- **用户裁定（2026-11-11）**，详见 §11：
  - 以后 dev 评估统一使用新 H5，旧 dev H5 只读保留作证据，不混用；
  - "dev-v1 残留验收"由新 H5 取代来闭合，旧产物在账本上维持 CLOSED_RESIDUAL，不验收，也不用于任何评分；
  - 同一份数据只在一台机器上构建，不跨机器拼接。

## 1. 第 1 步：传输

详见 `STEP1_TRANSFER.md`。要点：

- 由 241 从 243 拉取，单路传输，243 端 `nice -n 19 ionice -c2 -n7`。共用 1 h 28 min。
- `0.h5` 22,508,087,979 B，SHA `3b1639a8…944c`；`provenance.jsonl` SHA `3ee3a65e…968a`。两者都与 CL82 一致。
- 两份清单的 SHA 都与记录一致。
- 2,915 个场景逐个对照 manifest 的 SHA，全部一致。逐文件 SHA 基线存在 `evidence/step1/sha_scenes_all_files.txt`。
- `/mnt/evo` 可用空间：传输前 274.1 GB，传输后 230.7 GB，第 2 步构建后 207.6 GB。

## 2. 第 2 步做了什么

1. **基准写入代码。** 先核对 SHA：`run_full_autobot_h5.py` `e7f999e0…3e0f`、`base_dataset_provenance.py` `8eb457b6…427b6`；E 包 7 个文件（`run_dynamic_autobot_sample.py` `74afc0e0…` 等）。三处都一致：本机副本、243 上的文件、v4 绑定配置。
2. **最小改动。** 只改了一行，存档为 `B1_EXEMPTION.diff`。新文件 `tools/base_dataset_provenance_cl133.py`，SHA `651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7`。
   ```diff
   -            if moving_distance < 2.0 and type=='VEHICLE': continue
   +            if moving_distance < 2.0 and type=='VEHICLE' and k != data['sdc_id']: continue  # CL133-B1-EGO-EXEMPT
   ```
3. **本地夹具测试。** 合成场景，跑的是真实的原生代码；本机缺的包沿用 CL131 的测试替身。
   - `tests/test_b1_exemption.py`，结果见 `tests/test_b1_exemption.out.txt`，T1–T6 全部通过：
     - 豁免只把 ego 加进来；
     - 非 ego 慢车照样被过滤；行人照旧能通过过滤；
     - 豁免后的 ego 记录与"ego 正常通过过滤"时逐元素相同，provenance 也相同；
     - 非 ego 记录的差异恰好等于预期集合，且新值是原生值；
     - ego 第 80 帧本来就无效时没有差异；
     - ego 走得快的场景里新旧完全相同。
   - `tests/test_accept_logic.py`，结果见 `tests/test_accept_logic.out.txt`：验收脚本在正例上判 PASS（实际差异 = 预期差异 = 300 个位置）；四种篡改反例都判 FAIL。
4. **241 上的环境与导入测试。** 见 §6。
5. **完整构建。** 用 `tools/run_cl133_b1.py` 对 2,915 个场景构建一次。单进程，`nice -n 19`，严格守卫。
   - 输出 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/`；旧 dev H5 没有改动，也没有删除。
   - 用时 21 min 16 s，内存峰值 1.4 GB。
   - 2,915 个场景都先核对 SHA 再读取，读完核对 `scenario_id`。
   - provenance 自检 PASS：33,678 个 H5 组、33,678 行 provenance，0 号槽位都是中心对象。
   - 回执：`evidence/step2/build_receipt.json`。
6. **没跑 `corrected_target_gate`。** 理由：它的预期 ego 数是按旧过滤（移动距离 ≥ 2 m）算的，用在新 H5 上必然不符。另外它依赖 243 上 runtime 目录里的 start-token 清单。按用户同意，改用派发规定的三项验收。

## 3. 验收结果

验收脚本 `tools/accept_cl133.py`（`a938822c…`），配置 `evidence/step2/acceptance_config.json`（`4aa4d6ba…`），结果 `evidence/step2/acceptance.json`（`3549dc32…`）。全程只比较相等，不输出、不汇总未来字段的数值。

### 3.1 验收 1：重现（裁定后的口径：差异集合等于预期）——**闭合**

验收脚本按方案 A 的第一类允许差异判定时，结果为不通过（`acceptance.json` 中 `A1.pass = false`，下表为原始读数）。之后用户把第二类允许差异（§5）纳入口径，403 条记录全部满足它的判据，验收 1 由此闭合。逐条判据结果见 `MAP_TIE_ORDER_403_RECORDS.csv`。

| 项 | 值 |
|---|---|
| 比较的旧记录（旧 H5 全部记录） | 32,895 |
| 新 H5 中缺失的旧记录 | 0 |
| provenance 身份与输入字段（scenario_id、中心、n_valid_slots、槽位 ID）的差异 | 0 |
| 受规则约束的记录（783 个场景中的非 ego 记录） | 8,325，其中 ego 在槽位里的 2,934 条 |
| **预期差异位置数** | **14,670** |
| **实际差异位置数** | **28,437** |
| 两者是否完全相等 | **否** |
| 预期位置中实际没出现的 | 0（预期差异全部出现） |
| 规则单元上新值不等于原生值的记录 | 0 |
| 规则外的差异位置 | **13,767，全部在 `map_polylines`**（见 §5） |
| 规则外有差异的记录 | 403，分布在 287 个场景 |
| `group_name` 变化（场景内记录序号后移，不属于身份字段） | 5,560 |

**规则外差异的分布**（`tools/diag_full.py`，不截断的完整比较，结果 `evidence/step2/diag_full.txt`）：

| 分组 | 记录数 |
|---|---|
| 非 ego 记录 | 380 |
| 旧有的 ego 记录（属于 2,132 条之列） | 23 |
| 在 783 个场景之内 | 105 |
| 在 783 个场景之外 | 298 |

规则外有差异的字段只有 `map_polylines`，其他字段都没有。差异位置清单（每条记录最多列 50 个，只有位置，没有数值）在 `evidence/step2/a1_violations.json`。

### 3.2 验收 2：不重不漏——通过

| 项 | 值 |
|---|---|
| 冻结清单行数 / 重复行 | 2,915 / 0 |
| 新 H5 的 ego 记录 | **2,915**（旧 2,132 条 + 新增 783 条） |
| 清单中没有 ego 记录的行 / 不在清单里的 ego 记录 / 同一场景重复的 ego 记录 | 0 / 0 / 0 |
| 清单 `eligible_vehicle_track_ids_json` 都等于场景的 `sdc_id` | 是 |
| 新增记录全部是 ego | 是（783 条） |
| 非 ego 记录集合（旧 30,763 条，新 30,763 条） | 完全相同 |

ego 记录与清单的对应关系只用身份字段计算：`scenario_id`、`center_objects_id`、manifest 中的 recording 和锚点时间戳。

### 3.3 验收 3：783 项独立确认——通过

783 条记录逐条都通过了下表 21 项检查，逐条结果在 `evidence/step2/a3_783.csv`（`b40aafc4…`）。

| 检查 | 通过 |
|---|---|
| 场景 `metadata.sdc_id` → `tracks[sdc_id]` 存在，类型 VEHICLE | 783 |
| 记录的中心对象 = `sdc_id`；provenance 0 号槽位 = `sdc_id` | 783 / 783 |
| 记录历史中 0 号槽位在每个有效帧上 sdc 标志和待预测标志都为 1（原生 one-hot） | 783 |
| 记录中心状态（x、y、航向，float32）= `tracks[sdc_id]` 在锚点帧（第 20 帧）的状态；ego 在锚点帧有效 | 783 / 783 |
| 场景 81 帧；`log_name` 以 recording 开头 | 783 / 783 |
| 独立来源 `dev2915.cbound.json`（`7ac982fa…`）：`start_token` = `scenario_id`，锚点（recording、时间戳）= 冻结清单 | 783 / 783 |
| `ts[20] − ts[0]` 与 cbound 的（锚点 − 起点）时间差相差 < 0.05 s | 783 |
| 冻结清单中对应的行唯一 | 783 |
| **旧过滤排除原因：`object_summary[sdc].moving_distance < 2 m`** | **783**（最小 0.0025 m，中位数 0.0050 m，最大 1.9377 m） |
| 旧过滤的其他条件（类型 VEHICLE，有效比例 ≥ 0.5）都满足，所以只是距离条件把它们排除了 | 783 |
| 783 项集合 = CL75 失败回执 `dev-v1_BATCH_RECEIPT.json`（`49df3b1b…`）中的 `ego_missing` | 是 |

## 4. 原生副作用与本次裁定（以后写进登记修订）

- **副作用：** `trajectory_filter`（`8eb457b6` 第 1024–1025 行）里有：
  ```python
  validity = trajs[idx, :, -1]
  future_mask = validity[current_idx+1:]
  future_mask[-1] = 0
  ```
  这两个都是视图，所以凡是走到这一行的对象，也就是通过了前面类型、有效比例、移动距离三项条件的对象，它在共享轨迹数组里**最后一帧（第 80 帧）的有效位会被清零**。这个改动会传到同一场景所有记录里该对象所在的槽位：`obj_trajs_future_mask[..., 59]` 变为 False，`obj_trajs_future_state[..., 59, :]` 变为 0。如果该对象自己是中心对象，还会影响它的 `center_gt_*`。被过滤掉的对象不受影响。
  - 夹具证明：`tests/probe_filter_side_effect.py`；`tests/test_b1_exemption.py` 的 T4、T5。
- **裁定（用户，2026-11-11）：方案 A。**
  - 豁免的含义是"ego 被当作通过过滤"，第 1024–1025 行的副作用照旧，所以全部 2,915 个 ego 走同一条原生路径。
  - 验收 1 改为"差异集合等于预期"，允许的差异恰好是：783 个场景中的非 ego 记录 × ego 所在槽位 × 未来第 80 帧 × {`obj_trajs_future_mask`, `obj_trajs_future_state`}。每个差异都要等于"该 ego 正常通过过滤"时原生代码产生的值。
  - 预期值的推导：
    - 夹具 T3 证明，豁免后的输出与"同一输入、只把 ego 的移动距离改成 ≥ 2 m、用原代码"的输出逐元素相同；
    - 所以预期值就是 mask 为 False，state 为 0。原因是 `get_agent_data` 第 599 行会把 mask 为 0 的位置上的 future_state 清零。
    - 旧值本来就等于这个值的位置（例如 ego 第 80 帧原本就无效）不算差异，夹具 T5 覆盖了这种情况。
  - 实测：这部分预期差异共 14,670 个位置，全部出现，新值全部等于原生值。

## 5. 第二类允许差异：`map_polylines` 中并列多段线的顺序随 CPU 变化（用户裁定，2026-11-11）

**裁定原文要点：**
- 采用选项 1。验收 1 增加第二类允许差异：`map_polylines` 中距离并列的多段线顺序不同。
- 判据：每条记录的多段线集合相同，`map_polylines_mask` 与 `map_polylines_center` 逐元素相同。
- 现有结果满足这一条，验收 1 闭合。

**判据结果**：403 条记录全部满足。逐条结果见 `MAP_TIE_ORDER_403_RECORDS.csv`（`tools/list_403.py` 生成）。

| 判据 | 满足 |
|---|---|
| 多段线集合相同（按整条多段线比较） | 403 / 403 |
| `map_polylines_mask` 逐元素相同 | 403 / 403 |
| `map_polylines_center` 逐元素相同 | 403 / 403 |
| 除第一类允许差异外，其余差异只在 `map_polylines` | 403 / 403 |
| 规则外差异位置合计 | 13,767，与验收读数一致 |

**涉及范围**：287 个场景、403 条记录。其中非 ego 380 条、旧有 ego 23 条；在 783 个场景之内 105 条、之外 298 条。

**清单文件 `MAP_TIE_ORDER_403_RECORDS.csv`：**
- 每条记录一行，字段：
  - 记录身份：`scenario_id`、`center_objects_id`、`is_ego`；
  - 场景：`recording_id`、`actual_anchor_timestamp_us`、`in_783_scenes`；
  - 新旧 H5 中的组名：`old_group_name`、`new_group_name`；
  - 判据各项：`extra_diff_positions` 及上表各项。
- 种子 2 结束后用它在新、旧 H5 上做 S0 输出对照。

### 原因与证据

- **现象：**
  - 403 条记录的 `map_polylines` 有规则外差异，共 13,767 个位置。
  - 对这 403 条记录逐条检查（`tools/diag_map.py`、`tools/diag_full.py`，只读输入字段）：
    - 每条记录的 `map_polylines` 按整条多段线比较，**集合完全相同**（403/403）；
    - `map_polylines_mask`、`map_polylines_center` 完全相同（403/403）；
    - 其中 145 条记录除类型独热第 6、7 类（白色单虚线、白色单实线）以外的通道完全相同，也就是有两条几何重合、类型不同的车道线互换了位置；其余记录是距离相等、几何不同的多段线互换了位置。
- **机制：**
  - `get_map_data` 第 795 行用 `np.argsort(polyline_center_dist)` 取最近的 256 条多段线。这里用的是默认的不稳定排序，距离相等时谁排前面没有保证。
  - numpy 2.2.6 会按 CPU 选用排序内核：243（AMD Ryzen 9 9950X）有 `avx512f`、`avx512_vbmi2`，241（Intel Core Ultra 7 270K Plus）只有 `avx2`。
  - 输入、代码和 numpy 版本都相同，只是排序内核不同，所以并列元素的先后不同。
  - 未来字段、轨迹字段、`obj_trajs` 槽位顺序（同样用 argsort）都没有出现差异。
- **与豁免无关：** 298 条在 783 个场景之外，其中 23 条是旧有的 ego 记录。
- **影响范围：** 不只是这次的 dev H5。凡是在不同 CPU 上用同一写入器构建 H5（例如以后 Wayformer 在 241 上构建），都可能出现同样的顺序差异。训练用的 H5 都是在 243 上构建的。

### 规则（用户裁定）：同一份数据只在一台机器上构建，不跨机器拼接

- 同一份 H5（例如这份 dev H5，或任何一个训练批次）的全部记录，必须由同一台机器一次构建得到。不得把在不同机器上构建的记录拼进同一份数据。
- 这份新 dev H5 的 33,678 条记录全部在 241 上一次构建，符合这条规则。旧 H5 中由 243 构建的记录没有拼进来。
- 以后在 241 上构建 H5（含 Wayformer）时，都要遵守这条规则；跨机器比较时，要预期 §5 所述的顺序差异。

## 6. 241 上的写入器运行方式（源码目录 + 导入路径；以后 Wayformer 在 241 上构建 H5 时复用）

- **问题：** 241 的 `unitraj_cu128` 环境（从 243 复制而来）里，metadrive 和 scenarionet 是可编辑安装，`__editable__…finder.py` 的 MAPPING 指向 243 的 `/mnt/disk1/thsxw/unitraj_av2_v1/repos/{MetaDrive,ScenarioNet}`。241 上没有这些目录，所以导入失败。环境里的其他包没问题：numpy 2.2.6、h5py 3.16.0、torch 2.11.0+cu128 等都能导入。
- **做法（用户批准；环境不动，不跑 pip，不改 `.pth`）：**
  1. **核对仓库。** 在 243 上以只读方式核对两个仓库（`GIT_OPTIONAL_LOCKS=0`、`git --no-optional-locks status`）：
     - MetaDrive `fe54b03327b14bcfc17a9a04b60c8abbee4d7ab1`、ScenarioNet `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170`；
     - 两个工作区都没有改动、没有未跟踪文件，所以不需要记录 diff；
     - MetaDrive 下没有 `metadrive/assets`，243 上也没有，所以没有资源目录要复制。
  2. **拉取源码和 E 包。** 由 241 从 243 只读拉取（rsync，243 端 `nice -n 19 ionice -c2 -n7`，排除 `__pycache__/`）：
     - `repos/MetaDrive/metadrive` → `/home/thsxw/cl133/src/MetaDrive/metadrive`；
     - `repos/ScenarioNet/scenarionet` → `/home/thsxw/cl133/src/ScenarioNet/scenarionet`；
     - 两者合计 1,473 个文件、93,517,534 B，逐文件 SHA 存在 `evidence/step2/src_sha256.txt`；
     - E 包 7 个文件 → `/home/thsxw/cl133/E/`，SHA 见 `evidence/step2/E_sha256.txt`，与 v4 绑定值一致。
  3. **运行时加导入路径。** 只在写入进程里把 `/home/thsxw/cl133/src/MetaDrive` 和 `/home/thsxw/cl133/src/ScenarioNet` 放到 `sys.path` 最前面。普通的路径查找排在可编辑安装的查找器前面，所以会先找到这两个副本。
  4. **启动方式。**
     - `env -i` 清空环境变量，只设：`CUDA_VISIBLE_DEVICES=` 和各线程数为 1，与 E 包的 ENV 相同；`PYTHONDONTWRITEBYTECODE=1`；`MPLCONFIGDIR`、`XDG_CACHE_HOME`、`TMPDIR`、`NUMBA_CACHE_DIR` 都放在任务工作目录下。
     - 用 `python -I -B` 运行，当前目录设在工作目录，`nice -n 19`。
     - 脚本：`deploy/stage_a2_import.sh`、`deploy/stage_b_build.sh`。
  5. **守卫。** `tools/cl133_guard.py` 第二版（`4bf66871…`），用 `sys.addaudithook` 实现：
     - 网络事件、写到允许目录以外、除 `uname`、`fc-list` 以外的任何进程启动，都判为拒绝；
     - 导入测试时只记录，正式构建时直接中止；
     - 删除等操作如果给的是相对目录句柄的路径，就经 `/proc/self/fd` 解析出真实路径再判断。
     - 第一版的问题：没解析目录句柄，把 filelock 导入时在 `TMPDIR` 里的硬链接自检误判成了"删除允许目录以外的文件"；而且拒绝所有进程启动。第一次导入测试因此判为失败。改出第二版后，在新的空工作目录里重跑导入测试才通过。
  6. **导入测试结果**（`tools/import_test_241.py`，`evidence/step2/import_test2.json`）：
     - 173 个 metadrive、scenarionet、unitraj 模块全部解析到允许的位置：
       - `metadrive` → `/home/thsxw/cl133/src/MetaDrive/metadrive/__init__.py`；
       - `scenarionet.common_utils` → `/home/thsxw/cl133/src/ScenarioNet/scenarionet/common_utils.py`；
       - `unitraj.datasets.base_dataset` → `/home/thsxw/cl133/code/base_dataset_provenance_cl133.py`；
       - 其余 unitraj 模块 → `/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch`。
     - `unitraj`、`unitraj.datasets` 是写入器按原样建的命名空间模块，没有 `__file__`。
     - 没有网络活动，没有被拒绝的事件；源码副本 1,676 个条目前后完全相同，即没有写入包目录。
     - 只记录到 3 次放行的探测：`uname -p`（platform 模块）和 `fc-list` 两次（matplotlib 在 `MPLCONFIGDIR` 里生成字体缓存）。
     - 读取配置 `c99862…` 与写入器的 CONFIG 一致。
  7. **构建时的复核。** 构建回执里也记录了各模块的 `__file__`，解析位置与导入测试相同。严格守卫全程没有中止。
- **复用时要注意：** §5 的 CPU 相关排序差异。在 241 上构建的 H5，和在 243 上构建的同一份数据，`map_polylines` 中并列多段线的顺序可能不同。

## 7. 与 243 上 dev-v1 那次构建的全部区别（都不涉及记录取值）

1. 写入器的 provenance 基础文件换成 CL133 副本：只改一行，即豁免。
2. metadrive、scenarionet 来自源码副本，提交号与 243 上一致，见 §6。
3. manifest 里的场景路径前缀在内存中从 243 换成 241；每个场景读取前仍按 manifest 的 SHA 核对，读取后核对 `scenario_id`。这部分沿用原 `guarded_reader`，没有改动。
4. 不跑 `corrected_target_gate`，理由见 §2 第 6 项。没有账本操作和预占；运行时目录在 `/home/thsxw/cl133/work`，不在 tmpfs。
5. 机器不同：CPU 不同，所以排序内核不同，见 §5。

## 8. "dev-v1 残留验收"的含义（派发 §0 要求从材料里找原文）

- **它指什么：** dev-v1 批次在账本里的 CLOSED_RESIDUAL 产物的验收：token `9e73a61cde494566b926dd8424c1418b`，残留 22,548,795,392 B，残留树 SHA `c9257f7b…`，输出根 `P/data/h5/dev-v1-autobot-full`。依据：
  - `cl85_dev_confirm/PROMPT_CL_v0_85_dev_confirm_shell.md` 第 12、16、53 行；
  - `cl83_driver_v4_1/STAGE_A_REPORT_v4_1.md` 第 48–57 行：`acceptance_status: NOT_ACCEPTED`；
  - `CL84_REPORT.md` §6 第 7 条："A5、dev-v1 残留验收……未做"。
- **具体判据：未找到。** CL82、CL84、CL85 都只写"不验收残留"或"未做"。`plan_2026-10-31_first_training/PRETRAINING_DECISION_SHEET_v1.md` 第 89 行写："残留验收自身的具体判据：所读文件中未找到"。本报告没有自行定义它。
- **闭合方式（用户裁定，2026-11-11）：** "dev-v1 残留验收"由新 H5 取代来闭合。旧产物在账本上维持 CLOSED_RESIDUAL，不验收，也不用于任何评分。本任务没有对账本做任何操作。

## 9. 约束遵守情况

- 每次在服务器上执行任务前都跑了 `nvidia-smi`。没有 kill 或修改其他用户的进程，没有动 `nvidia-cuda-mps-server`，没有用 sudo。SSH 都用密钥加 `BatchMode=yes`，没有向已存在的终端发送输入。
- 243 上只读：rsync 发送端、git 只读命令、stat、find、sha256sum，没有写入任何文件。
- 241 上只写了两处：`/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/` 和 `/home/thsxw/cl133/`。没有安装或升级任何东西，环境没有改动。
- 没有碰种子 1/2/3 的进程、写域和训练数据目录，也没有碰 CL131 的目录。没有读取 confirmation 和 sealed，也没有列出它们的目录。
- 旧 dev H5（241 上的副本和 243 上的原件）都没有改动，也没有删除。
- 本机只写了 `T5\cl133_dev_to_241_and_783\`。
- 没有读取未来真值：验收和诊断对未来字段只做新旧相等判断，不输出、不汇总其数值。验收 3 报告的 `moving_distance` 是派发明确要求的旧过滤依据，取自场景的 `object_summary`。

## 10. 交付物

- `REPORT_CL133.md`（本文件）、`STEP1_TRANSFER.md`、`SHA256SUMS_CL133.txt`、`B1_EXEMPTION.diff`。
- `MAP_TIE_ORDER_403_RECORDS.csv`：403 条记录的清单，内容为记录身份、场景、新旧组名和判据结果，见 §5。
- `tools/`：写入器副本、构建驱动、守卫、导入测试、验收脚本、比较模块、诊断脚本、第 1 步传输脚本。
- `tests/`：夹具测试及其输出。
- `deploy/`：241 上的 plan（`d64482cc…`）和各阶段启动脚本。
- `evidence/step1/`、`evidence/step2/`：日志、回执、SHA 清单、验收结果。

## 11. 用户裁定汇总（2026-11-11，均为用户裁定）

| # | 裁定 | 落实 |
|---|---|---|
| 1 | 豁免实现采用方案 A：ego 被当作通过过滤，第 1024–1025 行的副作用照旧；验收 1 改为"差异集合等于预期"（第一类允许差异） | §2、§4；14,670 个预期位置全部出现，新值都等于原生值 |
| 2 | 241 缺 metadrive/scenarionet：从 243 只读拉取源码目录和 E 包到 `/home/thsxw/cl133/`，只在本任务进程里加导入路径；环境不动，不跑 pip，不改 `.pth`。不跑 `corrected_target_gate`，改用三项验收 | §2 第 6 项、§6 |
| 3 | 验收 1 增加第二类允许差异：`map_polylines` 中距离并列的多段线顺序不同（判据：多段线集合相同，掩码和中心逐元素相同）；验收 1 闭合 | §3.1、§5；403/403 满足 |
| 4 | 同一份数据只在一台机器上构建，不跨机器拼接 | §5 |
| 5 | 以后 dev 评估统一使用新 H5 `ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa`（`/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`，provenance `06a8e24c…3173`）；旧 dev H5（`3b1639a8…944c`，243 原件及 241 副本）只读保留作证据，不混用 | 本任务没有改动或删除任何旧文件 |
| 6 | "dev-v1 残留验收"由新 H5 取代来闭合；旧产物在账本上维持 CLOSED_RESIDUAL，不验收，也不用于任何评分 | §8；没有做任何账本操作 |
| 7 | 403 条记录的清单单独存档，种子 2 结束后用它在新、旧 H5 上做 S0 输出对照 | `MAP_TIE_ORDER_403_RECORDS.csv`（SHA 见 `SHA256SUMS_CL133.txt`） |

本任务到此结束。乙层的三项（B1 实现验证、783 项独立确认、dev-v1 残留验收）都已按以上裁定闭合。
