# REPORT_CL441：Wayformer 训练主机摸底（243 与 139，只读）

- 任务：`T5\cl440_gate_heldout_blind_final_fit_spec\PROMPT_WAYFORMER_HOST_SURVEY.md`，SHA `6976bf53…073c`（开工时本机核对一致）。
- 读取时间：2026-11-20 23:48–23:56（UTC+08:00，以服务器时钟为准）。
- 方式：全部只读。243、241 经 `cl131_post_seed2_tools\phase_b\ssh_log.py`（#815、#819–#822 为 243，#823 为 241）；139 经本目录 `remote\run139.ps1`（BatchMode，本地留请求、输出、rc）。没有在任何服务器上写文件、建数据、装包、启动训练或前向，没有 kill，没有用 sudo，没有初始化 CUDA。所有列目录都按名字过滤并剪掉了 `confirm|seal|truth|womd|waymo`。dev 场景与 dev H5 只读了 `du`／文件数，没有读内容和清单。场景与 H5 数据文件都没有打开或做哈希；只对清单文件（`file_list.pkl`、`dataset_summary.pkl`、`dataset_mapping.pkl`、`production_manifest.json`、`budget_state.json`）做了 SHA。
- 本任务按提示词要求没有使用 workflow、子代理或多代理编排。

## 结论

**此刻两台机器都不能开训 Wayformer：两张卡都被别的用户占着，空余显存都不够约 28.5 GB 的训练峰值。** 这是两台共同的硬阻塞。除了卡以外：

| | 243 | 139 |
|---|---|---|
| GPU | 1 × RTX 5090，32,607 MiB。读到时已用 17,106–17,610 MiB，空余 14,500–15,004 MiB。**不够。** 占用者：aeon（CARLA），teacup1117（minddrive python 与 CARLA），均在近 4 小时内启动 | 1 × RTX 5090，32,607 MiB。已用 12,546 MiB，空余 19,565 MiB。**不够。** 占用者：Rudolph（3 个 python，其中 2 个已连续运行 1–2 天），aeon（CARLA 与 2 个 component_node） |
| 构建 Wayformer H5 所需的原始场景 | **有。** 20 批训练 ScenarioNet 场景都在本机（第 0006 批有两个副本，见第 3 节），还有 nuPlan 原始 zip 与解压后的 db | **没有。** 我们的目录下没有任何 ScenarioNet 场景集，也没有 nuPlan 原始数据；只有 AutoBot 的 20 根训练 H5 |
| 已有 H5 | 只有 AutoBot（K = 14）的 H5（训练顺序版 20 根，加无序版与 dev-v1）；**Wayformer H5 不存在** | 只有 AutoBot 训练顺序版 20 根，与 243 的 20 个 `file_list.pkl` SHA 逐一相同、`0.h5` 字节数逐一相同；**Wayformer H5 不存在** |
| Python 环境 | `unitraj_cu128` 在，`pip list` 与 `conda-meta` 和 241 的 AutoBot 训练环境**逐字相同**；有 `einops 0.8.2` | 同左，逐字相同 |
| Wayformer 源码 | 训练用隔离副本 `UniTraj_dea7c744_worker_patch` 中 Wayformer 四个文件的 SHA 与准备度报告的本机 SHA 相同；另有 `repos/UniTraj`（HEAD `dea7c744…`） | 只有同一隔离副本（Wayformer 文件 SHA 与 243 相同）；**没有 `repos/UniTraj`** |
| 磁盘 | `/mnt/disk1`（机械盘 14.6 T）可用 6,630,572,654,592 B；`/home`（NVMe 3.6 T）可用 94,123,122,688 B（98% 已用） | `/mnt/wd`（机械盘 5.5 T）可用 2,757,399,683,072 B；`/home`（另一块机械盘 5.5 T）可用 225,849,221,120 B（97% 已用） |
| 内存 | 64,885,182,464 B，可用 30,544,244,736 B；2 GiB swap 几乎用满 | 64,887,828,480 B，可用 19,975,843,840 B；swap 51.5 GB 中已用 35.9 GB |

各自缺什么：

- **243 缺：** 一张空出来的卡（现在空余约 14.5 GB）；Wayformer 训练 H5（场景在，构建工具缺，见准备度报告）。数据和环境方面不缺。
- **139 缺：** 一张空出来的卡（现在空余约 19.6 GB）；Wayformer 训练 H5；构建所需的训练场景（只在 243 上，需要传过来）；`repos/UniTraj`（如果构建或训练不只用隔离副本）。环境不缺。

