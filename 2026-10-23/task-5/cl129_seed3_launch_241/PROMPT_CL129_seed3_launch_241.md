# CL129：种子 3（20261008）在 241 GPU0 上正式启动（共卡，剩余显存 ≥ 16 GiB）

执行方：Claude Code（本机）。全程自动执行，不中途停下来提问；需要用户裁定的事项写进报告"待裁定"一节。
工作目录：`D:\Codex\2026-10-23\task-5\cl129_seed3_launch_241\`。本地只在这里新建文件，其他目录只读。

## 依据（开始前核对 SHA，不一致就停）
- CL128 交付清单：`..\cl128_seed2_launch_241\SHA256SUMS_CL128.txt`，SHA256 `bf5eeb3b1b5a9ee6285ffb1d0024ccac76fc41baa0c386a5a905f9d5d4b46e81`。按清单核对全部条目，其中包括 `formal_241_corun\`。
- 用户裁定：
  - `..\cl125_transfer_139_to_241\RULINGS_2026-11-10_1144_seed2_launch_values.md`（`b520a596…`）
  - `..\cl128_seed2_launch_241\RULINGS_2026-11-10_1401_corun.md`（`c4ffd585…`）
  - 本目录 `RULINGS_2026-11-10_1532_seed1_stays_seed3.md`（`3389ca5f2fcf2b35be6d04c75fd1b79c0ffc5be3a01dedc3a887162c31dec545`）
- CL125 的数据校验记录（`verify_241.txt`、`h5_stat_241.txt`），沿用 CL128 的用法。

## 第 1 步：改出种子 3 版工具（本地）
1. 把 `..\cl128_seed2_launch_241\formal_241_corun\` 复制为本目录 `formal_241_seed3\` 再改，与原件保留 diff，并写 `CHANGES.md`。只改以下几处：
   - **种子与运行名**：`SEED = 20261008`，`RUN_ID = 'formal-s20261008-v1'`。
   - **目录名**：部署目录和写域目录改为 `/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008` 与 `/home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008`；同步修改说明文字。
   - **数据顺序**：命令行允许 `--data-order-seed 20261008`。
   - **选卡**：只允许 GPU0（`00000000:02:00.0`）。GPU1 正在跑种子 2，不得选用；即使 GPU1 剩余显存够，也不能选。GPU0 剩余显存 ≥ 16384 MiB 且没有 MPS 时开训；不足就绑定 GPU0，交给 job 等待，等待条件与上限沿用 CL128（上限 86,400 s）。
   - **job 对"本账号进程"的判定**：GPU0 上只要出现本账号的进程，就按原有规则处理，不得放宽。核对一下：GPU1 上正在跑的种子 2，不会让绑定在 GPU0 的 job 进入结束状态。job 只看绑定的那张卡，代码里要确认是这样；如果不是，就停下报告，不要自己改逻辑。
2. **测试**：照 CL128 的测试改写，原有测试全部保留，另加 3 项：
   - GPU1 有本账号进程、GPU0 剩余 20 GiB → 选 GPU0，启动；
   - GPU0 剩余 10 GiB → 绑定 GPU0 等待，即使 GPU1 剩余足够也不改选；
   - 种子、运行名和目录名都对应 20261008，`data_order_seed` 为 20261008。
   另外保留读空 stdin 的测试和它的反向对照。全部通过才能继续。

## 第 2 步：seed 1 lineage 新快照（243 只读）
做法与 CL128 第 2 步完全相同：路径沿用 CL128 报告里确定的那一个；对 243 只执行一次只读命令（`nvidia-smi` 查询、`sha256sum`、`stat`、`wc -l`），不读文件内容。记录 SHA、大小、mtime、行数，并与 CL128 的快照（`2f8657ae…`，28 行）对比，说明增加了几行。这次取到的 SHA 作为种子 3 的 `first_seed_lineage_sha256`。

## 第 3 步：生成 payload（本地）
参数：
- `--data-order-seed 20261008`
- `--cpu-numerics-env null`，入口 rev11
- `--gpu-bus 00000000:02:00.0`
- `--first-seed-lineage-sha256 <第 2 步的值>`

生成后逐项核对以下值，列表写进报告，任一项不符就停：
- `seed` = 20261008；
- `PYTHONHASHSEED` = 20261008；
- `data_order_seed` = 20261008；
- `run_wait_s` = 1,814,400；
- `others_on_card_policy` = continue_disclose；
- 配额 4,294,967,296 B；
- /home 剩余空间下限 150 GB；
- 输出目录在 `/home/thsxw/unitraj_formal/` 下，路径中没有 `dev`、`val`、`validation` 段，且与种子 2 的目录不同；
- 数据根 `/mnt/evo/thsxw/unitraj_av2_v1`。

## 第 4 步：正式启动（一次）
- 用 `formal_241_seed3\run_formal_241.py`，只发一次 SSH，远端第一条命令是 `nvidia-smi`。
- 报告中原文摘录：两张卡的状态、预检各行、PID、10 秒后的进程列表、job 状态（running 或 waiting）。
- 确认种子 2 的进程（job PID 1466080）在启动前后都还在运行，只看 `ps`，不碰它。
- 出现 STOP 就照原文报告，不重试。

## 第 5 步：状态跟踪（只读）
与 CL128 第 5 步相同，每 30 分钟读一次，直到出现下列情况之一：
- **(a) 已开训，步记录 ≥ 500 步**：报告前 500 步 loss 是否全部有限、每步时间（等数据和计算分开给出）、显存峰值、卡上的他人进程、100 个 epoch 总时长的【估计】；
- **(b) 等待累计 6 小时**：报告等待记录，job 继续等；
- **(c) job 结束或失败**：照原文报告，不重试，不续训。

每次读取时，顺带只读记下种子 2 是否仍在运行，以及它的最新步数。

## 边界
- 用户通用约束全部有效。seed 1 不动，对 243 只做第 2 步那一次只读命令。种子 2 不动。不连接 139。
- 241 上只写入种子 3 的部署目录和输出目录。不改 evo 上的数据和环境。
- 除第 1 步列出的改动外，不改入口、job 或工具的其他行为。只读包装器的用法照 CL128（在本目录用逐字节相同的副本）。

## 交付
- `REPORT_CL129.md`，按第 1–5 步写，最后一节写待裁定事项。
- 另交：`DECISIONS.md`、`formal_241_seed3\`（含 diff、`CHANGES.md`、测试）、`evidence\`、`SHA256SUMS_CL129.txt`。
