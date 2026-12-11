# CL v0.99 正式训练入口适配与作业工具：本地开发报告

- 提示：`PROMPT_CL_v0_99_FORMAL_local_DRAFT.md`，SHA-256 已核为 789a5e25a9f51d40c56eba8d56749db738132e813be437d234e0ed423eae22e9，一致。
- 范围：只做本地。没有连接服务器，没有部署，没有放置停止文件，没有改账本。正式运行、停止请求、恢复、账本变更都未批准。
- 交付目录：`cl98_server_test_d0_tools/cl99_formal/`。

## 1. 需要你裁定的点（我没有猜）

1. **正式运行记在哪个账本阶段。** 按体积，现有 `autobot_training`（16 GiB）放得下：主分支约 2.62 GiB，T8 之后余量约 13.87 GiB（BUDGET_FORMAL_v1.md）。但 13:38 第 1 点把 16 GiB 定为**测试阶段**额度。正式运行能否沿用，是已裁定语义的改变，需要你定。rev10 的做法不预设答案：formal 分支把账本阶段额度核到 `formal_stage_cap_bytes`，阶段名固定 `autobot_training`（rev9 的设计就不能指定其他阶段）。沿用则填 17,179,869,184，无需账本变更；改额度属账本变更，单列待批；另设阶段名还需改代码。
2. **「运行中出现他人进程时是否继续」的「不继续」无法实现为真正停止训练。** 作业工具不发信号、不写停止请求（停止请求是另批的服务器写入）。所以同一个绑定参数的两种取值都不中断训练：`continue_disclose` 结束为 completed_*，附受影响 epoch 的计时披露（审查方建议）；`mark_disturbed` 结束为 stopped_disturbed，读数标未知（T8 的做法）。若你所说的「不继续」是要停掉训练，只能走另批的停止请求。参数默认值留空，未写则工具拒绝生成 stdin。
3. **配置差异多于提示的预期。** 提示预期只有 run_phase、max_epochs、F 字段、workers、身份与路径类字段。实际（`CONFIG_DIFF_T8_TO_FORMAL.json`，由两边工具的真实规则生成）还有：`budget_reservation_bytes`（2 GiB → 候选 4 GiB）、`budget_log_reserve_bytes`（320 MiB → 候选 1,280 MiB，100 epoch 日志约 991 MB，不改会在中途停）、`exp_name`、`coverage_declared`（只属 segment，formal 中保持 pending）、`gpu_allocator_limit_mib`（待 F10 正式值）、`entry_code_sha256`（rev10 字节）。`max_epochs` 两边都是 100；T8 的「1 epoch」来自 `segment.max_epochs`，formal 不用 segment。预算两项是候选，由正式申请写定。
4. **数据路径与 T8 的关系。** T8 走 segment 流程，读 0…N−1 的恒等子集；formal 走 rev9 原有的 train 流程，直接读数据集，不新增子集机制。shuffle 关闭时两者样本、顺序、批次相同，采样器记录字段相同（测试 `test_formal_train_flow_matches_the_t8_segment_path`）。formal 因此不写 `initial_model_state.pt`（rev9 只在 segment 写），T8 的 6,070,601 B 不计入正式预算。若你要求字面上「同一条代码路径」，需要改变这一点。
5. **F8③ 只记录。** 作业把 `memory_constraint_f8_3` 的写定值记入载荷，不施加任何内存限制；要硬限须另行开发与批准。
6. **T8 的 CPU 读回步骤不在正式作业里。** 提示未要求；若要在正式运行后做一次读回，另列。

## 2. 入口 rev10（逐项登记见 REV10_CHANGES_FROM_REV9.md，差异见 DIFF_rev9_to_rev10.diff）

- 改动的源文件：`entry_config.py`、`entry_checkpoint.py`、`entry_ledger.py`、`train_entry.py`；新增 `entry_stop.py`。其余源文件与 rev9 字节相同；checkpoint 格式未改（F8②）。
- formal 只在配置绑定正式运行申请（路径＋SHA）时开放；未绑定则完全按 rev9 路径拒绝（同一句、exit 3）。server_test 分支解析出的值与 `binding_config_sha256` 与 rev9 相同（有对照测试）。
- formal 必须填齐全部 F 字段；`preregistered_recovery_reasons` 逐字为 F7 三类（09:40 原文）。
- 终态三分：finished（exit 0，100 epoch）、controlled_stopped（exit 12，有效请求、完整 epoch 边界、照常结算）、其余提前返回为失败（exit 11，走 HOLD）。`run_end_record.json` 记实际完成 epoch 与最后一个完整 checkpoint，并写明 COMMITTED 是账本结算、不是训练完成。
- 受控停止：只在保存、SHA 回读、lineage 行及其记账全部完成之后读取请求；不新增批内停止、信号或守护进程；入口对控制路径只读、不清理；启动时已有请求即拒绝启动；报告与记录写「有计划的提前中断」，不授予恢复。
- 由此带来的一条硬约束：**每次运行必须有自己的控制路径**。父运行的请求文件留在原处，恢复若复用同一路径会在启动时被拒（有测试）。

