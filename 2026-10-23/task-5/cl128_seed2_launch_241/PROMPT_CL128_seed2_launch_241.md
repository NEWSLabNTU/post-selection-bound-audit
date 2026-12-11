# CL128：种子 2（20261007）在 241 上正式启动（共卡，剩余显存 ≥ 16 GiB）

执行方：Claude Code（本机）。全程自动执行，不中途停下来提问；需要用户裁定的事项写进报告"待裁定"一节。
工作目录：`D:\Codex\2026-10-23\task-5\cl128_seed2_launch_241\`。本地只在这里新建文件，其他目录只读。

## 依据（开始前逐一核对 SHA，不一致就停）
- CL125 交付清单：`..\cl125_transfer_139_to_241\SHA256SUMS_CL125.txt`，SHA256 `97fc14b13daa3fffcf2fafc80f2d949ebd9377d98f45176095ec44dd9a69df5b`。按清单核对 67 项，其中包括 `formal_241\` 全部文件、`evidence\verify_241.txt`、`evidence\h5_stat_241.txt`。
- 用户裁定：
  - `..\cl125_transfer_139_to_241\RULINGS_2026-11-10_1144_seed2_launch_values.md`（`b520a59641dd2132653beb1b3cad96936aaaf0925ab17385bcdc28df40c3ecb7`）：6 项开跑值；
  - 本目录 `RULINGS_2026-11-10_1401_corun.md`（`c4ffd585faa6496d514c9d31d2de8e06866428974836569233c97165229b9df7`）：共卡启动。它取代 1144 第 3 项中的"只用 GPU1"，也取代"卡完全空闲才开训"。
- CL123 交付清单：`..\cl123_seed2_139_prep\DELIVERY_MANIFEST_CL123.sha256`（`e90002b7…bc8d`）。只读包装器 `..\cl123_seed2_139_prep\sandbox_tool\sandbox_ssh.py` 用于读取 243。

## 第 1 步：改出共卡版启动工具（本地）
1. 把 `formal_241\` 复制为本目录 `formal_241_corun\` 再改，与原件逐文件保留 diff，并写一份 `CHANGES.md`。只改下列几处：
   - **选卡（启动脚本）。**
     - 依次检查 GPU1（`00000000:04:00.0`）和 GPU0（`00000000:02:00.0`）。一张卡合格的条件是同时满足：
       - `memory.total − memory.used ≥ 16384 MiB`；
       - 卡上没有 MPS（沿用 job 现有的 mps 判定）；
       - bus id 与裁定一致。
     - 取第一张合格的卡。
     - 两张都不合格时，**不 STOP**：绑定 GPU1，照常部署并启动 job，由 job 等卡。
     - 其他 STOP 条件一律保留：目标目录已存在、空间不足、SHA 不符、verify 不是 40/40 等。
   - **等卡（`job_formal_local.py`）。**把"开训"的判定从"卡空闲"改为"绑定卡剩余显存 ≥ 16384 MiB，且不处于任何结束状态（mps、card_mismatch、query_unknown、own_process 等，保持原有含义）"。卡上有他人进程不再算等待理由。
     - 等待上限、轮询间隔沿用模板里 seed 1 的 `wait` 值（上限 86,400 s），并在报告中写出实际取值。
     - 运行中卡上出现他人时继续并披露，沿用 seed 1 的 `others_on_card_policy = continue_disclose`。
   - **payload 与 job.json 记录。**记下实际选中的卡、启动时两张卡的 `memory.used`/`memory.total`、卡上他人进程数，以及 16384 MiB 这个门槛值。
2. **测试**：照 `formal_241\tests` 改写，原有测试全部保留，另加 5 项：
   - GPU1 剩余 17 GiB 且有他人进程 → 选 GPU1，启动；
   - GPU1 剩余 10 GiB、GPU0 剩余 20 GiB → 选 GPU0；
   - 两张卡都不足 → 绑定 GPU1，job 进入等待；
   - job 等待中剩余显存升到 ≥ 16384 MiB → 开训；
   - 卡上有 MPS → 结束状态。
   另外保留"会读空 stdin 的假 ssh 能跑到结束标记"的测试，以及它的反向对照。全部通过才能继续。

## 第 2 步：seed 1 lineage 快照（243 只读）
- 先从本地 CL107 的证据（`..\cl107_formal_v3\evidence\formal\` 下的状态读取记录）中确定 seed 1（formal-s20261006-v3）**主链 RUN_LINEAGE** 文件在 243 上的路径。入口第 259 行的说明是"20261006 主链 RUN_LINEAGE 的 SHA"。本地证据中找不到确切路径就停下报告，不在 243 上搜索。
- 用 CL123 的包装器对 243 只执行一次：`nvidia-smi --query-gpu=index,memory.used --format=csv; sha256sum <路径>; stat -c '%s %Y %n' <路径>; wc -l < <路径>`。如果 `<` 被包装器拒绝，就改用 `wc -l <路径>`。**不读文件内容**（不用 cat、head、tail），不碰任何进程。
- 记录 SHA、大小、mtime、行数和读取时间。这个 SHA 就是 `first_seed_lineage_sha256`。它是开跑前那一刻的快照：seed 1 仍在运行，之后文件还会增长，这是预期内的。

## 第 3 步：生成 payload（本地）
用 `formal_241_corun\make_formal_payload_241.py`，参数如下：
- `--data-order-seed 20261007`
- `--cpu-numerics-env null`，入口 rev11
- `--gpu-bus 00000000:04:00.0,00000000:02:00.0`
- `--first-seed-lineage-sha256 <第 2 步的值>`

生成后逐项核对以下值，并列表写进报告：
- `seed` = 20261007；
- `PYTHONHASHSEED` = 20261007；
- `run_wait_s` = 1,814,400；
- `others_on_card_policy` = continue_disclose；
- 配额 4,294,967,296 B；
- /home 剩余空间下限 150 GB；
- 输出目录在 241 的 `/home/thsxw/...` 下，且路径中没有 `dev`、`val`、`validation` 段；
- 数据根 `/mnt/evo/thsxw/unitraj_av2_v1`。

任一项不符就停。

## 第 4 步：正式启动（一次）
- 用 `formal_241_corun\run_formal_241.py`，只发一次 SSH。远端第一条命令是 `nvidia-smi`。
- 报告中原文摘录：
  - 选中的卡和两张卡的状态；
  - 预检各行；
  - PID；
  - 10 秒后的进程列表；
  - job 状态（`running` 或 `waiting`）。
- 出现 STOP 就照原文报告，不重试、不改脚本再发。

## 第 5 步：状态跟踪（只读）
用 `run_formal_status_241.py`，每 30 分钟读一次，直到出现下列情况之一：
- **(a) 已开训，步记录 ≥ 500 步。**报告：
  - 前 500 步的 loss 是否全部有限；
  - 每步时间的中位数与四分位数；若有 timing 文件，分别给出等数据和计算的时间；
  - 本进程显存峰值；
  - 运行期间卡上的他人进程；
  - 【估计】按 5,515 步/epoch 换算的 100 个 epoch 总时长。
- **(b) job 一直处于等待，累计 6 小时。**报告等待记录。job 本身继续等，不要停它。
- **(c) job 结束或失败。**照原文报告。不重试，不续训，不删除任何东西。

## 边界
- 用户通用约束全部有效：先 `nvidia-smi`；不 kill 或修改他人进程，不动 `nvidia-cuda-mps-server`；不用 sudo；不往 `/home` 放大型数据（`/home` 上只有本次运行的输出目录）；只删自己创建的文件；不装驱动或 CUDA；不向已有终端输入；不读取、复用其他认证。
- seed 1 不动，对 243 只做第 2 步那一次只读命令。139 不连接。
- 241 上只写入正式运行的部署目录和输出目录（由工具决定，写进报告）。不改 evo 上的数据和环境。
- 除第 1 步列出的改动外，不改入口、job 或工具的任何其他行为。

## 交付
- `REPORT_CL128.md`，按第 1–5 步写，最后一节写待裁定事项。
- 另交：`DECISIONS.md`、`formal_241_corun\`（含 diff、`CHANGES.md`、测试）、`evidence\`、`SHA256SUMS_CL128.txt`。
