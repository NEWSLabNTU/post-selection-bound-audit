# 交接给 Codex（2026-10-30，Claude 额度不足）

合同 `SF-OBS-BOUNDARY-20261026-v1`，按 ARIS `experiment-bridge` 推进。本文件只是交接说明，不授权任何操作。

## 0. 开工前先读，读完先用中文向用户汇报，不要执行任何操作

1. `AGENTS.md`（规则照旧）。
2. 本文件。
3. `aris-handoff/refine-logs/EXPERIMENT_TRACKER.md`：从"2026-10-29 Codex额度用尽，工作交回Claude"这一条读到末尾。
4. `aris-handoff/config/execution_policy.json`：当前所有 `authorized` 都是 false。
5. `.aris/traces/experiment-bridge/2026-10-27_run02/` 下的 055–072，即复审请求、结论和元数据。

## 1. 用户的两条原则（原话）

> "一方面我的底线是任何操作不能影响到另一主线的任务、环境、数据集，但是科研线的要求是要依照ARIS来推进"

**底线**：另一主线的目录树（`/mnt/disk1/thsxw/unitraj_av2_v1`）、它的环境、conda、缓存和数据集，一律不写入、不安装、不移动、不删除。共享负载要压低，包括机械盘读写、内存和 GPU。

**流程**：
- `AUTO_DEPLOY=false`：每次读真实数据、操作服务器或部署之前：
  1. 先拿确切命令和 SHA 请用户批准；
  2. 把用户原话写进 policy，并置 `authorized: true`；
  3. 执行后立即置回 false；
  4. 结果写进 tracker。
- `CODE_REVIEW=true`：凡是碰真实数据或服务器的脚本，都要先经 fresh 复审，最多两轮。第 2 轮仍判 BLOCK 就停下，向用户报告。
- `SANITY_FIRST=true`、`MAX_PARALLEL_RUNS=1`。
- 用户曾说过一次放宽审批的话，随后澄清不是放宽，审批方式不变。当时 Claude 试图把放宽写进 policy，被安全检查拦下，policy 没有改动。

**复审身份记录**：之前的复审都是 Claude 审 Claude，属于同家族，结论暂定（provisional）。Codex 复审 Claude 写的代码算跨家族；Codex 复审 Codex 写的代码算同家族。

## 2. 当前状态（2026-10-29 晚，用户说"先停在这"）

