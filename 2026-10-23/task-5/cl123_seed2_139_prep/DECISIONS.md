# CL123 DECISIONS（自动执行期间的选择记录）

格式：时间（本地 +08:00）｜问题｜可选做法｜选择｜理由｜证据

## D01 2026-11-10 09:59 ｜ W0 输入核对
- 实测：PROMPT 50583f09…（一致）；`RULINGS_2026-11-10_0946_seed1_stays.md` 23be9da9…（一致）；`sandbox_tool\sandbox_ssh.py` 08732c4b…（一致）；CL117 清单 aa431b9f…（一致），按清单核对 283 项，283/283 一致、0 缺失；其中 PROMPT 点名的 `make_payload_rev11.py` 82d8ee68…、`p_seg_241.json` cd2753b0…、`formal_template_rev11.json` 41aa785d…、`compare_seg.py` 49b88ea9…、`sandbox\diag_init.py` 76178c94…、`sandbox\seg_tool.py` 8d46b502…、`sandbox\make_sandbox_scripts.py` c19bb2c5…、`REPORT_CL117.md` ec250405…、`DECISIONS.md` 09b020e1… 均一致；`rev11\src\` 18 个文件全在清单内且一致、磁盘上无清单外文件；权威 `PAYLOAD.json` e2220753…（一致）；CL118 `expected_h5.sha256` 5c3b7347…、`status_139.sh` d09d273f…（一致）；CL119 `bench_241.sh` d7814e69…、`REPORT_CL119.md` 564cf736…（一致）；CL121 `speed_241.sh` c6d3eee1…、`REPORT_CL121.md` 6cd951c4…（一致）。
- 无 SHA 绑定的只读参考（记录实测值以便审计）：`cl99_formal\job_formal.py` de7f8d0d…、`run_formal.py` e99be98b…、`remote_formal_start.py` 7d12b0f4…、`stdin_formal.py` 91fcfb1f…、`run_formal_status.py` b86c3c3a…；`RULING_CONSISTENCY_TABLE.md` e323d3c9…；`cl110_order_review\response_01\response.md` 4a8520a5…。
- 选择：全部一致，继续。证据：`evidence\w0_inputs.json`（`tools\w0_check_inputs.py` 输出）。

## D02 2026-11-10 10:00 ｜ CL118 在本任务开始时已结束
- 事实：sandbox_log #2（CL118 `status_139.sh`，只读）：`STATUS` = `DONE`；events.log 20 个根全部 `END … rc=0`，`VERIFY end rc=0`（07:48:21），`DONE`；`verify.txt` 40/40 `OK`；无本账号 `job.sh`/`rsync` 进程。#3 另查 `job.sh|rsync|sha256sum`：none。
- 影响：W6、W8 的前提在开始时即满足，不需要等待；S1–S5 不必赶在传输结束前跑。
- 选择：按 W1→W6→W7→W8 顺序直接执行。

## D03 2026-11-10 10:01 ｜ 243 初始权重文件的路径出处
- 问题：PROMPT 要求从本地证据（T7、T8、r5w、wk_r2 的 budget_log）找路径。budget_log 的 `after_save` 行只有相对名 `initial_model_state.pt` 与 SHA `85e6b420c82a4ae1c88ed40e253510cc56c7be36882ddf0af252d1bd226211cd`。
- 做法：同一份证据的 `FILE_NAME_MAP.json` 给出该 budget_log 的绝对路径（T8：`…/runtime/task_CL98_t8/t8-full/runs/22718d6974f04161ab5854b0c6e9b535/budget_log.jsonl`），同目录的 `rows.jsonl`（`tpack_t8r2\evidence\t8_status\read_05\attempt_01\files\678ce90e578546aa_rows.jsonl` 第 4248 行 run_tree）逐文件列出 `…/initial_model_state.pt`、sha256 `85e6b420…11cd`、size 6,070,601。取 T8 这一条（证据中路径、SHA、大小三者都写明）。没有在 243 上搜索。
- 结果：243 上 `ls -la`/`stat`/`sha256sum`（#6）：6,070,601 B，mtime 2026-11-02 23:57:17，SHA = 全值；`base64 -w0` 一次（#7），本地解码 SHA 一致，存 `evidence\243_init\initial_model_state.pt`。

## D04 2026-11-10 10:09 ｜ S4、S5 不能经 rev11 入口运行（入口自身拒绝）
- 事实：rev11 `entry_config.check_seed`（第 402–408 行）：种子属于 LOCKED_SEEDS 且不是 20261006 时，`first_seed_lineage_sha256` 不得为 null；而在 `run_phase = server_test` 下该字段属 `STAGE_F_ONLY`，必须保持 pending、值被写成 None（第 463–468 行）。所以 server_test 的任何配置都不能用种子 20261007。本地预检（`tools\precheck_configs_local.py`）与 139 实测（sandbox_log #19，`seg_tool.py config`，rev11 原样）都得到 `ConfigRefused: seed 20261007 needs first_seed_lineage_sha256: 20261006 goes first (1859 line 45)`，退出码 1，没有写出配置文件。
- 可选：(a) 放弃 S4、S5，W8 的"种子 2 顺序"改用 `numpy.random.RandomState(20261007).permutation`（PROMPT W8 的退路）；(b) 改 rev11 或改 run_phase 绕过（违反"rev11 原样"、W7"run_phase 用 server_test"，不允许）；(c) 不训练，只用一个诊断脚本按 run_inner 的顺序调用 rev11 自己的函数（`seed_all` → 建模型 → `build_data` → `build_loader` 的批下标），得到 S4/S5 本会生成的 manifest 与每批下标；初始权重用 `diag_init_v2.py` 读种子 20261007 的 payload 单独算。并先用 S1 的 payload 跑同一诊断，核对它与 S1 真实入口运行的 manifest 逐字节相同，证明诊断忠实。
- 选择：(c)，同时计算 (a) 的置换并报告两者是否相同。理由：不改入口、不训练种子 2、不出沙盒、可逆；W8 需要的"种子 2 顺序"取自入口自己的数据构建代码而非重写；诊断忠实性有实测核对。S4/S5 的步记录（loss）无法得到，如实报告。
- 对正式运行的含义（只写事实）：种子 2 的正式运行必须走 formal 分支，并填 `first_seed_lineage_sha256`（"20261006 主链 RUN_LINEAGE 的 SHA"，entry_config 第 259 行）。seed 1 仍在 243 上运行，其 RUN_LINEAGE 仍在增长；该值取自何时的文件需要用户裁定（见报告第 7 节）。

## D05 2026-11-10 10:13 ｜ W5 结果与 S1 的 CPU 数值环境
- 事实（sandbox_log #20）：139 上 `entry`、`nocuda`、`nocuda_avx512`、`nocuda_avx2`、`nocuda_mklcompat`、`nocuda_avx2_mklcompat` 六种都得 `85e6b420…`（= 243），参数字节 SHA `0358c2e7…`；`nocuda_default` 得 `a0752038…`。243 文件在 139 上 `torch.load` 后参数字节 SHA 也是 `0358c2e7…`。没有任何设置得到 241 的 `d19ee90c…`。
- 问题：W7 S1 要用"得到 85e6b420 的设置"，有六种都满足。
- 选择：S1、S3 不设任何 CPU 数值变量（`none`）。理由：243 上 seed 1 本身就没设这些变量；不设是"不改动数值环境"的最小做法；六种结果相同，无需更多选择。
- S2：W5 中没有设置得到 `d19ee90c…`，按 W7 不跑 S2（`payloads\p_s2_139.json` 已生成但未使用、未运行）。

## D06 2026-11-10 10:10 ｜ 沙盒路径与部署布局
- 问题：CL117 因沙盒名含 `dev` 而用相对路径（CL117 D03）。139 沙盒 `/mnt/wd/thsxw/cl123_sbx` 切分后为 mnt/wd/thsxw/cl123/sbx，不含 dev/val/validation。
- 选择：`output_dir`、`write_domain` 用绝对路径；rev11 只部署一份（`code_rev11/`，W4 原文），S1–S5 共用同一 `frozen/`，每次运行用各自的 payload 与新的 `runtime/<run>/` 目录。理由：不需要 CL117 D03 的变通；每次运行仍是新目录、新 run 身份（W7）。
- `make_payload_139.py` 相对 `make_payload_rev11.py` 的改动见 `DIFF_make_payload_rev11_to_139.diff`。

## D07 2026-11-10 10:14–10:27（服务器时钟）｜ S1、S3 的执行与 S2 不跑
- S1（#21 启动，PID 3362058）：rev11 原样，`run_phase` server_test，根 0001，batch 128，4 worker，123 步，本地预算；启动命令显式 `-u ATEN_CPU_CAPABILITY -u MKL_CBWR`，子进程环境核对无这两个名字（#21 输出）。退出码 0，`finished`，`LOCAL_SETTLED`。
- S3（#34 启动，PID 3524271）：同配置、新目录、新 run 身份。退出码 0。
- 比对（`compare\`，用 CL117 `compare_seg.py` 原样）：S1 对 243 seed 1 前 123 步逐字节一致；S3 对 S1 前 123 步逐字节一致（整文件 SHA 也相同）。S1 对 241 a01：第 1 步起 loss_hex 不同（初始权重不同，见 W5）。
- S2：W5 中没有任何 139 设置得到 `d19ee90c…`，按 W7 不跑。

## D08 2026-11-10 10:30（服务器时钟）｜ S4/S5 的替代诊断（D04 的执行）
- `order_diag.py`（#61）：按 run_inner 的顺序调用 rev11 自己的 `seed_all`、建模型、`build_data`、`build_loader`，不初始化 CUDA、不前向、不训练。
- 忠实性核对：用 S1 的 payload 得到的 manifest（1c2aa9eb…）与 S1 真实入口运行的 manifest 逐字节相同；shuffle 前后 numpy 状态与 S1 的 run_events 相同。
- 种子 2 初始权重：`diag_init_v2.py` 读 S4 payload（种子 20261007），`entry` 与 `nocuda` 都得 `af7e8bbc…`（#20）。S4 与 S5 的初始权重相同（入口先建模型、后在 `build_data` 前按 data_order_seed 重播 numpy，rev11 train_entry 第 695–700、548–551 行）。

## D09 2026-11-10 10:31–10:38（服务器时钟）｜ B1 在高负载下执行
- 前提（W6 通过、CL118 已结束、无 CL118 进程）满足，按 W8 执行 B1（#73）。测试前 `/proc/pressure/io` some avg10 = 99.99、full avg10 = 93.22，`loadavg` 518.60（他人大量 rustc 与 D 状态进程，见 `evidence\b1_bench_stdout.txt`）。
- 可选：(a) 等负载降下来再测；(b) 照测并如实标注。选择 (b)：W8 没有给负载阈值；139 的实际可用速度本来就包含他人负载；结果标注"测于高负载"。每种模式前 fincore 为 0 页（RESULT_JSON 中 `fincore_pages_before` 全为 0）。
- 附带事实：0.h5 的物理顺序（按每组最小数据集偏移排序）与 seed 1 的 manifest 顺序有 15,699 / 15,772 个位置相同，不是完全相同。

## D10 2026-11-10 10:43（服务器时钟）起 ｜ B2 等卡
- #77：B2 脚本启动时 GPU0 被他人进程 `VLLM::EngineCore`（PID 3588573）占用 4,124 MiB，四次运行全部按"只用空闲卡"跳过（`evidence\b2_speed_attempt1_stdout.txt`）；沙盒中留下 `speed_01/`（只有 `speed_139.py`）。
- 选择：按第三节"没有空闲卡就先做其他工作，每 10 分钟查一次；累计等待超过 4 小时就放弃剩余的 GPU 步骤"。用只读的 `w8_gpucheck.sh` 查卡；卡空闲后用新目录 `speed_02/` 重跑（`w8_speed_02.sh`）。

## D11 2026-11-10 10:47 ｜ rev12 启动器如何对待缺失或 pending 的 `cpu_numerics_env`
- 事实：第一次全套测试中，启动器用 `field()` 读该字段，pending 即拒绝（退出码 8），使 imports-only（T1）配置全部被拒——这些配置按 rev11 只填 `IMPORTS_ONLY_FIELDS`，与 rev11 行为不同（10 项失败）。
- 可选：(a) 把字段加入 `IMPORTS_ONLY_FIELDS`（改变 T1 的字段集合，超出"只加一个字段"）；(b) 启动器只在字段有值时作用，缺失/pending 由入口自己在任何重型导入前拒绝（`required field missing` / `field still pending a decision`，退出码 2）。
- 选择：(b)。理由：null 与 rev11 逐字相同；"字段缺失时拒绝"仍由入口保证（测试 `test_cpu_numerics_missing_refused`）；T1 停止点不涉及数值。

## D12 2026-11-10 10:55 ｜ rev12 中 `default` 的能力名
- 事实：本地 torch 2.8.0+cpu 在 `ATEN_CPU_CAPABILITY=default` 下 `get_cpu_capability()` 返回 `NO AVX`；139 的 torch 2.11.0+cu128 返回 `DEFAULT`（#20）。
- 选择：按 W9 原文保持 `default→DEFAULT`，不加别名；测试按进程实际报告分支断言（2.11 通过、旧版拒绝）。目标机是 2.11，不受影响。

## D13 2026-11-10 10:50 ｜ 正式工具的输入与命名
- 第四个必需输入：rev11/rev12 的 formal 分支对种子 20261007 要求 `first_seed_lineage_sha256`（D04）。`make_formal_payload_139.py` 把它与三项裁定一样设为必填，缺失即拒绝；工具不代填任何值（测试用值 `abab…` 只在测试中）。
- 入口版本：`cpu_numerics_env` 为 null 时默认 rev11（已在 139 沙盒运行），为映射时必须 rev12；可用 `--entry-revision rev12` 指定。
- 目标目录（提议）：部署 `/mnt/wd/thsxw/unitraj_av2_v1/code/task_CL123_formal_s20261007`，写域 `/mnt/wd/thsxw/unitraj_av2_v1/runtime/task_CL123_formal_s20261007`，run 身份 `formal-s20261007-v1`；切分后无 dev/val/validation 段。
- 配额 4,294,967,296 B（= seed 1 预占）；下限 150,000,000,000 B（= CL118 在同一 /mnt/wd 的下限）。`PYTHONHASHSEED` 取 `20261007`（照 seed 1 的"等于种子"惯例，报告第 7 节列为可裁定项）。`run_wait_s`、`others_on_card_policy` 等决定项沿用 seed 1 的值（报告第 7 节列出）。
- 冻结文件：`frozen_roots.json` 本地生成（同一生成函数在 243 路径下逐字节复现 CL107 的 8eeb9cdb…，测试断言）；`frozen_h_manifest.jsonl` 在 139 上从 CL118 拷来的 CL107 部署复制，SHA 写死为 CL107 job.json 的 b7f960c4…。
- 启动脚本里 `sha256sum` 输出统一成"两个空格"格式（Git Bash 的 coreutils 默认输出 `hash *name`），对 Linux 无影响。

## D14 2026-11-10 10:39 ｜ 取回 241 与 139 的初始权重文件做元素级比较
- 241：第三节允许对 `diag/init_01/{…}/initial_model_state.pt` 用 `cat`；用一次 `cat`（#74）取回 `nocuda/initial_model_state.pt`，本地 SHA = d19ee90c…（输出未显示在终端，只从包装器日志取字节）。139：`nocuda_default` 文件经 `fetch_139.py`（#75–#76）。
- 用途：只读量化 243/241/139-default 之间的元素级差异（`evidence\tensor_diff.json`）。

## D15 ｜ 时钟
- 139 服务器时钟比本机慢约 6.5 分钟（例：本机 11:01:21 时 #81 的 `date -Is` 为 10:58:41）。DECISIONS 中注明"服务器时钟"的时间取自服务器输出，其余为本机时间。

## D16 本机 11:3x ｜ 用户决定：种子 2 改到 241，放弃 B2
- 用户原话要点：种子 2 改到 241（NVMe）上跑，B2 不再需要；停止 B2 等卡循环（只停自己启动的监控进程），报告中记为"因主机改为 241，用户决定放弃"；读取 139 最终状态、补完报告、生成交付清单；不再对任何服务器做其他操作。
- 执行：停止后台任务 `bjdejkgnl`（`tools\wait_gpu_loop.sh`）；发现两个残留的本机 bash 进程（PID 27600、73148，均为该脚本、本会话启动）随后已不存在（`taskkill` 报告 not found，进程表中再无 `wait_gpu`/`w8_gpucheck`）。循环在此前做了两次查卡：#84（11:16，仍被占用）、#85（11:26，连接超时 rc 255，按 D10 计划等下一个 10 分钟周期，没有立即重试）。之后只发了一次 139 最终只读读取（#88，`scripts_139\final.sh`）。
- 补充说明（D10 的偏离）：#79–#83 是手动查卡，间隔约 1.5–9.5 分钟，短于"每 10 分钟查一次"；都是只读的 nvidia-smi/loadavg 查询。
- 未使用：`scripts_139\w8_speed_02.sh`（已生成，从未发送）。139 沙盒中 `speed_01/` 只有 `speed_139.py`。

## D17 ｜ sandbox_log #86、#87 不是本执行者发出的
- 事实：#86（11:29，rc 255）、#87（11:31，rc 0）是对 10.4.42.241 的只读命令（nvidia-smi、lsblk、df、du、ls），超出第三节 241 的命令清单；本执行者没有发出这两条。报告末节"241 空间与 GPU 现状"（报告文件在本执行者之外被追加）写明它们是按用户补充授权执行的，证据副本在 `evidence\241_space\`。
- 处理：只记录、引用其输出（主机改为 241 后的空间与 GPU 事实），不改动该节，不据此做任何服务器操作。
