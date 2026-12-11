# REPORT_CL464：A100 服务器（142）试用——环境、单批传输与训练试跑

- 任务：`T5\cl464_a100_pilot\PROMPT_CL464_a100_env_and_pilot.md`，SHA `8188d797…fa21`（开工时本机核对一致）。
- 时间：2026-11-21 16:43–17:20（UTC+08:00，本机时钟。243 的时钟比本机慢约 3 分钟）。
- 不用 workflow skill，不开子代理，不做多代理编排。
- 访问方式：
  - 142 只用密钥（`BatchMode=yes`，关闭密码认证），经 `remote\ssh142.py` 登录。它由 `ssh_log.py` 改出，固定使用本任务的 known_hosts，拒绝 sudo/su/kill/systemctl/docker/podman，`rm` 只允许落在 `/home/thsxw/cl464/` 和 `/tmp3/thsxw_wf/` 下；日志编号 #1–#21 在 `remote\ssh142_log\`。
  - 243、241 只读，经 `ssh_log.py`（243：#1101、#1104、#1116、#1120；241：#1095 沿用 CL463 的 pip list，#1111、#1112）。
  - 数据和源码的管道传输用直接的 `ssh … | ssh …`，过程记录在 `raw\src_transfer.txt`、`raw\xfer\` 和 `raw\xfer_run*.log`。
- 写入范围：142 上只写了 `/home/thsxw/cl464/`（venv、源码、日志，8,645,488,737 B）和 `/tmp3/thsxw_wf/`（数据、传输记录、试跑，24,250,059,961 B）。243 上没有写任何东西，读第 0001 批全部用 `nice -n 19 ionice -c2 -n7`。没有 kill，没有用 sudo 或 docker，没有碰任何 VPN。
- 241:22 可达性：开始（16:43:46）、中间（17:03:14）、结束（17:19:29）三次都可达（`raw\vpn_check_*.txt`）。
- 试跑用的种子是 1。**试跑产物（`/tmp3/thsxw_wf/pilot/` 下的 checkpoint、日志、步表）只用于测量，不属于任何正式结果，也不进入任何登记。**

## 结论

**第 0001 批的传输：** 用 zstd -3 压缩，压缩比 **15.81**（原始 23,854,441,378 B → 实际传输 1,508,517,223 B），分 23 块，逐块 SHA 一致。断点续传按块计。第二次运行从开始到结束墙钟 **361 s**：按原始字节算平均 **66.1 MB/s**，压缩流只有约 4.0 MiB/s，所以网络不是瓶颈，卡在 243 上低优先级的读盘加压缩。142 上整文件 SHA-256 为 `a60b7cca…a267`，与 CL447 回执一致；`file_list.pkl` 等有回执摘要的 4 个文件也一致。外推全部 20 批（1,067,539,137,560 B）：按本批墙钟速率约 **4.5 小时**（只算块内时间约 3.0 小时），压缩后约 67.5 GB。压缩比只量了第 0001 批，其余批可能不同。

**两张卡的显存峰值与每步耗时（batch 128，300 步，去掉前 20 步）：**

| | GPU 1（整卡） | GPU 0（MIG 7g.40gb） |
|---|---|---|
| `torch.cuda.max_memory_allocated` | 27,923,547,136 B（26,630 MiB） | 27,923,547,136 B（26,630 MiB） |
| `max_memory_reserved` | 34,078,720,000 B | 34,080,817,152 B |
| `nvidia-smi` 峰值（1 Hz 采样） | 33,067 MiB / 40,960 | 33,022 MiB / 40,960（MIG 实例 40,443） |
| 每步平均（计算 + 等数据） | **0.760 s**（中位数 0.462 s） | **0.483 s**（中位数 0.472 s） |
| 其中计算 / 等数据（平均） | 0.387 s / 0.373 s | 0.387 s / 0.096 s |
| loss | 300 步全部有限，44,816 → 99.9 | 300 步全部有限，44,841 → 119.3 |

GPU 1 那次的均值被拖慢，原因在数据加载：第 2 个 epoch 里每 4 步卡顿一次，每次 1.4–4.1 s，正好对应 4 个 worker。读文件时它已全在页缓存里（`fincore` 显示 22.2 G/22.2 G），所以卡的不是磁盘。机器上同时有别的用户在跑活（load average 15–22，80 核），**推断**是 CPU 被占，但 sysstat 没有开启（`/var/log/sysstat/sa21` 不存在），**未能核实**。两卡的纯计算时间相同。

**外推一颗种子**（计划 150 epoch，705,832 条，batch 128，`drop_last=False`）：每 epoch ⌈705,832 / 128⌉ = 5,515 步，全程 150 × 5,515 = **827,250 步**。

- 计算瓶颈、数据在内存（按 MIG 那次实测 0.483 s/步）：827,250 × 0.483 ≈ 399,500 s ≈ **111 小时（约 4.6 天）**。
- 数据从磁盘读（实际情况）：1.07 TB 放不进约 500 GB 的页缓存。`/tmp3` 是单块机械盘，O_DIRECT 顺序读实测 256 MB/s（4 路并行 234.5 MB/s）；每步要读 128 × 1,512,455 B = 193.6 MB，读盘至少要 193.6 / 256 ≈ 0.756 s/步，于是 827,250 × 0.756 ≈ 625,400 s ≈ **174 小时（约 7.2 天）**。GPU 1 那次实测均值 0.760 s/步，同样外推约 175 小时。
- 两个估算都没有算进：checkpoint 保存、epoch 切换时 worker 重启（实测 1.7–4.1 s × 150，约 10 分钟以内）、其他用户造成的波动。两张卡同时各跑一颗种子会共用这一块盘和 CPU，**没有测**。

**环境里与 241 版本不同的包：没有。** 142 上 venv 的 `pip list --format=freeze` 共 166 行，与 241 `unitraj_cu128` 逐行相同（`raw\freeze_142_final.txt` 对 `pip_241.txt`）。和 241 不同的地方只有这些：

- 解释器是系统 Python 3.10.12（241 是 conda 的 3.10.22）。
- 全部二进制 wheel 都是 aarch64 构建；`torch 2.11.0+cu128` 和 `torchvision 0.26.0+cu128` 来自 PyTorch 源。
- `fiona 1.10.1`（链接系统 GDAL 3.4.1）、`antlr4-python3-runtime 4.9.3`、`progressbar 2.5` 是同版本从 sdist 构建的。
- `metadrive-simulator 0.4.3` 和 `scenarionet 0.0.1` 与 241 一样，以 editable 方式从源码目录安装，源码与 243 逐文件一致。

## 1. 环境

- venv：`/home/thsxw/cl464/venv310`，由 `/usr/bin/python3`（3.10.12）创建。先装 `pip 26.2.1`、`setuptools 78.1.0`、`wheel 0.48.0`，再按 241 的 freeze 去掉 `scenarionet` 行（`remote\requirements_241_noscenarionet.txt`，SHA `f8234f85…`）执行 `pip install --no-deps`，PyPI 加 PyTorch cu128 源，`INSTALL_RC=0`（16:57:29）。脚本是 `remote\s_e1_venv.sh`，日志在 142 的 `/home/thsxw/cl464/logs/e1_install.log`。
- metadrive：第一次装的是 PyPI 上的 0.4.3 wheel，导入时报缺 `seaborn`。查 241 发现那里的 `metadrive-simulator` 和 `scenarionet` 都是 editable 安装，指向 `/mnt/disk1/…/repos/{MetaDrive,ScenarioNet}`（`raw\r5_241_metadrive.txt`）。于是卸掉 wheel，改为 `pip install --no-deps -e` 指向传过去的 MetaDrive 源码，ScenarioNet 同样处理（`raw\e4_metadrive.txt`）。
- `pip check` 的提示：缺 seaborn；panda3d 1.10.16 和 gltf 0.15.0 与 metadrive 声明的版本不同；`nvidia-cusparselt-cu12 … not supported on this platform`。前两项与 241 的包集合相同（241 也没有 seaborn，panda3d 也是这两个版本）。这些提示不影响 Wayformer 的导入链。
- natten：`unitraj/models/__init__.py` 会经 FMAE 导入 `natten`，142 和 241 都没有这个包（`raw\r6_241_natten.txt`）。试跑沿用 CL117 rev11 / CL122 E2 的 route 方式：把 `unitraj`、`unitraj.datasets`、`unitraj.models` 注册为空包，只导入 `wayformer_dataset.py` 和 `models/wayformer/wayformer.py`。试跑记录显示 `natten_loaded=false`。
- 源码：`UniTraj_dea7c744_worker_patch`（243 的训练副本）、`repos/ScenarioNet`（git `d4acdb5f`）、`repos/MetaDrive`（git `fe54b033`）用 tar 流从 243 经本机传到 `/home/thsxw/cl464/src/`，分别用时 60、20、95 s（`raw\src_transfer.txt`）。两侧逐文件 SHA 清单各 2,186 行，字节相同（两份清单的 SHA 都是 `6a9241a3…`，见 `raw\src_sha_243.txt` 和 `raw\src_sha_142.txt`）。editable 安装后重算，仍然相同（`raw\src_sha_142_after_install.txt`）。其中 Wayformer 关键文件：`wayformer.py` `98c0ea8b…`、`wayformer_utils.py` `c77e50ce…`、`wayformer_dataset.py` `d2bb739f…`、`wayformer.yaml` `eecbb007…`、`train.py` `0deb418f…`。
- torch（`raw\e3_envcheck.txt`）：`torch 2.11.0+cu128`，CUDA 12.8，cuDNN 91900，`cuda.is_available()=True`，`get_arch_list()=['sm_80','sm_90','sm_100','sm_120']`，**含 sm_80**。
  - 不设 `CUDA_VISIBLE_DEVICES` 时 `device_count=2`：`A100-PCIE-40GB` 和 `A100-PCIE-40GB MIG 7g.40gb`，都是 (8,0)，都是 42,406,903,808 B。
  - 分别只设 GPU 1 的 UUID 或 MIG 的 UUID 时，各自能看到 1 个设备，4096² 矩阵乘正常。
  - **把两个 UUID 一起写进 `CUDA_VISIBLE_DEVICES` 时只看到 1 个设备**，所以按 UUID 指定时，一个进程不能同时用 MIG 实例和 GPU 1。

## 2. 第 0001 批的传输

- 来源：`/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2/`，依据回执 `runtime/train-s02-batch-0001/attempt-2/BATCH_RECEIPT.json`（SHA `0785c635…`，与 `progress.jsonl` 记录一致）。回执摘要：`0.h5` `a60b7cca…a267`，`file_list.pkl` `c19fa662…e6e4c`，`provenance.jsonl` `4dc53cf9…`，`expected_set.json` `3e42bbb7…`，`verification.json` `9347c7bb…`（`raw\r2_243_receipt.txt`）。目录里还有 attempt-1 的产物 `…-full`，没有用。
- 压缩比测量：在 243 上 `nice -n 19 ionice -c2 -n7 zstd -T8 -3` 读完整个 `0.h5`，压缩后 1,508,521,386 B，比值 15.81，用时 491 s（`raw\r3_243_ratio.txt`）。
- 传输方式（`remote\xfer_0001.sh`）：每块 1 GiB，共 23 块。每一块的管道是：243 上 `dd skip … | tee(sha256) | zstd -3 -T4`（nice 19 / ionice c2 n7）→ 本机管道（不落盘）→ 142 上 `tee(wc -c) | zstd -d | tee(sha256) | dd seek … conv=notrunc`。两端 SHA 相同才把该块记为完成并写入 `raw\xfer\ledger.jsonl`；重跑时跳过已完成的块，这就是断点续传。每块最多重试 5 次。
- 过程：第一次运行时 5 次尝试都在第 0 块失败，原因是远端默认 shell 是 dash，不支持 `>(…)`，没有写入任何数据（`raw\xfer_run1.log`，失败记录留在 ledger 里）。改成 `bash -c` 后第二次运行 23 块全部一次通过（`raw\xfer_run2.log`）。没有出现中断，"反复中断无法续传"这一停止条件没有触发。
- 结果：

| 项 | 值 |
|---|---|
| 原始字节 | 23,854,441,378 |
| 压缩后字节（23 块 `wc -c` 之和） | 1,508,517,223（比值 15.813） |
| 墙钟（第二次运行开始到结束，含 15 个小文件 4 s） | 361 s（17:02:31–17:08:32） |
| 平均速度 | 原始 66.1 MB/s；压缩流 4.0 MiB/s；只算块内时间（240.2 s）为 99.3 MB/s |
| 每块用时 | 4.5–24.2 s |
| 142 上 SHA-256 | `0.h5` `a60b7cca…a267`，与回执一致；`file_list.pkl`、`provenance.jsonl`、`expected_set.json`、`verification.json` 与回执一致；其余 11 个小文件与 243 端现算的 SHA 一致（`raw\e8_sha_142.txt`、`raw\r7_243_smallsha.txt`） |

- 外推 20 批：1,067,539,137,560 B ÷ 66.1 MB/s ≈ 16,150 s ≈ **4.5 小时**（按块内速率约 3.0 小时）。前提是压缩比与第 0001 批相近、243 的负载与本次相近（CL447 正同时在 243 上构建，测压缩比期间 load 从 7.2 升到 12.2）。传输结束后 CL447 的驱动（PID 3994125）仍在运行，第 0003 批已通过（`raw\r8_243_cl447_alive.txt`）。

## 3. 训练试跑

- 驱动：`remote\pilot_wf.py`（142 上 SHA `cf5966de…`），启动脚本 `run_pilots.sh`。原生部分：hydra 组合上游 `config.yaml` + `method=wayformer`，合并 `cfg.method`（`train.py:20`）；`WayformerDataset` 和 `Wayformer` 的构造、`collate_fn`、`DataLoader` 的参数（batch 128、`drop_last=False`、不打乱），以及 `gradient_clip_val=5` 都与上游 `train.py` 相同。模型自带的 `configure_optimizers` 原样使用：AdamW eps=1e−4；OneCycleLR max_lr=2e−4、epochs=150、pct_start=0.02、div_factor=100、final_div_factor=10、按 epoch 步进，与计划第 319 行一致。实测第 0 个 epoch 的 lr 为 2e−6，第 1 个 epoch 为 1.01e−4。
- 精度及其他设置照 241 AutoBot 正式入口（`job_payload…json`：`precision 32-true`、`float32_matmul_precision medium`、`strategy auto`、`load_num_workers 4`、`drop_last false`、`train_shuffle false`；`train_entry.py`：严格确定性、`benchmark=False`、不传验证集）。实际取值：**`torch.backends.cuda.matmul.allow_tf32 = True`，`torch.backends.cudnn.allow_tf32 = True`**，`get_float32_matmul_precision() = 'medium'`，确定性算法已开启，`CUBLAS_WORKSPACE_CONFIG=:4096:8`。没有开 bf16，也没有改 TF32 设置。
- 只属于测量工具、不改模型代码和训练配置的差异：
  - `max_steps=300`；
  - `h5_path` 前缀从 243 路径换成 142 路径，即 AutoBot 入口的 `h5_path_map` 做法；
  - 加了计时、显存回调和 1 Hz 的 `nvidia-smi` 采样线程；
  - 不保存中途 checkpoint，结束时保存 1 个；
  - `PYTHONBREAKPOINT=0`，防止模型里遇 NaN 就调 `breakpoint()` 的那行在无人值守时挂起，本次没有触发；
  - 用 route 方式导入（见第 1 节）。
- 两次分开串行跑：GPU 1 在 17:10:30–17:14:28，GPU 0 MIG 在 17:14:28–17:17:16。每次开跑前都确认目标卡空闲（memory.used ≤ 200 MiB）。数据集 15,772 条，每 epoch 124 步，300 步约 2.4 个 epoch。
- 结果见结论表。原始数据在 `raw\pilot\run_gpu1_full\` 和 `raw\pilot\run_gpu0_mig\`（`summary.json`、`steps.jsonl`、`nvidia_smi_samples.csv`、`events.jsonl`），日志在 `raw\pilot\run_pilots.log`。
  - GPU 1：`nvidia-smi` 平均利用率 48.25%（220 个样本，被卡顿拉低）；等数据超过 0.5 s 的有 33 步，合计 83.2 s，基本都在 epoch 1 的每第 4 步。
  - MIG：MIG 模式下 `nvidia-smi` 的 utilization 是 N/A，没有利用率数据；等数据超过 0.5 s 的只有 2 步，都在 epoch 开头（worker 重启）。
- 判断数据加载是否成为瓶颈：页缓存命中时，4 个 worker 在机器不忙时跟得上（MIG 那次平均等数据 0.096 s/步）；机器忙时（GPU 1 那次）跟不上。全量数据要从磁盘读，`/tmp3` 实测的读速（第 2 节外推所用的 256 MB/s）决定了约 0.756 s/步的下限，比计算的 0.387 s 慢，**正式训练会被磁盘 I/O 卡住**（`raw\e9_io_sar.txt`）。
- 同一种子、两张卡第 0 步的 loss 不同（44,816.01 对 44,841.21）。两种设备的 SM 数不同（108 对 98），可能导致内核选择不同；这一点没有核实。
- 产物：`/tmp3/thsxw_wf/pilot/run_gpu1_full/pilot_last.ckpt`（`54fa0987…`）、`run_gpu0_mig/pilot_last.ckpt`（`59271a7b…`）及同目录日志。**只用于测量，不属于任何正式结果。**
- 外推算式见结论：827,250 步 × 0.483 s ≈ 111 h（计算瓶颈），× 0.756 s ≈ 174 h（磁盘瓶颈，更接近实际）。

## 4. GPU 0 的 infoROM 警告

只读 `nvidia-smi -q`（`raw\e6_nvidia_smi_q_sections.txt`，两卡完整的 `-q` 输出在 `raw\e10_final_env.txt`）。每次调用 `nvidia-smi` 都会打印 `WARNING: infoROM is corrupted at gpu 0000:01:00.0`。

| 字段 | GPU 0（00000000:01:00.0） | GPU 1（00000001:01:00.0） |
|---|---|---|
| ECC Mode Current / Pending | Enabled / Enabled | Enabled / Enabled |
| ECC Errors Volatile 与 Aggregate（SRAM 可纠正/不可纠正、DRAM 可纠正/不可纠正） | 全为 0；SRAM Threshold Exceeded: No | 全为 0；No |
| Retired Pages（Single / Double Bit, Pending Blacklist） | N/A / N/A / N/A | N/A / N/A / N/A |
| Remapped Rows | **N/A** | Correctable 0、Uncorrectable 0、Pending No、Remapping Failure No；Bank Remap Availability Max 640 |
| Inforom Image Version | 1001.0200.00.04 | 1001.0200.00.04 |
| OEM / ECC / Power Management Object | 2.0 / 6.16 / N/A | 2.0 / 6.16 / N/A |

GPU 0 的 Remapped Rows 显示 N/A，而 GPU 1 有数值；这和 MIG 模式有关还是和 infoROM 损坏有关，未查到。试跑期间 GPU 0 没有出错，loss 全部有限。没有做任何修改。

## 文件

- `remote\`：`ssh142.py`（以及 `ssh142_log\`）、`known_hosts_142`、`s_e1_venv.sh`、`s_e3_envcheck.sh`、`s_e4_metadrive.sh`、`s_e6_query.sh`、`s_e7_pilot.sh`、`s_e8_sha.sh`、`s_e9_io_sar.sh`、`s_up_pilot.sh`、`requirements_241_noscenarionet.txt`、`xfer_0001.sh`、`pilot_wf.py`；243/241 的只读脚本 `s_r1_243.sh`–`s_r7_243_smallsha.sh`、`s_r5_241.sh`、`s_r6_241.sh`
- `raw\`：`vpn_check_start|mid|end.txt`、`r1_243.txt`、`r2_243_receipt.txt`、`r3_243_ratio.txt`、`src_transfer.txt`、`src_sha_243.txt`、`src_sha_142.txt`、`src_sha_142_after_install.txt`、`e3_envcheck.txt`、`e4_metadrive.txt`、`e5_import_and_sha.txt`、`e6_nvidia_smi_q_sections.txt`、`e8_sha_142.txt`、`r7_243_smallsha.txt`、`e9_io_sar.txt`、`e10_final_env.txt`、`freeze_142_final.txt`、`r5_241_metadrive.txt`、`r6_241_natten.txt`、`r8_243_cl447_alive.txt`、`xfer_run1.log`、`xfer_run2.log`、`xfer\`（ledger 与逐块记录）、`pilot\`（两次试跑的日志，不含 checkpoint；checkpoint 的 SHA 在 `pilot\ckpt_sha.txt`）
