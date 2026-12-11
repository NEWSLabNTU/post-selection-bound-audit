# 执行任务 CL v0.51：生产恢复前准备（并行轨道，不续跑生产）

你是执行方。审查方（另一个 Claude 会话）和用户负责审查与审批。本提示由用户转交，**只授权下面 A–E 五步**：服务器只读检查、本地实现、在新的隔离命名空间里验收、只读证据整理。**不授权任何生产操作**，包括：
- 关闭或改动生产 HELD；
- 写生产账本；
- 恢复第 6 批生产索引；
- 续跑第 7–20 批；
- H5、Wayformer 或训练。

本提示没覆盖的情况，一律停在当前步骤，写清现状交回，不要猜。

## 0. 安全约束（原文，全部有效）

- 「执行任何任务前必须先 `nvidia-smi` 检查」（每段服务器端脚本开头都要运行并记录）
- 「不要 kill 或修改任何其他用户进程，尤其不要动 `nvidia-cuda-mps-server`」
- 「不允许使用 `sudo`」
- 「不要把大型数据集复制到 `/home`」
- 「不要删除服务器已有文件，除非确认是本次迁移自己创建的」（本任务不删除任何文件）
- 「不要安装或升级服务器 NVIDIA driver，不要安装系统级 CUDA toolkit」
- 「遇到不确定的数据路径、依赖版本或实验逻辑时停下来告诉我，不要猜」
- 「不要向任何已存在的终端发送输入。需要查看状态时，新开只读命令（基于密钥的 SSH，加 -o BatchMode=yes），只读取文件和进程状态，不写入、不终止任何进程。」
- 「凡是需要登录、认证或接受条款才能进行的列举或下载……一律不尝试。不得读取、调用或复用本机/服务器已有的 gcloud、AWS、浏览器 cookie、token……或其他认证状态」
- 「未经用户再次明确批准，不得下载任何完整数据集。」
- SSH 沿用 `task_CL_v0_50_memory_compare_resume\deploy_once.py` 中的 `SSH=[...]` 参数；不得查看、打印、复制或传输私钥内容。
- 生产账本只能以只读方式打开：用 `?mode=ro` 的 URI，或用已有的不可变快照。
- 生产调度器、两笔生产 HELD、生产输出目录、共享地图根目录：一律不碰。
- 不手改任何账本，不建假目录，不新增账本例外，不放宽任何已有检查。

**停止规则**：如果一个问题需要改进程生命周期、账本语义、授权边界或数据定义才能解决，立即停下报告，不要当作“小修”处理。

**用户 10/25 定下的数据规则（本轮及以后都适用）**：
- 原始场景文件及其身份绑定一律保留，不重写、不重排、不重转。
- 场景字典的键顺序对模型输入的影响，目前是 H5 与训练之前**尚未解决**的关口。任何文件都不得写成“已排除”或“无影响”。
- 以后如果修改对象排序或同距离破平规则，要登记为预处理变更，并重新检查受影响的样本门控。

## 1. 背景与材料（先读）

