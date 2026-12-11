# I/O 诊断工具计划（CL102 postrun，本地交付，第 2 版）

2026-11-06。只在本地写代码和跑测试，未连接服务器，未读真实数据。服务器运行另批，见 `IO_DIAG_REQUEST.md`；本文件不构成批准。路径相对 `D:\Codex\2026-10-23\task-5\`。

## 1. 为什么做
- [已核] 正式运行 epoch 1：批次间 16,519.401 s，批次内 1,658.894 s，批次间占 90.87%（`plan_2026-10-31_first_training/HANDOFF_TO_REVIEWER_2026-11-06.md:474`）。手册把首轮超 8 小时列为「需要重新评估数据读取」（`CODEX_TASKLIST_2026-11-04_v2.md:39`）。
- 本工具只量读取和取样路径的耗时，不判断原因，不改任何训练设置。

## 2. 交付文件
| 文件 | SHA-256 |
|---|---|
| `cl102_postrun/io_diag.py`（183 行，超出「约 150 行」的目标） | `ed9de3d72ed596a09864dfe65d1276226dc7bdd253a3bd76225a6dec4a83016c` |
| `cl102_postrun/tests/test_io_diag.py`（2 条） | `0e2a0f76d1c4fae75982114c8aaea230625c0d22b31f503bba8015fc9a7fbe2e` |

## 3. 固定值（写在脚本里；命令行只有 `--out-dir`）
- 取样根 `train-s02-batch-0007-autobot-full`；顺序读根 `train-s02-batch-0012-autobot-full`。
- 2,000 个样本，workers 先 0 后 2，两遍样本互不重叠（从同一组 4,000 个随机索引里各取一半，种子为配置里的 seed）。顺序读 2 GiB。
- 配置 `P/code/task_CL99_formal/configs/formal-s20261006-main.json`，SHA `280d7e40…48b91d0`（`cl98_server_test_d0_tools/cl99_formal/evidence/controlled_stop/request_01/PLAN.json:24-25`）；代码目录 `P/code/task_CL99_formal`（`FORMAL_RUN_APPLICATION_v2.md:39`）。

## 4. 运行顺序（一次运行，全部只读，只用 CPU）
1. `os.mkdir(--out-dir)`：目录已存在就停。之后只写这个目录里的 `log.jsonl`（逐步追加）和 `result.json`（最后写，`x` 模式）。
2. `nvidia-smi`：返回码不是 0 就停。
3. 按 rev10 的函数构建：核配置 SHA → `entry_config.resolve(doc, 'train')`（纯校验，不读文件）→ `entry_launcher.check_code` → 两个根都须在 `train_roots` 里且各一条 → 先设绑定的 `required_process_env`，再把 `CUDA_VISIBLE_DEVICES` 改成空串 → `load_runtime` → `check_bound_sources` → 只留根 0007，`check_read_layout`、`resolve_model_config`。
4. 记录 `lsblk -o NAME,ROTA,SIZE,MOUNTPOINT`、两个根目录的 `df -h`、`nproc`、`free -g`。
5. (b)(c) 根 0007：workers 0 一遍，workers 2 一遍。每遍：`seed_all` → `build_dataset` → `IdentityTrackingDataset` → `build_loader`（batch、shuffle、drop_last 取自配置，只替换 workers）。每遍结束关闭 H5 句柄、清 `_get_file` 缓存。
6. (a) 最后做：顺序读根 0012 的 `0.h5` 前 2 GiB，16 MiB 一块，记 MB/s。
7. 每步之前记 `/proc/meminfo` 的 `Cached`；结束再记一次 `free -g`。

## 5. 量的是什么
- 「H5 读取」：每个样本 `__getitem__` 的耗时。[已核] 上游 `__getitem__` 只读 H5 组并解码 bytes，没有别的预处理（`cl98_server_test_d0_tools/cl99_formal/rev10/tests/real_chain/unitraj/datasets/base_dataset.py:502-513`，c190bd89）。第一次调用还包括打开文件。
- 「其余处理」：每批 collate 的耗时（`collate_fn` 加索引列表，同文件 :472-493，`rev10/src/entry_samples.py:149-152`）。
- 两项都在实际执行的进程里计时：workers>0 时在 worker 里。另记主进程每批的等待时间和整遍墙钟；批次原样返回，worker 到主进程的传输算在墙钟里。每个样本的键名写进结果。

## 6. 与正式训练不同、或测不到的
- 不经 `entry_launcher` 启动（正式是 `-I -S` 加 .pth 处理），用 `-B -I` 直接跑，site-packages 按解释器默认加载。`PYTHONHASHSEED` 在解释器启动后才设，不起作用（只影响哈希顺序，与计时无关）。不加 Lightning 的 `worker_init_fn`。不做 `build_data` 的冻结成员核对（单根时总数对不上）。
- 页缓存：没有 sudo，清不了。两遍取样不重叠，顺序读换到另一个根并放在最后，取样读过的页面不会被顺序读命中；反方向（顺序读影响取样）因为顺序读在最后，也不会出现。仍可能命中正式训练或其他账号留下的缓存，工具只记录 `Cached`，不做修正。
- workers 0 先跑，workers 2 后跑，两遍之间的系统状态（他人负载、缓存）不同，两遍差异不全来自 workers。
- 服务器 Python 为 3.10（`cl98_server_test_d0_tools/cl99_formal/evidence/formal_status/read_02/attempt_01/files/f1a26833877ed7e1_run_record.json:626`），多进程默认 fork，脚本从 stdin 运行时 workers 2 不需要序列化 `__main__` 里的类。这一点没有在服务器上测过。

## 7. 本地测试（2 条，顺序与工具一致；在 `tests\` 下 `python -B -W ignore -m unittest -v test_io_diag`，Windows Python 3.9.13，均通过）
- `test_1_sample_pass_on_the_rev10_route_with_stand_ins`：rev10 `fixture_factory.Fixture`（2 根、各 6 个样本、batch 4），取样根 syn-root-1、顺序读根 syn-root-0，workers 0，5 个索引。**这条用的是替身**：「0.h5」是 pickle，由替身 h5py 读，Lightning、OmegaConf 也是替身（`rev10/tests/standins/README.txt`）。只说明控制流能走通，真实 HDF5、真实 Lightning、服务器磁盘都没测到。
- `test_2_sequential_read_of_a_synthetic_h5`：合成 3 MiB 字节文件（不是 HDF5），含 CR/LF/0x1A，读文件代码是真实路径。
- 没测到：workers=2（本机 Windows 用 spawn，rev10 路由会断；WSL 没有 torch）；`main()` 本身。

## 8. 仍待定
- 输出目录要不要账本预占（预计 KB 到 MB，未实测）。
- 运行时机：工具不检查正式训练是否还在跑；若还在跑，会互相抢 I/O。见申请 §5。
- 时长 [推断]：按 epoch 1 的批次间时间折算约 23 ms/样本（workers 2），2,000 个样本约 1 分钟；workers 0 可能长几倍；加 2 GiB 顺序读，合计大概几分钟到十几分钟。