## 3. 作业与状态工具（沿用 T8 等卡脱离模式）

- `job_formal.py`（由 `job_t8.py` 改出）：只走空闲卡路径 A；启动前 `nvidia-smi`；不发信号、不清理、不处置他人进程；状态不明不第二次启动（部署目录与作业文件排他）。启动前核写定的决定、控制路径为空、恢复时核父运行（F8②：父配置、父运行记录、checkpoint、lineage 按 SHA 绑定到已登记父运行；`entry_code_sha256` 相同；缺失或不同即停）。运行后按终态流式核对 100 epoch 的步、曝光、身份、事件、lineage 链、预算与结束记录；他人进程逐次记录并按计时窗口归到 epoch。
- `remote_formal_start.py`（由 T8 启动脚本改出，3 处）：不再生成段索引表；部署正式申请；建空的 control 目录。
- `run_formal.py`：`DECISIONS` 六项全部 PENDING，未写定前在第 2 步拒绝，没有可批的 stdin。
- `run_formal_status.py`：远端为 T7/T8 的 `remote_t7_status.py` 原字节；每次读取另批；记录名增 `run_end_record.json`。100 epoch 的曝光表（约 0.5 GB）超过读取上限，只回元数据。

## 4. 测试与变异测试

| 测试 | 结果 | 记录 |
|---|---|---|
| rev9 原目录基线（未改） | 612 项 OK，跳过 6 | test_results/baseline_rev9_original.txt |
| rev10 全套（含 rev9 全部测试） | 642 项 OK，跳过 12 | test_results/rev10_full_suite.txt |
| 之后新增／收紧的 test_formal_stop | 31 项 OK，跳过 2（符号链接、Linux 多 worker 全路由） | 本地重跑 |
| test_job_formal（真入口经启动器＋回环账本，100 epoch 完成、外部请求停止、F8② 父核验） | 9 项 OK | 本地重跑 |
| test_remote_formal（WSL 私有 tmpfs，真启动／作业／状态脚本） | 110 项检查，0 失败 | test_results/remote_fixture_tests.json |
| 变异测试 | 50 个全部应用；首轮捕获 48。2 个存活均为测试缺口：①入口在测试模式下对正式申请的读取无测试——补 `test_formal_application_row_mismatch_refused_before_the_root`；②运行等待时限与等卡时限在测试中不可区分——收紧该测试。两者重跑均捕获，补后 50/50 | test_results/mutation_formal.json、mutation_formal_rerun*.json |

ruling 要求的四项针对性测试：没有请求正常完成（`test_no_request_finishes_at_the_target`）；有效请求停在完整 epoch 边界（`test_effective_request_stops_at_a_complete_epoch_boundary`、`..._mid_epoch_...`，并断言读取发生在该 epoch 的 lineage 行与记账之后）；旧／错身份请求不生效（`test_wrong_identity_requests_do_not_take_effect` 八种、`test_request_present_at_start_refuses_the_start`）；无请求提前结束不误报完成（`test_early_return_without_a_request_is_a_failure`、账本上 HELD）。

## 5. 预算与「是否需要账本变更」

见 BUDGET_FORMAL_v1.md：主分支 100 epoch 约 2,813,850,000 B（约 2.62 GiB），其中 checkpoint 1,822,845,500 B、每 epoch 日志 847,954,900 B、一次性约 142.9 MB；失败残留按整笔预占 HELD 计；每个获批恢复分支约加 143 MB 一次性部分。结论：按体积不需要账本变更；按语义须先裁定第 1 节第 1 点。

## 6. 本地无法验证的项

1. 真实 Lightning 2.6.6 上 `trainer.should_stop` 在 `on_train_epoch_end` 设置后的行为：只核了同 SHA 本地副本 `fit_loop.py` 的源码读法，测试用的是替身 Trainer。
2. 真实 GPU、真实 20 根、705,832 样本、100 epoch 的时长、显存与磁盘实际增长。
3. `load_num_workers` > 0 在真实路由上的运行：本机是 Windows，spawn 子进程会执行路由刻意不执行的 `unitraj.datasets` 初始化文件；只验证了入口加载器在真 torch 多进程上与 0 worker 同序，完整路由的多 worker 测试在 Linux 上才能跑（已写好，本机跳过）。workers > 0 时 DataLoader worker 的 RNG 恢复不在 F8① 已验证范围内。
4. 服务器上停止请求文件的实际写入方式（原子性、权限、所有者）与入口读取的配合；本地只测了文件形式与竞态下的 inode 复核。
5. 账本阶段今天的实际余量（本报告用的是 T8 作业的读数）。
6. 状态读取与作业在服务器上跨 SSH 结束后的存活（与 T7/T8 相同的限制）。

## 7. 交付清单

