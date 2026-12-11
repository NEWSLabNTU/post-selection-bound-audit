# 正式运行申请（草稿 v1，未申请、未批准）

本草稿只列正式连续运行一次所需写定的内容。它不批准部署、启动、停止请求、状态读取、恢复或账本变更；每一项各自另批。

## 1. 本次申请的运行

| 项 | 值 |
|---|---|
| 入口 | rev10（`cl99_formal/rev10/src`，逐文件 SHA 见 FINAL_SHA_FORMAL.txt），训练流程 `--mode train`，`run_phase formal` |
| 运行身份 | `formal-s20261006-main`（新根，一次预占） |
| 种子 | 20261006（`first_seed_lineage_sha256` 写 null） |
| 数据 | 20 个冻结根，`T8_ROOTS_FINAL.json`（8b6c1a8a…0f67）；冻结记录 ea217f1d…1416；N = 705,832，每 epoch 5,515 步，尾批 40 |
| 采样与顺序 | 与 T8 同：`train_shuffle false`、`drop_last false`、batch 128、accumulate 1；train 流程直接读数据集（T8 是 segment 流程读 0…N−1 的恒等子集，顺序相同，有测试） |
| epoch | 固定 100；checkpoint 每 epoch 一份，100 份全留 |
| F7 | `preregistered_recovery_reasons` = 有证据的基础设施中断；checkpoint 完整性故障；与评分无关的入口／运行错误（逐字） |
| 控制路径 | `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/control/formal-s20261006-main.stop_request.json`（部署目录内，写域与输出根之外；启动时目录为空） |
| 卡 | 只走空闲卡路径 A；启动前 `nvidia-smi`；不发信号、不清理、不处置他人进程；状态不明不第二次启动 |
| 账本 | 阶段 `autobot_training`，额度 16 GiB，与测试共用（见 2a 第 1 条） |

## 2. 参数

已由 RULINGS_2026-11-03_1758_formal_values.md（90d61588…d46d）写定：

| 参数 | 值 |
|---|---|
| 账本阶段与 `formal_stage_cap_bytes` | 沿用 `autobot_training`，17,179,869,184 B（16 GiB） |
| 预占 | 每次运行 4 GiB（4,294,967,296 B）；其中日志子预留 1,280 MiB，**包含在 4 GiB 内，不另加**；其余子预留同 T8 |
| `others_on_card_policy` | `continue_disclose` |
| F10 `gpu_allocator_limit_mib` | null |
| F8③ | 无主机内存 cgroup 硬限，内存只作观测，OOM 或非零退出按失败处理 |

仍待写定（B 的结果出来后）：`load_num_workers`；`run_wait_s`（单次运行时限）。未写定之前启动工具不生成 stdin。

## 2a. 披露

1. **测试与正式共用阶段。** 正式运行与此前全部测试运行记在同一个 `autobot_training` 阶段。是否有足够额度以正式启动时的实时账本为准；T8 时的约 13.87 GiB 余量只是旧快照。启动工具和作业在预占前各读一次实时账本。
2. **2.62 GiB 只是主运行根的估算。** 下列各项不包含在内，分列：作业目录的日志（job rows、stdout/stderr，按运行时长增长，计在部署目录，不在预占内）；历史 HELD 预占（按启动时实时账本计）；可能的恢复分支（每个另批，一次性约 143 MB 加剩余 epoch）；失败时整笔预占保持 HELD。
3. **`affected_epochs` 不是完整清单。** 作业只保留前 200 次他人上卡观测用于映射到 epoch（每次观测仍逐行写入作业日志）；采样失败只说明那一刻没有读数，不等于没有共卡。
4. **数据顺序的证据范围。** train_shuffle=false 时，formal 的 train 路径与 T8 的恒等子集按相同索引访问同一数据集；A 的读回支持 T8 这一轮的顺序与 checkpoint 状态。它不能证明 100 epoch、workers＞0 下的行为，也不能证明真实 Lightning 下的停止行为。
5. **停止请求不保证生效。** 受控停止的源码顺序与替身测试支持现有设计，但未在真实 Lightning 上实测；请求若失效，不能保证按请求停下，只能在 epoch 边界生效，不能处置卡死。
6. **等待时限只是检查时限，不是强制终止。** `run_wait_s` 到时作业只停止等待并记录，不发信号；训练可能继续运行；不会第二次启动。
7. **运行结束后的查卡。** 只有本运行进程树（以入口为会话首进程，含 DataLoader worker）的残留进程按原规则判为 own_process 并停在 stopped_card；同账号的其他进程与他人进程一样，按 `continue_disclose` 完成并披露。启动前仍要求空闲卡，同账号的任何进程都会阻止启动。进程会话无法读取时按本运行残留处理（较严的一侧）。

## 3. 运行期间与之后（各自另批）

- 状态读取：每次一批，只读（`run_formal_status.py`，远端脚本为 T7/T8 的 `remote_t7_status.py` 原字节）。
- 停止请求：一次另批的服务器写入，放在上表的控制路径；内容为 `{"schema":"cl99-stop-request-v1","run_identity":"formal-s20261006-main","run_id":…,"branch_id":…,"request_id":…}`，run_id 与 branch_id 从状态读取得到。只在完整 epoch 边界生效，不能即时停止，不能处置卡死；报告中写为「有计划的提前中断」；不授予恢复。
- 恢复：每次另批（F7）；作业工具启动前核父运行配置（F8②：父配置、父运行记录、checkpoint、lineage 均按 SHA 绑定到已登记的父运行，`entry_code_sha256` 与当前相同，否则停；跨入口恢复另批）；恢复用新身份、新根、新控制路径（父运行的旧请求文件仍在原路径，入口会拒绝复用）。
- 账本变更（若裁定需要）：单列，另批。

## 4. 本地无法验证的项

见 REPORT_CL_v0_99_FORMAL.md 第 6 节。
