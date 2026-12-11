# 执行任务 CL v0.61：AutoBot 全量 H5 执行合同 —— 阶段 0

> 用户于 2026-10-27 18:36 把四项待定事项（dev 口径、数值、旧 HELD 处置、审批结构）委托给审查方决定；审查方的决定已写入本文第 3 节与第 6 节。
> **本提示只授权阶段 0**（一次性准备：只读核查、本地实现与单测、隔离目录中的合成负载外壳验证）。阶段 1（第 6 批在生产账本下首跑）由审查方读完阶段 0 报告后另行放行，本提示不授权任何生产写入。第 7–20 批与 dev 使用同一入口、同一判据，在阶段 1 报告后再定。

## 0. 不变的前提

- 安全约束沿用 `task_CL_v0_51_recovery_prep\PROMPT_CL_v0_51.md` 第 0 节原文；SSH 参数沿用 v0.50 的 `SSH=[...]`；每段服务器脚本开头 `nvidia-smi`。
- 科学路线（用户 10/26 决定）：冻结原生 AutoBot 基线，**不改排序、不改破平、不动 E 的任何现有输出键的值**；写出时记录实际槽位 ID、padding、中心索引和上游引用；训练、S0、oracle 和策略共用这一份 H5。
- 输入只能是已批准并绑定 SHA 的生产场景文件。原始场景文件与身份绑定一律不改。
- 隔离账本以后只用 `mode=ro&immutable=1` 打开，且只在确认没有活动写入者时打开；v0.60 发现 `mode=ro` 仍会改写 `-shm`。
- 停止规则：需要改进程生命周期、账本语义、授权边界或数据定义才能解决的问题，停下报告，不当小修。

## 1. 合同的六个环节与各自的判据

| 环节 | 内容 | 判据（任一不满足即停） |
|---|---|---|
| 获准输入 | 每批的允许名单 = 该批已提交索引的 `scene_manifest.json`（路径、SHA、scenario_id、recording_id、anchor_ts）；首批用 `batch_index.json`（1,416 条路径+SHA，SHA `062ad7d3…`）加 1.3 节的关联 | writer 打开每个文件前核 SHA；文件内 `metadata.scenario_id` 等于名单的 scenario_id |
| 原生 H5 与身份记录 | E 的 writer `run_dynamic_autobot_sample.py`（SHA `74afc0e0…`）处理该批全部场景，目标为通过冻结 `trajectory_filter` 的全部 VEHICLE；旁路记录每条记录的槽位对象 ID（1.2 节） | 期望目标集合 = A 名单该批登记目标；缺/多/重复/未映射均为 0；ego 与 sdc 映射全对；每条记录 `slot_object_ids[0] == center_objects_id` |
| 资源与计费 | runtime 在 tmpfs（命名空间内），产物在磁盘预占目录；内核上限（2 节）；账本开始授权一次，不逐次上报 | 退出后产物目录文件数 ≤ 上限，分配字节 ≤ 预占；cgroup 无 OOM；`memory.swap.current` 恒为 0 |
| 提交 / 失败留存 | 成功：父进程（命名空间外）退出证明 → 产物树两次快照稳定 → commit 实测值。失败：hold 实测值 → close_held，产物留存不删 | commit 前后产物树 SHA 不变；失败时不重试、不续写 |
| 原生读取 | 用绑定的 UniTraj `base_dataset.py`（SHA `c190bd89…`）按训练读取方式打开 H5，逐条读出并 collate（batch_size=1），全量而非抽样 | 读出的 `(scenario_id, center_objects_id)` 集合等于写入期望；每条可 collate 成功；dtype/shape 与第 6 批样本记录一致 |
| 共用基线 | H5 + provenance 表 + 本合同回执 = 冻结输入；训练与 S0 以此为输入，读取代码绑定同一 SHA | S0 恒等重放读到的记录与 H5 逐位相等（阶段 2 的事，此处只登记要求） |

### 1.1 第 6 批首跑独有的对照（几乎免费）
第 6 批样本 H5（`0.h5`，SHA `98aca37d…`，859 目标）与全量 H5 中同一 `(scenario_id, center_objects_id)` 的记录逐键比较，用 v0.50 的精确比较规则（dtype、shape、非 NaN 按位、正负零区分、同位置 NaN 相等）。
- 推断依据：同一场景文件、同一原生排序，产物应逐位相等。
- 全部相等 → 全量入口没有改变 E 的产物；任一不等 → 停，定位，不放行。