本地根目录：`D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\`

- 第 6 批停止与诊断：
  - `task_D_v0_33_index_recovery_integration\`：3,532/3,532 场景 SHA 只读核验，以及分块记录；
  - `task_D_v0_27_production_contract\`：生产计划 `outputs_final\MACHINE_PLAN_V0_27.json`（SHA 29da9469…）、`code\budget_forecast.py`、`code\c_dispatch_adapter.py`、`build_pending_plan.py`。
- 修复后的 C 版本：`task_C_v1_10_3\`，其中 `CONTRACT.txt`、`HANDOFF.json`、`code\`，重点是：
  - `index_only_entry.py`、`index_payloads.py`、`index_publisher.py`；
  - `published_revalidation.py`、`recording_dispatcher.py`、`recording_lifecycle.py`、`recording_worker.py`、`production_entry.py`；
  - `runtime_contract.py`、`sync_font_discovery.py`、`readonly_maps.py`。
- 最终隔离验收：`task_D_v0_46_c1103_final_isolated_acceptance\`（`REPORT.md`、`HANDOFF.json`、`HEADROOM.json`、`server_evidence\`）。按它的 HANDOFF，以下几项**尚未运行**：
  - 第 6 批真实 index-only 与边界用例；
  - 第 2–6 批历史重新绑定登记；
  - 生产完成预算审批；
  - H5、闸门、Wayformer、训练。
- 最近一轮：`task_CL_v0_50_memory_compare_resume\REPORT.md`。其中 unitraj → metadrive → `filelock/_strict.py:73` 在导入时执行 `os.link` 探测，被 C 的 `RuntimeGuard.audit` 以 `links are forbidden in controlled roots` 拒绝。

**已知事实**：
- 第 6 批共 24 条 recording、3,532 个场景，已全部提交。
- 批末写索引时，`production_manifest.json` 写前所需 38,604,800 B，超过绑定上限 38,092,800 B，差 512,000 B。
- 新产生一笔索引 HELD：预占 38,092,800 B，已记录 36,777,984 B。另有一笔 1 GiB 旧 HELD，不动。
- 第 2–6 批每批第 1 条 recording 的 `.runtime/tmp`，在提交之后、进程退出之前被 PyTorch 的 atexit 清理删掉了 8,192 B，所以这些 recording 整棵树的哈希与提交时不同；场景文件本身的 SHA 与提交清单一致。
- 候选新额度：
  - 索引最大预占 128 MiB（这是预占口径，不等于可用负载）；
  - recording 逻辑配额提高 25%，且初始值等于最大值。

## 2. A 步：生产闸门路径核查（只读，最先做）

v0.46 没有跑过每批的 AutoBot 抽样闸门，而闸门同样会导入 unitraj → metadrive → filelock。

1. **本地静态**：在 v1.10.3 的生产计划和代码里，找到每批 AutoBot 抽样闸门的实际入口和调用链，写清以下几点：
   - 闸门进程用哪个解释器和环境；
   - 是否安装 C 的 `RuntimeGuard` 或 `install_no_detach_boundary`，安装在导入 SDK 之前还是之后；
   - 闸门这条路径与 v0.27 时让第 2–5 批通过的闸门，代码和守卫是否相同，差异逐项列出。
2. **服务器只读检查**：对闸门所用环境和场景 writer 所用环境，分别记录以下内容：
   - `filelock` 的版本、文件路径，`_strict.py` 是否存在及其 SHA，第 73 行附近的源码；
   - `metadrive/__init__.py` 到 `pull_asset` 的导入是否成立（只读源码，不 import SDK）；
   - 两个环境是否为同一个 Python。

   另外解释：场景 writer 在 v0.46 已在 v1.10.3 守卫下完成转换，它为什么没有触发这个探测？给出源码或环境层面的证据。只给推测时，必须标注为推测。
3. **判定**：如果闸门会在链接禁令下执行这个探测，记为“**生产闸门阻塞**”并停下报告，不修补。后面的 B–D 步可以继续做，因为它们不经过闸门。

## 3. B 步：第 2–6 批历史重新绑定登记（本地 + 服务器只读）

按 C v1.10.x 设计中的历史复核接口（先读 `published_revalidation.py` 和 `CONTRACT.txt`），为第 2–6 批的每条 recording 生成登记，**不改写任何原始记录**。每条 recording 归入以下三类之一，并附证据：
1. **可由原场景哈希证明**：场景文件 SHA 与提交清单逐个一致，整棵树也一致。
2. **场景文件一致、整树不一致**：例如各批第 1 条 recording。要列出已知差异（`.runtime` 下的条目），并说明需要做的语义复核范围。
3. **缺失旧辅助文件基线**：无法从现有记录还原的部分，要明确写出来。原来的 PASS 记录保持原样，不写成“旧树从未变化”。

第 6 批直接使用 D v0.33 已核的 3,532 个场景 SHA；第 2–5 批如果还没有逐场景核验，先只读补齐，结果分块落本地。输出为 `REBINDING_REGISTRY.json`，外加一页说明。

## 4. C 步：第 6 批 index-only 真实规模隔离验收

在新的隔离根 `/mnt/disk1/thsxw/unitraj_av2_v1/isolation/cl51_idx_a1` 中，用新的测试账本和 endpoint，运行 C v1.10.3 的实际 `index_only_entry.py`：
- 以只读方式引用第 6 批 24 条已提交的生产 recording，源绑定按 B 步的登记处理；
- 新索引写入隔离根，**不写生产**，不进入 recording 转换循环；
- 索引额度采用候选新规则：最大预占 128 MiB，并且在写前按真实序列化长度预占；
- 与生产相同的解释器和环境。

逐项给出证据和结论，不要用一个总体 PASS 掩盖缺口：
1. 精确额度 = 通过；
2. 比所需少 1 个分配粒度 = 写前拒绝；
3. 超过最大值 = 预占前拒绝，且不留 HELD；
4. 存在一笔额外 HELD = 拒绝（静止检查保持不变）；
5. 旧路径 = 拒绝；
6. 索引内容的语义与键顺序和冻结名单一致（dataset_summary、dataset_mapping、scene_manifest、conversion_binding、production_manifest）；
7. 记录实际写前峰值需求、预占、提交大小。

本步自己产生的测试预占全部进入终态，残留单独列出。

如果实际入口无法在不改源绑定语义的前提下处理“场景一致、整树不一致”的 recording，就按停止规则停下报告。

## 5. D 步：预算门槛与四列余量表（只读计算）

1. 用 `budget_forecast.py` 现有的四项检查，代入新额度，覆盖第 6 批索引和第 7–20 批，每项给出数字与通过或拒绝，四项都保留拒绝效力：
   - 实时磁盘门槛：当前 free − 在途未写 − 下一任务 ≥ 4 TB；
   - 完成门槛：当前 free − 在途未写 − 全部未来 ≥ 4 TB；
   - 两项 stage cap 检查。

   当前 free 和在途预占从服务器只读获取，包括新索引 HELD、1 GiB 旧 HELD，以及各隔离测试账本中未结的承诺（例如 cl50 的两笔）。
2. 四列余量表：第 2–6 批每条 recording 和每个批索引一行，列为：实际提交、预占、最大值、写前峰值需求（有记录才填，没有记录写“无记录”）。另外标出使用率最高的前 10 行。不设新的自动阈值。

## 6. 停止条件

立即停下并报告：
- A 步判定为生产闸门阻塞（只停 A，B–D 继续）；
- 任何需要改源绑定语义、账本语义、进程生命周期或授权边界的情况；
- 任何负例没有按预期被拒；
- 任何预期之外的写入；
- 任何生产记录发生变化（每段服务器脚本开头和结尾，各对生产账本做一次只读摘要，并比对）。

停下后不要修了再跑，等审查。

## 7. E 步：交付

在 `task_CL_v0_51_recovery_prep\` 中交付：
- **`REPORT.md`**（中文）：A–D 每一项的证据与结论；改动清单（文件与 SHA，C 文件如有改动必须逐个列出理由；原则上不改 C）；残留；生产记录未变的证明；
- **`HANDOFF.json`**：机器可读的状态、哈希和阻塞项；
- **`evidence\`**：原始证据。

结论只写观测到的事实，不写“可以恢复生产”。能否恢复、恢复的审批包如何组织，由审查方和用户决定。