## 1. GPU（`nvidia-smi`）

两台的驱动都是 580.105.08（CUDA 13.0），都是单卡 RTX 5090、32,607 MiB，Compute Mode 为 Default。

**243**（4 次读数：23:48:38、23:51:06、23:52:26、23:52:50）

| 读数 | 已用 MiB | 空余 MiB | 利用率 |
|---|---|---|---|
| 1 | 17,610 | 14,500 | 34% |
| 2 | 17,154 | 14,956 | 97% |
| 3 | 17,170 | 14,940 | 32% |
| 4 | 17,106 | 15,004 | 1% |

| PID | 用户 | 启动时间 | 进程 | 显存 MiB |
|---|---|---|---|---|
| 1679240 | aeon | 11-20 19:38:20 | CarlaUnreal-Linux-Shipping | 4,838 |
| 1878799 | teacup1117 | 11-20 22:26:36 | `/mnt/disk1/teacup1117/envs/minddrive/bin/python …minddrive_b2d_server_dyn.py` | 7,020 |
| 1909631 | teacup1117 | 11-20 22:27:28 | CarlaUE4-Linux-Shipping（CARLA 0.9.15） | 5,545 → 5,089 |
| 2283 | （Xorg，G 类型） | — | `/usr/lib/xorg/Xorg` | 4 |

是否够 28.5 GB：**不够**（空余最多 15,004 MiB）。

**139**（2 次读数：23:49:20、23:51:07）

| 读数 | 已用 MiB | 空余 MiB | 利用率 |
|---|---|---|---|
| 1 | 12,546 | 19,565 | 70% |
| 2 | 12,546 | 19,565 | 97% |

| PID | 用户 | 启动时间 | 进程 | 显存 MiB |
|---|---|---|---|---|
| 2295689 | Rudolph | 11-18 21:50:29 | `/home/Rudolph/r/.venv/bin/python3 -u src/qas_pdt/train_pdt_bs1.py …` | 992 |
| 45262 | Rudolph | 11-19 14:18:52 | `…/python3 -u src/qas_pdt/studies/bs1_zero_momentum.py …` | 990 |
| 2083754 | Rudolph | 11-20 22:16:13 | `…/python3 -u -m qas_pdt.train_early_coordinate` | 5,558 |
| 2601836 | aeon | 11-20 12:21:37 | CarlaUE4-Linux-Shipping（CARLA 0.9.16） | 2,555 |
| 1862180 | aeon | 11-20 23:46:31 | play_launch component_node（occupancy grid map） | 526 |
| 1862199 | aeon | 11-20 23:46:31 | play_launch component_node（lidar centerpoint） | 1,798 / 1,780 |

是否够 28.5 GB：**不够**（空余 19,565 MiB）。

## 2. CPU、内存、磁盘

| | 243 | 139 |
|---|---|---|
| CPU | AMD Ryzen 9 9950X，16 核 32 线程，1 插槽，1 NUMA | 同左 |
| 负载（1/5/15 min） | 39.42 / 41.83 / 40.19；开机 15 天 | 33.92 / 46.90 / 47.14；开机 102 天 |
| 内存 total / available（B） | 64,885,182,464 / 30,544,244,736 | 64,887,828,480 / 19,975,843,840 |
| swap total / used（B） | 2,147,479,552 / 2,147,266,560 | 51,539,599,360 / 35,937,501,184（另有 16 G zram） |
| `/proc/pressure/io` some avg10/60/300 | 3.43 / 3.11 / 3.32 | 1.51 / 0.61 / 0.46 |

磁盘（`lsblk` 的 ROTA = 1 为机械盘；`df -B1`）：

| 主机 | 设备 | 类型 | 型号 | 挂载 | 总量 B | 可用 B | 已用 |
|---|---|---|---|---|---|---|---|
| 243 | sda1 | 机械（SATA） | ST16000NT001 | `/mnt/disk1` | 15,873,632,428,032 | 6,630,572,654,592 | 58% |
| 243 | nvme1n1p1 | NVMe | KINGSTON SFYRDK4000G | `/home` | 3,936,819,662,848 | 94,123,122,688 | 98% |
| 243 | nvme0n1p2 | NVMe | CT2000P3PSSD8 | `/` | 1,967,317,549,056 | 495,471,669,248 | 74% |
| 139 | sdb1 | 机械（SATA） | WDC WD60PURZ | `/mnt/wd` | 5,952,693,100,544 | 2,757,399,683,072 | 54% |
| 139 | sda1 | 机械（SATA） | WDC WD60PURZ | `/home` | 5,952,692,637,696 | 225,849,221,120 | 97% |
| 139 | nvme0n1p2 | NVMe | CT2000P3PSSD8 | `/` | 1,967,317,549,056 | 132,819,841,024 | 93% |