| 项目 | 状态 | 证据 |
|---|---|---|
| mini 驱动 v2、mini 冒烟 | 真实 mini 数据跑通，每条约 391 KB JSON、约 0.15 s | `runs/.../mini_compat/RUN_20261029_01/summary.json` |
| 规模化改造 | 复审 065 PASS，下列为当前应使用的版本：<br>• 数据层 `formal_data_{store,boundary,extract,load}_v5`<br>• K：`formal_k_{boundary,run}_v4` + `select_v3` + `math_v2`<br>• 训练：`formal_training_{boundary,run}_v4`<br>• R05：`formal_calibration_run_v3` | `runs/.../local_engineering_batch2/SCALEUP_v5_test_20261029_162129/REPORT.json` |
| 本线独立环境 | 本机 WSL 的 `/home/thsxw/skillformer_envs/sf_server_cu128`（Python 3.9.25、torch 2.7.1+cu128），已打包 | 包 SHA `2baa6a57c0567ff85903262ce2c684a9bfab5c47134d8684eac888cfeb84d887`；`env/server_cu128/*record*` |
| 本机地图核实 | 四城齐全，与 v1.1 日志对齐（预设读法：真实位姿过阈值、50 m 对照不过） | `runs/.../mini_compat/MAP_VERIFY_20261029.json`（SHA `6d153b10…`） |
| 服务器登记 v6 | 已运行 | `runs/.../server_registration/PROBE_v6_20261029_172742/` |
| 服务器部署 | 成功：工作目录 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1`，内有 `env/sf_server_cu128`、`maps/`（四城）、`code/aris-handoff/`（60 个文件）、`incoming/`、`tmp/`；CPU 测试 132/132 通过，无跳过；页缓存已释放 | `runs/.../server_deploy/DEPLOY_20261029_201753/`（SUMMARY.json） |

已审文件一律冻结，不改；新改动另存新版本。旧的 v1–v4 系列保留不用。

## 3. 服务器事实与必须沿用的做法

**连接**
- 用 Windows OpenSSH：`C:\Windows\System32\OpenSSH\ssh.exe`，选项照抄 `tools/deploy_server_v2.py` 的 `SSH_OPTIONS`（含 `-F none`、`BatchMode`、`StrictHostKeyChecking=yes`）。
- 用默认身份文件，私钥路径不得写入任何文件或记录。
- WSL 里的 ssh 认证不可用。

**远程命令一律在干净环境中运行**
- 格式：`nice -n 19 timeout … env -i PATH=/usr/bin:/bin HOME=<WORK>/tmp/home … bash --noprofile --norc -p -c '<命令>'`。
- 具体照抄 `deploy_server_v2.py` 里的 `CLEAN_ENV`。
- Python 只用 `<WORK>/env/sf_server_cu128/bin/python`，参数 `-I -B`（unittest 用 `-E -s -B`）。
- 服务器上已有的 python 和 conda 属于另一主线，绝不使用。

**只写 `<WORK>`；数据只读。**

**硬件与负载**
- 单块机械盘，调度器 mq-deadline，ionice 无效，读写要靠自己限速、分批、暂停。
- 交换区几乎用尽：给进程设 `prlimit --as`，重任务加 `choom -n 1000`。
- 负载常在 20 左右：沿用部署脚本的预检阈值——load1 ≤ 24、MemAvailable ≥ 8 GiB、PSI io some avg60 ≤ 10、full avg60 ≤ 5。不满足就停，换时间再来。

**训练时**
- 打开文件数的软上限是 1024，训练命令要用 `prlimit --nofile` 调高。InputSequence 每个父日志映射 2 个文件，D0+V0 约 614 个。
- 训练结束时会重算约 25 GB 的映射文件哈希，要计入时限。

**其他**
- 服务器时钟比本机慢约 4 分钟。
- 本机取退出码请用 Python `subprocess`。PowerShell `Start-Process` 的 ExitCode 会丢失；登记 v6 就因此没拿到退出码。

## 4. 下一步：第一个 D0 父日志的真实提取（尚未开始）

1. **选父日志**：取冻结 D0 清单 `runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv` 中名称排序第一的父日志，包含它的全部分片（数量见该 csv 的 `db_shards`）。
2. **登记分片元数据**：需要每个分片在服务器上的绝对路径、size_bytes 和 mtime_ns。
   - 路径布局参考项目内 `runs/.../preflight/source_manifest.json` 与 `audit/executed-probes/20261026/` 中的旧探针，只作参考，不重跑旧探针。
   - 写一个只 stat 这几个文件的只读脚本：不列目录、不打开数据库。经复审、用户批准后运行。
3. **写 v5 提取请求**：role D0、该父日志、db_files、`store: per_parent_npy_v5`、按该父日志网格点数设 `max_records`、`per_parent_max_seconds`、`max_seconds`。
   - `map_files` 指向 `<WORK>/maps`（附 size/mtime/version）；`map_metadata`。
   - `processor_sources` 指向 `<WORK>/code/aris-handoff/audit/source-text/current-wayformer-{wf_dataset,utils}.py`。
   - `processor_config`；`sampling_rule: nearest_grid_v3`；`code_sha256` 按 `formal_data_boundary_v5.CODE_FILES`。
   - 授权键 `formal_data_extraction`：roles [D0]、db_identity_mode、sampling_rule、tool_sha256、control_sha256、expires_at。
   - 服务器上的控制文件（policy/freeze/parents/request/contract）要另外打成小包传到 `<WORK>`，SHA 核对后使用。
4. **运行**：在服务器上，以干净环境 + `prlimit` + `nice` + `timeout` 运行 `formal_data_extract_v5.py`，输出到 `<WORK>/runs/<唯一目录>`。用 GNU `time -v` 记录峰值内存与读盘量，记录每条耗时和产物字节。
5. **地图对齐复查**：用与 `verify_local_maps_v2.py` 相同的读法（预设阈值 + 50 m 对照），在服务器上对该父日志的城市做一次。这需要新的小脚本，也要先复审。
6. **回传范围**：只回传 summary、exclusions、哈希和日志，数值产物留在服务器。

之后的顺序：按角色扩批（每个角色一条运行器命令）→ K → codec-1 与 A4 标定（定 U）→ 展示训练有效配置 → 正式训练审批。GPU 每次都要单独征得用户同意：5090 是共用的。

## 5. 已知缺口（如实保留，不得掩盖）

- **规模化 v5**
  - 变异测试有缺口：复审者逐行删除 28 处检查，测试只发现 2 处。
  - InputSequence 的句柄检查没有把 D0 和 V0 累计；用 `prlimit --nofile` 兜底。
- **部署**
  - conda-unpack 之后，bin 里仍有 1 个文件含旧构建路径，多半是 conda-unpack 自身。
  - 交换区只记录、未设门槛。
  - 本机中止不会让服务器上正在进行的解包立即停止。
- **地图**：只验证了城市、坐标系和大致几何；版本号只是与凭记忆的 v1.0 标签一致，未经官方清单核实。
- **其他**：新训练入口没有完整继承旧 Lightning 初始化和 OneCycle 的其余默认值，此前已披露；正式训练前必须展示有效配置。

## 6. 不要做

- 不改已审文件。
- 不改合同、预注册、假设。
- 不读 B，不解锁正式测试。
- 不推送、不调用付费 API、不上传。
- 不删除服务器 `<WORK>` 或本机暂存，这些都须用户决定。
- 不在另一主线的目录或环境写入。
- 不使用服务器已有的 conda。

## 7. 本机暂存与缓存（保留，删除须用户决定）

- `D:\Codex\skillformer_staging\`：`bundle_20261029`、`stage_20261029`，部署时已使用。
- WSL：`/home/thsxw/skillformer_envs/`（环境与 dist 包）。另有 `/home/thsxw/.cache/pip/wheels/` 下的一份 nuplan wheel 缓存，是构建时的附带写入，已披露。