- `rev10/`（src、tests、模板）；`job_formal.py`、`remote_formal_start.py`、`run_formal.py`、`run_formal_status.py`、`set_stdin_sha.py`、`make_final_sha.py`、`make_config_diff.py`
- `REV10_CHANGES_FROM_REV9.md`、`DIFF_rev9_to_rev10.diff`、`CONFIG_DIFF_T8_TO_FORMAL.json`、`BUDGET_FORMAL_v1.md`、`FORMAL_RUN_APPLICATION_DRAFT.md`、`READ_WRITE_LIST_FORMAL.md`、`FINAL_SHA_FORMAL.txt`、`DELIVERY_MANIFEST_FORMAL.sha256`
- `tests/`（test_job_formal.py、test_remote_formal.py、mutation_check_formal.py、run_wsl.sh）；`test_results/`

交付后停止，不连接服务器。

## 8. 修正轮：RULINGS_2026-11-03_1758（SHA 90d61588…d46d，已核）

1. **结束后查卡（`job_formal.py` `card_check`）。** 新增 `run_pid` 参数：运行结束后只把本运行进程树（入口 PID 即其会话号，DataLoader worker 在同一会话）的残留判为 own_process → stopped_card；同账号其他进程标 `same_account_other`、他人进程标 `other_account`，按 `others_on_card_policy` 处理，`continue_disclose` 下照常完成并披露。会话读不出时按本运行残留处理（较严）。启动前规则不变：同账号任何进程都阻止启动（启动脚本与作业自己的查卡各有测试）。同一缺陷在运行中采样也有：入口自己的 worker 会被当成他人——一并修正，记为 `gpu_own_tree`，不算共卡。
2. **写定值（`run_formal.py` DECISIONS）：** 阶段 `autobot_training`、`formal_stage_cap_bytes` 17,179,869,184；预占 4 GiB，日志子预留 1,280 MiB 包含在内；`continue_disclose`；F10 null；F8③「无主机内存 cgroup 硬限，内存只作观测，OOM 或非零退出按失败处理」。`load_num_workers`、`run_wait_s` 仍留空，启动工具仍不生成 stdin。
3. **申请草稿 v1** 补六项披露（第 2a 节）及查卡规则说明。
4. **测试：** WSL 远端测试 139 项检查 0 失败（新增 tree 组：本运行残留、同账号其他、他人、三者混合、同账号＋他人、mark_disturbed、运行中自身 worker、启动前两处）；test_job_formal 9 OK；入口 rev10 本轮未改。变异测试 55 个：首轮 54 捕获，存活的「作业启动前放过同账号」暴露测试只覆盖启动脚本——补作业侧用例后捕获，55/55。

## 9. 2026-11-04 最终配置与真实 /proc 核对（本轮追加）

- `run_formal.py:25–26`：仅配置值改为 run_wait_s=1814400、load_num_workers=2；第 19 行同步生成的 stdin SHA 绑定，其余配置、job_formal.py 和 rev10 均未改。
- 新增 `stdin_formal.py`（711941 B）及 `FORMAL_RUN_APPLICATION_v2.md`（63 个入口字段、对象完整子字段、作业参数与全部披露，供签门 3）；更新 FINAL_SHA_FORMAL.txt 和 DELIVERY_MANIFEST_FORMAL.sha256。
- 真实环境：本机 WSL Ubuntu-22.04，内核 6.18.33.2-microsoft-standard-WSL2，Python 3.10.12；2026-11-04 14:01:46（UTC+08:00），检查进程 PID=11。
- 由 AST 提取原函数／类原样调用，仅跳过脚本顶层启动逻辑；没有替换 open、没有 /proc 夹具或替身。以下为真实 /proc 已验证结果，每个直接读取函数至少调用一次。

| 原函数及源码位置 | 真实文件 | st_size / 实读 B | 返回与核对 |
|---|---|---:|---|
| gpu_owner，job_formal.py:202–208 | /proc/11/status | 0 / 1454 | [1000]，与 os.getresuid() 去重值一致 |
| session_of，job_formal.py:211–214 | /proc/11/stat | 0 / 312 | 11，与 os.getsid(11) 一致 |
| Sampler.read_vm_hwm，job_formal.py:416–421 | /proc/11/status | 0 / 1454 | 20828 KiB，与直接读取 VmHWM 一致 |

- 补充真实读取 /proc/meminfo：st_size=0，实读 1503 B、含 MemTotal；job_formal.py 本身没有 meminfo 读取。三个原函数均未因 st_size=0 丢弃内容，未发现需修改的问题。
- 本机静态核对（非训练、非替身训练）：C.prepare 无问题，10 个绑定 SHA 全相符；保存的 stdin 与生成字节、runner 的 EXPECTED_STDIN_SHA 一致，完整 stdin 仅编译、不执行；未新增测试或依赖。
- stdin SHA-256：`91fcfb1f49a43fe131254f76ae60b9abf6760385acbde95c712401e3384cfdbd`。
- 未连接服务器，未读取 H5、file_list.pkl 或真实样本，未执行 stdin；门 3 与正式启动均未批准，交付后停止。