## 3. nuPlan 场景与已有 H5

说明：项目根目录名为 `unitraj_av2_v1`，但其下的数据是 nuPlan（`data/raw/nuplan`、`nuplan_v1.1_split_v2`、ScenarioNet 的 nuPlan 场景）。下面照目录名记录。

### 243（根 `/mnt/disk1/thsxw/unitraj_av2_v1`）

**AutoBot（K = 14）H5——不是 Wayformer 可用的 H5：**

- `data/h5_trainorder/`：20 根 `train-s02-batch-00NN-autobot-full`（0003、0006 为 `-r2`），每根 `0.h5` + `file_list.pkl`。`du -sb` 合计 481,355,464,834 B；20 个 `0.h5` 合计 480,993,172,397 B。20 个 `file_list.pkl` 的 SHA 见 `raw\p2_243.txt`，与 139 逐一相同（下表列在 139 节）。
- `data/h5/`：24 个目录（无序版 20 根 + 0003/0006 的旧版 + batch-0001 sample-gate 恢复版 + `dev-v1-autobot-full` 22,548,762,572 B），各目录字节数见 `raw\p2_243.txt`。dev H5 只读了字节数。

**ScenarioNet 训练场景（Wayformer 构建 H5 所需的原始输入）——在：**

| 批 | 路径 | 字节 | 文件数 | `dataset_summary.pkl` SHA（前 16 位） |
|---|---|---|---|---|
| 0001 | `data/scenarionet/train-s02-batch-0001` | 4,824,604,731 | 1,420 | `c0a6723d36ab5bdf`（另 `dataset_mapping.pkl` `ddd3190c8f4d74f4`，`production_manifest.json` `3059b1435b1eb2ef`） |
| 0002–0005 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-000N/scenes` | 13,038,225,711–13,518,681,205 | 3,582–3,895 | 见 `raw\p5_243.txt` |
| 0006（副本 A） | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0006/scenes` | 13,639,093,141 | 3,609 | `6299766bee58a249`（size 28,859,313） |
| 0006（副本 B） | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/scenes` | 38,794,910 | 5 | `211f858aa902a7ec`（size 28,859,313，SHA 与 A 不同）；只有 `index/`，没有 `recordings/` |
| 0007–0020 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-00NN/scenes` | 10,063,862,150–14,688,398,270 | 2,830–3,921 | 见 `raw\p5_243.txt` |

- 21 行合计 253,944,780,354 B、71,361 个文件；去掉副本 B 为 253,905,985,444 B、71,356 个文件。
- `task_D_train_s02_continuation_v0_27/` 顶层有 `FAILED.json`；`task_D_batch6_recovery_v0_5_attempt1/` 顶层有 `FINAL.json`。两个文件我都没有读。**第 0006 批哪个副本是 AutoBot H5 构建实际使用的那个，本次没有判定**；这要对照 CL75/CL83 驱动记录或账本，不在本次只读范围内猜。
- 其他场景集：`data/scenarionet/nuplan_train_dev_v2_full_v0_1`（169,317,117,564 B，28,721 个文件；`published/` 下 120 个按日志命名的目录；`budget_state.json` SHA `76cbeae7cd770a4f…`）。这个集名含 dev，我只读了大小，没有读它的清单。`task_D_dev_anchors_2026-10-23_v1`（dev，11,124,966,117 B，2,919 个文件，只读大小）。另有几个很小的 anchor/smoke 集，见 `raw\p2_243.txt`。

**nuPlan 原始数据——在：**

- `data/raw/nuplan`：1,226,905,404,693 B，177 个文件（子目录 `zips`、`maps`、`mini`、`manifest`）。
- `data/extracted/nuplan_v1.1_split_v2`：784,558,587,904 B，6,887 个文件（目录权限 700，只读了大小）。
- `data/converted/nuplan_mini_scenarionet`：14,242,112,318 B（mini 的 train/val/test）。

