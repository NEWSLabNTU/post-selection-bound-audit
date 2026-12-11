# 执行申请：I/O 诊断运行（CL102，一次 SSH）

2026-11-06 本地起草，未连接服务器。本文件不构成批准。P＝`/mnt/disk1/thsxw/unitraj_av2_v1`。工具说明见 `IO_DIAG_TOOL_PLAN.md`。

## 1. 批准行与绑定
- 批准行：`批准 CL102：I/O 诊断运行（一次 SSH）`
- stdin＝`cl102_postrun/io_diag.py` 原样字节（9,577 B，LF，ASCII）。stdin SHA-256：`ed9de3d72ed596a09864dfe65d1276226dc7bdd253a3bd76225a6dec4a83016c`
- 测试文件 `cl102_postrun/tests/test_io_diag.py`：`0e2a0f76d1c4fae75982114c8aaea230625c0d22b31f503bba8015fc9a7fbe2e`
- 脚本内固定绑定：配置 `P/code/task_CL99_formal/configs/formal-s20261006-main.json`，SHA `280d7e401fe3bb2573c1089067217d90b4fc601fc0d9b113e3a8431df48b91d0`；代码目录 `P/code/task_CL99_formal`（代码 SHA 由配置的 `entry_code_sha256` 核对）。工具从 stdin 运行，**不需要部署**。

## 2. 一次 SSH 的命令
在 PowerShell 里用 `cmd` 转发，保证 stdin 字节不被改写：
```
cmd /d /s /c "ssh -i C:\Users\12254\.ssh\id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts -o HostKeyAlgorithms=ssh-ed25519 -o ConnectTimeout=15 thsxw@10.4.42.243 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I - --out-dir /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL102_io_diag < D:\Codex\2026-10-23\task-5\cl102_postrun\io_diag.py 1> D:\Codex\2026-10-23\task-5\cl102_postrun\evidence\io_diag\attempt_01\stdout.txt 2> D:\Codex\2026-10-23\task-5\cl102_postrun\evidence\io_diag\attempt_01\stderr.txt"
```
解释器取自 `FORMAL_RUN_APPLICATION_v2.md:103`。发送前本机重算 stdin SHA，一致才发；证据目录事先在本机新建。预计几分钟到十几分钟（[推断]），建议放后台运行等它结束。只发一次：不重试、不重连、不发信号、不清理。退出码：0 完成；1 停下或出错（原因在 stderr 的 traceback，已完成的步骤在远端 `log.jsonl`）；255 SSH 未连上。结果文件在服务器上，取回另批（或在下一次获批的只读 SSH 里一起读）。

## 3. 远端步骤
`--out-dir` 新建（已存在即停）→ `nvidia-smi`（失败即停）→ rev10 函数构建（配置、代码 SHA、两个根存在）→ 记录 lsblk／df／nproc／free → 根 0007 取样：workers 0、2,000 个样本 → workers 2、另 2,000 个不重叠的样本 → 根 0012 `0.h5` 顺序读 2 GiB → 写 `result.json`。全程 `CUDA_VISIBLE_DEVICES=''`，不用 GPU。

## 4. 读写清单
| 对象 | 动作 |
|---|---|
| `nvidia-smi`、`lsblk`、`df -h`、`nproc`、`free -g`、`/proc/meminfo` | 运行／读 |
| 配置 json、`P/code/task_CL99_formal/` 下代码、配置绑定的 UniTraj 源码与两个 yaml | 读、import（`-B`，不写 pyc） |
| 根 0007：`file_list.pkl`、`0.h5` | 读；4,000 个样本，h5py 只读打开 |
| 根 0012：`0.h5` | 读前 2 GiB |
| `P/runtime/task_CL102_io_diag/`（新建） | 写：`log.jsonl`、`result.json` |
| `/dev/shm` | DataLoader workers 2 传批次时的临时共享内存（PyTorch 自身行为），进程结束释放 |
| 本机 `cl102_postrun/evidence/io_diag/attempt_01/` | 写：stdout.txt、stderr.txt |
| 账本、训练作业、其他进程、GPU | 不碰 |

## 5. 需要知道的
- **训练是否还在跑，工具不查也不等。** 最后一次完整的存活读数是 11-04 21:37 的 check_04（`HANDOFF_TO_REVIEWER_2026-11-06.md:457`），之后服务器据转述重启过。若正式作业仍在跑，两者会抢 I/O，结果不可用。是否先确认作业状态，请审查方定。
- 写入不在账本预占内（预计 KB 到 MB，未实测），是否接受请一并裁定。
- import 的库可能在家目录写缓存（例如 matplotlib 的 `~/.cache/matplotlib`，[推断]，未核 UniTraj 的 import 链是否会触发）。这部分不在工具控制之内。
- 与正式训练启动方式的差别、页缓存的限制，见 `IO_DIAG_TOOL_PLAN.md` §6。服务器上 workers 2 从 stdin 脚本 fork 的情形没测过。
- 结果是一次测量，只说明当时这两个根的读取耗时，不说明 epoch 慢的原因。

## 6. 本地测试
两条都通过，详见 `IO_DIAG_TOOL_PLAN.md` §7。取样那条用的是 rev10 替身（pickle 冒充的「0.h5」、替身 h5py／Lightning），不覆盖真实 HDF5 和服务器磁盘。
