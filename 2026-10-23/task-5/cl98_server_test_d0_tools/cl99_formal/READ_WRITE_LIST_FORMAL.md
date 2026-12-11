# CL v0.99 读写清单

## 本次本地开发实际做过的（2026-11-03）

| 类别 | 内容 |
|---|---|
| 读 | PROMPT（SHA 已核 789a5e25…22e9）；PRETRAINING_DECISION_PACK_v6、RULINGS 0940／1410／1423；rev9 全部源码与测试；tpack_t8r2 的作业、启动、状态、runner、测试与证据（T8 账本读数）；tpack_wk/RB_INPUTS.json；Lightning 2.6.6 同 SHA 本地副本 `fit_loop.py`（abdd453b…450c，CL92 L37 已核）；runner_common_cl98.py |
| 写（全部在 `cl98_server_test_d0_tools/cl99_formal/` 内） | rev10/（rev9 复制后修改）、job_formal.py、remote_formal_start.py、run_formal.py、run_formal_status.py、set_stdin_sha.py、make_config_diff.py、tests/、test_results/、各 md／json 交付文件 |
| 临时写 | 测试的系统临时目录；WSL 私有 tmpfs；变异检查的同级副本 `_cl99_formal_mutant`（每个变异前重建，结束时删除） |
| 未做 | 没有 SSH，没有连接服务器，没有部署，没有放置停止文件，没有改账本；rev9、T8 及其余既有目录未写（rev9 测试基线只在其目录内以 `-B` 运行，产物在系统临时目录） |

## 工具获批后各自会做的（未批准，均未执行）

| 工具 | 服务器读 | 服务器写 |
|---|---|---|
| `run_formal.py` → `remote_formal_start.py`（一次 SSH） | nvidia-smi、身份、时钟、boot id；账本 status；logind 与 linger；20 个 `file_list.pkl` | 新部署目录 `code/task_CL99_formal`（排他、0444、回读）：入口 import 闭包、job_formal.py、frozen/（正式申请、冻结清单、根记录）、job_payload.json、空的 control/；新写域 `runtime/task_CL99_formal`（空目录）；job 文件；启动脱离作业 |
| `job_formal.py`（脱离运行） | 决定、控制路径是否已有文件、（恢复时）父运行的配置／运行记录／checkpoint／lineage；nvidia-smi、/proc 中卡上进程的 uid；账本 status（只读请求）；运行根内全部记录 | `configs/<run>.json`（排他）、`logs/<run>.stdout|.stderr`、`job/terminal.json`；入口在写域内的新根（经账本预占） |
| 入口 rev10（由作业启动） | 绑定的配置与数据；控制路径（只在每个完整 epoch 边界读） | 输出根（预占内）；**不写、不删控制路径** |
| `run_formal_status.py` → `remote_t7_status.py`（每次一批） | 作业目录与运行根的记录文件；ps | 无 |
| 停止请求 | — | 不由任何工具写；另批的人工写入 |