### 139（根 `/mnt/wd/thsxw/unitraj_av2_v1`）

- 根下只有 `code`（`task_CL107_formal_v3`）、`data`、`env`、`isolation`、`repos`（MetaDrive、ScenarioNet）。`data/` 下只有 `h5_trainorder`。
- **AutoBot H5**：`data/h5_trainorder/` 20 根，`du -sb` 481,355,464,834 B，与 243 相同；20 个 `0.h5` 的字节数与 243 逐一相同；20 个 `file_list.pkl` 的 SHA 与 243 逐一相同：

| 根 | `file_list.pkl` SHA-256 |
|---|---|
| 0001 | `afd48d7c783d9f1111bb53b5681a2627c7487807ec4f84a665a612ca95bb9861` |
| 0002 | `ae3ac09814fa379554229a42cae2d1d1565cc62874f74ec3fb5944a160150f95` |
| 0003-r2 | `417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e` |
| 0004 | `32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d` |
| 0005 | `4b411b93906d101f097df27f7780a1a9cf8acae35f38be4e837f52566eeb3a58` |
| 0006-r2 | `d322c55f7a09641c96114b50dc7728b17645846cdcc516b4def0f842ec51e980` |
| 0007 | `de52a9c78cccdf943becacc50deea0ed08bbcd8afdaa27b725ebf437261e2770` |
| 0008 | `844b3c8892a9ef975df4ed687822dfef4afdbfca80b6ad145879a9a300c45aa3` |
| 0009 | `2f4408e666212051ddfbaaacbf40e34ae1f51487aa4e771e221b18d698d5df1f` |
| 0010 | `2b73fd466b148534708a6a7c3f6f8407eb86d1a6fd7b44d29b9de502b7b64785` |
| 0011 | `1d8499847a40e7ca7e9367a9c4d32f4d5ead7f6ee234a61f4441d158659dfa97` |
| 0012 | `b52ae5f87c4d3c6e922c3dae778bc023e547ecb040bd5bd7073f6a6e50a8f31c` |
| 0013 | `89943762b285cd48e7a5dfa0134b50e4dd90dea38b7a8e33fbff00bfe79443e8` |
| 0014 | `a1c9d83c8df6b8b97ecc50aeebd888036cdb95e56e88a44fc20edb1f0ce50bcb` |
| 0015 | `6584a9b056fcd985ad0d144d80a092d281612ab43c352bf3a83d5bcd628b44cc` |
| 0016 | `fb3b35ec70152f04c5f788bd80dc499f189f32f7df27f2556a227450f93d0994` |
| 0017 | `1f6a3cc55cc42d793e8a005dee031218e55be9f40828793e7ab033fb8e922d7c` |
| 0018 | `548fca47956d9928bc50a577283b7c344d63e2cc38a75a164d53aa1aaa981469` |
| 0019 | `d02532ea5f0c4fbdf45e2a4845e33104969cce2a491be0c42be841c3a838abe8` |
| 0020 | `03699ef4a8c53f7d2fd4575208d2347600cd6a54707f1f08e2c7f3b5252c0f52` |

- **原始场景：没有。** 在 `/mnt/wd/thsxw` 与 `/home/thsxw` 下（深度 7）找不到任何 `dataset_summary.pkl`；在 `/mnt/wd` 与 `/home` 下（深度 5）按名字找 scenarionet/nuplan/navsim，属于我们的只有 `repos/ScenarioNet` 源码。另有其他用户（teacup1117）名下的 `…/AutoVLA/dataset/nuplan` 与若干 navsim 目录，只看到名字，没有进入，它们不是本项目的场景。
- `/mnt/wd/thsxw` 下另有 `cl118_transfer`、`cl123_sbx`、`cl204_check` 三个旧任务目录（只列名）。

## 4. Python 环境

| | 241（AutoBot 训练用） | 243 | 139 |
|---|---|---|---|
| 解释器 | `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128` | `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128` | `/mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128` |
| Python | 3.10.22（conda-forge） | 同 | 同 |
| torch / CUDA | 2.11.0+cu128 / 12.8 | 同 | 同 |
| numpy / h5py | 2.2.6 / 3.16.0 | 同 | 同 |
| pytorch-lightning | 2.6.6 | 同 | 同 |
| einops | 0.8.2 | 同 | 同 |
| `pip list --format=freeze`（166 个包） | 基准 | 与 241 **逐字相同** | 与 241 **逐字相同** |
| `conda-meta` 文件名清单 | 基准 | 与 241 相同 | 与 241 相同 |

