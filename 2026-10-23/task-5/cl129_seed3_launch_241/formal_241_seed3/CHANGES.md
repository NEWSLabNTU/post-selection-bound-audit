# formal_241_seed3：相对 CL128 `formal_241_corun\` 的改动（CL129）

来源：`..\..\cl128_seed2_launch_241\formal_241_corun\`（按 `SHA256SUMS_CL128.txt` 46/46 核对）。没有复制 `out\formal-s20261007-v1\`，那是种子 2 的生成物（D03）。
CL128 的 `CHANGES.md` 原样保留，改名为 `CHANGES_corun_CL128.md`。CL125/CL128 的其他说明和 diff 文件逐字节未改。
逐文件差异见 `DIFF_corun_to_seed3.diff`，由 CL128 原件对比本目录生成。
依据：`..\RULINGS_2026-11-10_1532_seed1_stays_seed3.md`（`3389ca5f…`），并沿用 1144 裁定（`b520a596…`）和 1401 裁定（`c4ffd585…`）。

| 文件 | 改动 | 依据（PROMPT_CL129 第 1 步） |
|---|---|---|
| `make_formal_payload_241.py` | `SEED = 20261008`，`RUN_ID = 'formal-s20261008-v1'` | 种子与运行名 |
|  | `DDIR = /home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008`，`WD = /home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008`；docstring、argparse 说明和启动脚本头注释同步修改 | 目录名 |
|  | `--data-order-seed` 允许的值由 {20261006, 20261007} 改为 {20261006, 20261008}，即 seed 1 的顺序或本种子自己的顺序，结构与原来相同（D04） | 数据顺序 |
|  | 新增 `SEED3_ALLOWED_BUSES = ('00000000:02:00.0',)`：`--gpu-bus` 只能是 GPU0，其他写法（GPU1、GPU1,GPU0、重复）一律 REFUSED。因此启动脚本只检查 GPU0：剩余 ≥ 16384 MiB 且没有 MPS 时开训；否则绑定 GPU0，交给 job 等待。GPU1 不会成为候选，也不再查它的 bus（D05） | 选卡 |
|  | 启动脚本新增两行只读 `ps -o pid,etime,stat,cmd -p 1466080`：一行在所有检查之前（`=== seed 2 before`），一行在启动 10 秒之后（`=== seed 2 after`）。不发送信号，也不做其他操作 | 第 4 步"确认种子 2 的进程在启动前后都还在运行，只看 ps"（D06） |
| `job_formal_local.py` | **未改**。核对结果：`card_check` 只取 `index == gpu_target.index` 的那张卡；计算进程只统计 `uuid == 绑定卡 uuid` 的，表格行只统计 `gpu == 绑定卡 index` 的；`own_process` 只在这些进程中判定，其他已知卡上的进程不计。`Sampler` 也只看绑定卡的 uuid。所以 GPU1 上的种子 2 不会让绑定在 GPU0 的 job 进入结束状态。GPU0 上出现本账号进程时仍按原规则结束，没有放宽（测试 `JobGateGpu0Tests`） | job 判定的核对 |
| `run_formal_241.py` | `SCRIPT` 改为 `out/formal-s20261008-v1/start_241.sh`；`EXPECTED_START_SHA` 先置为 None，生成并核对 payload 后按 PROMPT_CL129 第 4 步写入；提示文字改为 seed 3 | 同上 |
| `run_formal_status_241.py` | 写死的 `status_241.sh` SHA 更新；docstring 更新 | 同上 |
| `status_241.sh` | 路径改为种子 3。末尾新增只读段 "seed 2"：`ps -p 1466080`、本账号下种子 2 的 job/entry 进程、种子 2 步记录的行数和最后一行（截断到 300 字符）、`terminal.json` 是否存在。不写入，不发信号 | 第 5 步"顺带只读记下种子 2 是否仍在运行，以及它的最新步数"（D07） |
| `tests/test_formal_241.py` | CL128 的测试全部保留，并改写为 GPU0 版：原来选或绑定 GPU1 的测试，改为选或绑定 GPU0，并断言 GPU1 不会被选。改名的测试有 4 个：`…_on_gpu1` → `…_on_gpu0`、`test_gpu1_busy_falls_back_to_gpu0…` → `test_gpu0_busy_binds_gpu0…_never_gpu1`、`test_cl128_1_gpu1_…` → `test_cl128_1_gpu0_…`、`test_cl128_3_…binds_gpu1…` → `…binds_gpu0…`。`test_gpu_busy_stops` 改为：GPU0 的 bus 不符时 STOP；GPU1 的 bus 不符不再由启动脚本检查。`test_runner` 在测试内部把 SHA 置为 None 后断言会拒绝，最后断言 SHA 为 None 或等于真实 `start_241.sh` 的 SHA。假 nvidia-smi 增加 GPU0 的 MPS 和他人进程行。<br>**新增**：<br>`test_cl129_1_gpu1_own_process_gpu0_20gib_picks_gpu0_and_starts`；<br>`JobGateGpu0Tests.test_cl129_1_own_process_on_gpu1_does_not_stop_a_gpu0_job`；<br>`test_cl129_2_gpu0_10gib_binds_gpu0_to_wait_even_with_gpu1_free`；<br>`JobGateGpu0Tests.test_cl129_2_job_bound_to_gpu0_waits_when_gpu0_is_short`；<br>`test_cl129_3_seed_run_id_directories_and_data_order_seed`；<br>`JobGateGpu0Tests.test_cl129_own_process_on_gpu0_still_ends_as_before`；<br>`test_cl129_seed2_ps_before_and_after`；<br>状态脚本的路径和种子 2 段只读断言。<br>"读空 stdin 的假 ssh 能跑到 `=== end`"测试（`test_reaches_the_end…`）及其反向对照（`test_control_a_child_reading_the_stream_loses_the_tail`）都保留 | 测试 |

`exp_name` 仍由 `'cl125-formal-s%d-v1' % SEED` 生成，结果为 `cl125-formal-s20261008-v1`，按"只改列出的几处"没有改（D08）。

测试结果：`..\test_results\formal_241_seed3_tests_run*.txt`。
