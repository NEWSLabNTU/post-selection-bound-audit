# formal_241_corun：相对 CL125 `formal_241\` 的改动（CL128）

来源：`..\..\cl125_transfer_139_to_241\formal_241\`（按 `SHA256SUMS_CL125.txt` 67/67 核对）。逐文件差异：`DIFF_formal_241_to_corun.diff`（成对比较 CL125 原件 → 本目录）。
依据：`..\RULINGS_2026-11-10_1401_corun.md`（`c4ffd585…`），取代 1144 裁定第 3 项"只用 GPU1"与"卡完全空闲才开训"。

| 文件 | 改动 | 依据 |
|---|---|---|
| `make_formal_payload_241.py`（启动脚本生成器） | **选卡**：依次检查 GPU1（`00000000:04:00.0`）、GPU0（`00000000:02:00.0`）；合格 = `memory.total − memory.used ≥ 16384 MiB` 且卡上无 MPS（沿用 job 的判定：`nvidia-smi` 进程表中该卡 Type 含 `M` 的行，或进程名含 `nvidia-cuda-mps-server`）且 bus 与裁定一致；取第一张合格的卡 | PROMPT 第 1 步"选卡" |
|  | 两张都不合格：**不 STOP**，绑定 GPU1（允许列表第一张），照常部署并启动 job，由 job 等卡（stdout 一行 `no allowed card qualifies (not a stop): bound to …`，`reason=none_qualified_bound_first_card_job_waits`） | 同上 |
|  | 两张卡都查询并记录（不再在第一张合格卡处 break），因此 GPU0 的 bus 不符在 GPU1 合格时也会 STOP（比原来严格；原来只在查到 GPU0 时才核） | "记下启动时两张卡的状态"；bus 不符 STOP 保留 |
|  | 其余 STOP（目标目录已存在、/home 空间、verify 非 40/40、H5 size/mtime、file_list SHA、冻结 manifest SHA、部署字节不符）原样保留 | "其他 STOP 条件一律保留" |
|  | payload 新增 `corun`：`min_free_mib=16384`、`bus_order`、`fallback_bus`、规则文字、裁定文件与 SHA、`start_record` 说明 | "payload 与 job.json 记录" |
|  | 启动脚本在部署后写 `job/start_gpu.txt`（选中的卡与原因、两张卡的 `used_mib/total_mib/free_mib`、计算进程数、MPS 计数、门槛值），0444；并在 stdout 打印 | 同上（运行时数值不能进 SHA 绑定的 payload/job.json，见 DECISIONS D05） |
|  | `H5_STAT` 改指向 CL125 的 `evidence\h5_stat_241.txt`，并按 CL125 清单 SHA `a70434ec…` 绑定（原写法相对本目录，复制后会找不到） | 复制位置变化的必要修正 |
|  | 核对模板 `mps_name` = `nvidia-cuda-mps-server`；10 秒后的状态段改为 `tail -c 6000 job.out` 并附 `job.err` 尾部（原为 `tail -3`；用于报告"job 状态"原文） | 报告需要 |
| `job_formal_local.py` | **等卡**：开训判定由"卡空闲"（`idle`：无进程且 used ≤ 1024 MiB）改为 `free_enough`：绑定卡 `total − used ≥ PAYLOAD['corun']['min_free_mib']`（16384）且不处于结束状态；不足为 `free_short_wait`（等待）。卡上他人进程不再是等待理由。结束状态 `query_unknown / card_mismatch / mps / compute_mode / own_process / owner_unknown` 及其判定不变 | PROMPT 第 1 步"等卡" |
|  | 运行后 `disturbed` 的第二个条件由 `state == 'occupied_wait'` 改为等价的 `processes and not stops`（旧状态名已不存在） | 保持原含义 |
|  | `job_start` 行增加 `corun` 与 `start_gpu`（读 `job/start_gpu.txt`，只显示，不参与判定）；`gpu_gate` 行增加 `min_free_mib`、`others_on_card` | 记录 |
|  | 等待上限、间隔沿用模板 `wait`：limit 86,400 s、interval 1,800 s（与 seed 1 相同）；`others_on_card_policy = continue_disclose`、`run_wait_s = 1,814,400` 不变 | 沿用 seed 1 |
| `status_241.sh` | 末尾新增只读段"steps summary"：用 241 上 evo 环境的 python（`-I -S`，只读）读前 500 行步记录（loss 是否有限）、timing 文件（等数据 `before_batch_s`、计算 `batch_s`、两者之和的四分位数）、job.out 中本进程显存采样峰值、卡上他人进程、gate 状态计数。不写任何文件 | 第 5 步(a) 报告所需（DECISIONS D07） |
| `run_formal_status_241.py` | 写死的脚本 SHA 改为新 `status_241.sh`；evidence 写到 `cl128_seed2_launch_241\evidence\status_KK\` | 同上 |
| `run_formal_241.py` | evidence 写到 `cl128_seed2_launch_241\evidence\start\`；`EXPECTED_START_SHA` 在生成正式 `start_241.sh` 后按其 SHA 写入（CL128 PROMPT 第 4 步授权启动一次） | PROMPT 第 3–4 步 |
| `tests/test_formal_241.py` | 原有测试全部保留；其中两项按新裁定改了期望：`test_gpu1_busy_falls_back…`（GPU1 剩余不足 / 有 MPS → GPU0）、`test_gpu_busy_stops`（"GPU not idle" 不再 STOP，只保留 bus 不符 STOP，另加 GPU0 bus 不符）；`test_runner` 的 evidence 位置上移一级。新增：5 项指定测试（`test_cl128_1/2/3`、`JobGateTests.test_cl128_3_short_card_waits/4/5`）、真实 CL125 h5_stat SHA 绑定、阈值边界与他人在卡、结束状态保持原含义、状态摘要脚本。假 nvidia-smi 增加 memory.total、进程表与 MPS 行 | PROMPT 第 1 步"测试" |
| `CHANGES_formal_139_to_241.md`、`CHANGES_job_formal_local.md`、`DIFF_*.diff` | 未改（CL125 的历史说明） | — |

测试结果：`..\test_results\formal_241_corun_tests_run*.txt`。