- 三台的 `pip list` 与 `conda-meta` 文件名逐字相同，**环境没有差异**。我没有运行 `conda list`（改读 `conda-meta` 目录，避免 conda 写状态）。
- 243 另有一个 `convert_nuplan` 环境（只列名）。
- UniTraj 源码：

| 文件 | 准备度报告本机 SHA | 243 隔离副本 | 139 隔离副本 | 243 `repos/UniTraj` |
|---|---|---|---|---|
| `models/wayformer/wayformer.py` | `98c0ea8b…` | `98c0ea8b…` | `98c0ea8b…` | `98c0ea8b…` |
| `models/wayformer/wayformer_utils.py` | `c77e50ce…` | `c77e50ce…` | `c77e50ce…` | `c77e50ce…` |
| `datasets/wayformer_dataset.py` | `d2bb739f…` | `d2bb739f…` | `d2bb739f…` | `d2bb739f…` |
| `configs/method/wayformer.yaml` | `eecbb007…` | `eecbb007…` | `eecbb007…` | `eecbb007…` |
| `models/wayformer/__init__.py` | 0 字节 | 0 字节 | 0 字节 | 0 字节 |
| `datasets/base_dataset.py` | `c190bd89…`（训练副本） | `c190bd89…` | `c190bd89…` | `dbb15c61…`（与训练副本不同） |
| `models/autobot/autobot.py` | — | `ab3e1f1e…` | `ab3e1f1e…` | `ab3e1f1e…` |

隔离副本路径：`<根>/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch`。243 的 `repos/UniTraj` HEAD 为 `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`；139 没有 `repos/UniTraj`。

## 5. 近 24 小时别的用户对卡的占用

无特权能读到的只有进程启动时间与当前显存；`nvidia-smi --query-accounted-apps` 在两台都只返回表头、没有记录，所以**过去 24 小时里已经结束的占用读不到**。能读到的是：

- **243：** 现在的 3 个计算进程都是近 4 小时内启动的（最早 19:38:20）。更早的占用情况读不到。另外，我们自己的 CL98 账本服务进程（PID 2830719，`production_entry.py`，CPU 进程，不占卡）从 11-06 13:22 起一直在运行。
- **139：** Rudolph 的两个进程从 11-18 21:50 和 11-19 14:18 起一直占卡，覆盖了整个 24 小时窗口（合计约 1.98 GB）；aeon 的 CARLA 从 11-20 12:21 起（约 11.5 小时）；Rudolph 的第三个进程（5,558 MiB）与 aeon 的两个 component_node 是近 2 小时内启动的。
- 两台的 `ps` 里都还有其他用户的大量非 GPU 进程（243：aeon 的 ROS/scensim 测试、teacup1117 的 CPU 训练探针；139：tracg135、aeon、allen0814、evan 等的长驻进程），见原始输出。

## 原始输出

本机目录 `D:\Codex\2026-10-23\task-5\cl441_wayformer_host_survey\`：

| 文件 | 内容 |
|---|---|
| `raw\p1_243.txt` | 243 第 1 轮：nvidia-smi、CPU/内存/磁盘、目录布局、环境、源码 SHA、进程（ssh_log #815） |
| `raw\p2_243.txt` | 243 第 2 轮：H5 各根文件与 `file_list.pkl` SHA、`data/h5` 字节数、场景集大小、原始 nuPlan 大小、隔离副本 SHA（#819） |
| `raw\p3_243.txt` | 243 第 3 轮：`dataset_summary.pkl` 位置（#820） |
| `raw\p4_243.txt` | 243 第 4 轮：各批训练场景目录字节数与文件数（#821） |
| `raw\p5_243.txt` | 243 第 5 轮：各批场景 `index/` 清单 SHA（#822） |
| `raw\p1_139.txt`、`raw\p2_139.txt` | 139 两轮，与 243 第 1、2 轮对应；原件与 rc、请求 SHA 在 `remote\ssh139_p1\`、`remote\ssh139_p2\` |
| `raw\env_241.txt` | 241 AutoBot 训练环境的版本、`pip list`、`conda-meta`（#823） |
| `remote\s_*.sh` | 发出的全部脚本（只读） |

243/241 每次调用的请求、输出、rc 另存于 `cl131_post_seed2_tools\phase_b\ssh_log\0815_10.4.42.243\` 等对应编号目录。