### 1.2 槽位身份的旁路记录（E 的唯一改动）
v0.60 已核：原生记录没有逐槽位 track ID，`track_index_to_predict` 恒为 0，中心是否恒在第 0 槽无法从源码判断。
- 在绑定的 `base_dataset.py` 副本中，`get_agent_data` 计算 `topk_idxs` 后，把 `object_id[topk_idxs]`（补齐槽位记为空）和 `center` 的原始索引存入一个旁路列表；`process_data_chunk` 在每个 group 写完后，把 `(group_name, scenario_id, center_objects_id, slot_object_ids, n_valid_slots)` 追加到产物目录的 `provenance.jsonl`。
- **不向 H5 增加任何 dataset，不改任何现有键的值**，训练读取端不受影响。
- 本地单测：对一个合成场景，旁路记录的 `slot_object_ids` 与按同一距离规则手算的结果一致；补丁前后 ret_dict 逐键相等。
- 阶段 1 的 1.1 节对照是这个改动的真实验收。

### 1.3 首批 1,408 条锚点关联（消费时闭合）
- 首批 1,416 个文件：读每个文件的 `metadata.scenario_id` 和 `metadata.log_name`，分别对回 A 名单的 `actual_anchor_token` 和 `recording_id`（E 检查器已在用这两个规则：`corrected_target_gate.py:93-94, :103`）。
- 得到的关联与现有 8 条已知关联一致，且 1,416 条一一对应、无重复 → 登记闭合。对不上 → 停。
- 这一步在阶段 0 只读完成，不等 H5。

### 1.4 dev（阶段 0 只准备，不写 H5）
- 只读算 2,915 个文件的 SHA，生成 dev 允许名单（文件、路径、SHA、scenario_id）。
- `production_entry.py` 的 dev 版本（`550cc8e0…`）与最终生产版本（`996550b5…`）做 diff，只回答一个问题：差异是否触及场景内容的生成（anchor_81 与 backward_velocity 两个适配器 SHA 两侧相同，manifest schema 与速度版本相同）。只列差异，不下结论。
- dev H5 的逐目标口径协议未写（v0.60 §5.3）。**审查方决定：按 (a) 写出，按 ego 登记。** 写出端走与训练完全相同的原生路径（全部通过冻结 `trajectory_filter` 的 VEHICLE），不在 E 的目标循环里加任何过滤；**dev 的登记评估与拟合总体 = 其中 `center_objects_id == metadata.sdc_id` 的 ego 记录**，这与协议 §2.3 第 3 条“评估目标只取 ego”一致，非 ego 记录不是任何已登记总体，使用它们须另行登记。理由：ego-only 需要改原生目标循环，而 (a) 让第 6 批的逐位对照同时验收 dev 的写出路径。另须报告：2,915 个 dev 锚点中 ego 未通过冻结过滤器的锚点数与清单（它们是“无合格窗口”的单位，按协议保留并报告，不替补）。

## 2. 执行外壳（内核约束；v0.60 已核服务器全部支持）

```
systemd-run --user --scope --unit=h5-<batch>-<随机> \
  -p MemoryMax=<M> -p MemorySwapMax=0 -p TasksMax=64 -p CPUQuota=100% -- \
  unshare --user --map-root-user --mount --pid --fork --mount-proc -- \
  <convert/unitraj 对应 python> -B -I <supervisor.py> <batch-plan.json>
```

- supervisor 是 PID 命名空间 1 号进程：挂 `/tmp`（tmpfs，size=<T>）与 `/dev/shm`（size=64m）；设 `TMPDIR/MPLCONFIGDIR/XDG_CACHE_HOME/NUMBA_CACHE_DIR/HOME` 指向 `/tmp` 之下；对自身启用 Landlock：仅 `/tmp`、`/dev/shm` 和本批产物目录 `<P>/data/h5/<batch>/` 可写，其余只读；设 `RLIMIT_FSIZE = 产物单文件预占`、`RLIMIT_AS`；然后启动 E writer 为子进程，`waitpid`，把退出码、`memory.peak`、`memory.events`、产物目录清单写到产物目录的 `supervisor_receipt.json`，退出。
- 产物目录事先由命名空间外的 D 父进程创建并在账本预占（`reserve` + 一次 `authorize_write(actual=0, next=reserved)`）；E 的 `.work` 不再放产物目录下（它搬进了 tmpfs）。
- 总写入上限：产物目录文件数上限 N=16（第 6 批样本为 10 个文件），单文件 ≤ FSIZE，磁盘总增量 ≤ N × FSIZE；runtime 上限 = T；内存上限 = M（含 tmpfs 页）。
- 异常结束（超时、OOM、SSH 断、崩溃）统一归为 1 号进程结束，内核清掉全部后代；D 父进程随后 hold → close_held，产物留存。
- 验证（合成负载，阶段 0 在隔离目录做一次，沿用 v0.52 草案的 V0–V8，改动：写域测试中“产物目录可写、其父目录不可写”；V3 增加“产物文件超过 FSIZE 时收到 SIGXFSZ/EFBIG”）。

## 3. 数值（审查方已定，依据在右列）

| 项 | 建议值 | 依据 |
|---|---|---|
| 单目标逻辑字节 | 684,254 B | 第 6 批样本 587,773,202 / 859（已核） |
| 每批产物预占 | ceil4K(该批 A 登记目标数 × 684,254 × 1.25) + 512 MiB sidecar 余量 | 记录为固定形状数组（15 agents / 256 roads / 20 points），单目标字节近似常数，1.25 为余量；sidecar 按样本外推：`file_list.pkl` 924 KB/24 场景 → 全批约 136 MB，加 checker、gate、provenance 各数 MB |
| FSIZE | = 每批产物预占 | 单 H5 文件 |
| N（文件数上限） | 16 | 样本 10 个 |
| M（MemoryMax） | 12 GiB，`MemorySwapMax=0` | 服务器 MemAvailable 约 39 GiB（共享主机）；样本 writer 峰值未记录，d49 失败导入时 RSS 约 0.6 GiB；阶段 1 记录 `memory.peak`，后续批次若峰值超过 6 GiB 再复议 |
| T（runtime tmpfs） | 2 GiB | 样本 runtime 约 1.3 MB；全批 `file_list.pkl` 与 `0.pkl` 会大一些 |
| 单批墙钟上限 | 6 h | 样本 24 场景 / 859 目标用时 105 s；按目标外推每批约 72 min，按场景外推约 4.3 h，两者差 3.6 倍，无法从一个数据点分辨，所以取宽；阶段 1 实测后收紧 |
| 训练全量估计 | 705,826 × 684,254 ≈ 483 GB；dev 约 2,915 × 10.2 × 684,254 ≈ 20 GB | autobot_h5 上限 1.1 TB，已提交 13 GB，free 8.11 TB（已核）；10.2 = 705,826 / 69,149 |

## 4. 阶段 0（一次性，批准后执行）
1. 1.3 首批关联（只读）；1.4 dev SHA 名单与 production_entry diff（只读）。
2. E 旁路补丁 + 本地单测；supervisor + D 父进程改动（预占一次、hold/close_held 收尾）+ 本地单测；提交的代码清单与 SHA。
3. 外壳验证 V0–V8（隔离目录，合成负载）。
4. 旧 1 GiB HELD `973eb53b…`（actual 0，无 writer 身份，输出根 `data/h5/train-s02-batch-0001-autobot-sample-gate`）：**审查方决定在阶段 1 开始前关闭**，用 `close_held` 的路径静止模式（不传 worker 身份）。阶段 0 只做只读准备：该输出根是否存在、其中有什么、分配字节数；若目录不存在或 `_tree_state` 会失败，写明，阶段 1 时不强制。
5. 交付 `STAGE0_REPORT.md`；任一项未过即停。

## 5. 阶段 1（第 6 批，生产账本，单独批准后执行一次）
预算四闸（新鲜 free、在途、本批预占、全部未来义务含 dev）→ 预占 → 外壳内运行 writer（全部 3,532 场景）→ 退出证明 → provenance 核验（1 节第 2 行）→ 1.1 对照（859 目标）→ 原生读取全量 census → 产物树稳定 → commit。任一步不满足：hold、close_held、报告，不重试。

交付：`STAGE1_REPORT.md`、`HANDOFF.json`、`evidence\`，含每条判据的原始数字。结论只写观测事实。

## 6. 审批结构（审查方已定）
- 阶段 0：本提示即授权，立即执行。只读、本地、隔离目录合成负载；不写生产账本、不写生产目录。
- 阶段 1：审查方读完 `STAGE0_REPORT.md` 后决定放行与否，放行前把判断与依据发给用户，用户未反对即执行；执行时先关闭旧 1 GiB HELD，再做第 6 批。任一判据不满足即 hold → close_held → 报告，不重试。
- 第 7–20 批与 dev：阶段 1 报告通过后，由审查方按同一判据逐批放行（串行、同入口），每批回执进日志；dev 单独一份回执，含 ego 过滤器未通过锚点清单。

## 7. 阶段 0 交付
`D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\` 下：`STAGE0_REPORT.md`（中文，按第 4 节逐项，每项标明已核 / 未找到 / 无法判断）、`HANDOFF.json`（代码清单与 SHA、外壳验证 V0–V8 逐项结果、首批关联结果、dev 名单 SHA、production_entry diff 摘要、旧 HELD 目录只读结果）、`evidence\`。
服务器上阶段 0 只允许在 `/mnt/disk1/thsxw/unitraj_av2_v1/isolation/cl61_shell_a1` 下写入（外壳验证的哨兵与合成负载），结束后列出留下的全部文件；不删除。
