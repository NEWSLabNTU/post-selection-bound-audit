# REPORT CL121：241 NVMe 真实训练测速

- PROMPT：`PROMPT_CL121_trainspeed_241.md`，SHA256 `eb4d38ff4d58991597c6291d45bd65dc313b3c6bfecef92640a71c1253153412`（已核，一致）
- 批准：用户「批准 CL121：241 NVMe 真实训练测速」；第 0 步用户确认 VPN 已连接
- 这次只是测速，不是研究用的训练：没有保存 checkpoint，结果不进入任何研究数据。本报告只做原文摘录与整理，不做结论推断。

## 0. 绑定文件 SHA256（运行前核对）

| 文件 | 期望 | 实际 | 结果 |
|---|---|---|---|
| `tool\speed_241.sh` | `c6d3eee1eebcd2311b1105e975c2006a9311380de91c66ec535b3456936dd16e` | 同左 | 一致 |
| `tool\run_cl121.py` | `3b80d19fc626193717cd9874180c9ea5672395e72825baf5df9b2d9311a1b6d7` | 同左 | 一致 |

## 1. 运行

- 命令：`python tool\run_cl121.py speed`，只运行一次；SSH 共 1 次（`thsxw@10.4.42.241`），无重试。
- runner 输出原文：`10.4.42.241 speed: rc=0 end_marker=True`
- `run_record.json`：`start` 2026-11-10T00:53:08+08:00，`end` 2026-11-10T00:53:34+08:00，`rc` 0，`completed_marker` true
- `stdout_sha256` `648e88bf562b3e2b550424352d0d22b15fed4ab1ab8a674b2b791b57b64e0ddb`
- `stderr_sha256` `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`（SSH stderr 0 字节）
- 停止条件核对：输出不含 `STOP`；rc 0；有结束标记 `=== end`；未超时。
- 未连接 243 或 139；没有删除、移动文件，没有发送信号。

## 2. 运行前 `nvidia-smi` 与主机（原文）

```
=== gpu (checked first)
Tue Nov 10 00:53:09 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 610.57.04              KMD Version: 610.57.04     CUDA UMD Version: 13.3     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA GeForce RTX 5090        Off |   00000000:02:00.0 Off |                  N/A |
| 64%   71C    P1            601W /  600W |    8020MiB /  32607MiB |    100%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+
|   1  NVIDIA GeForce RTX 5090        Off |   00000000:04:00.0 Off |                  N/A |
|  0%   32C    P8             17W /  600W |      19MiB /  32607MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|    0   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
|    0   N/A  N/A          605225      C   ...ynecheng191/env/WC/bin/python       7992MiB |
|    1   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
+-----------------------------------------------------------------------------------------+
=== host
newslab-server-241
2026-11-10T00:53:09+08:00
 00:53:09 up 53 days,  7:55, 10 users,  load average: 12.61, 16.28, 17.69
               total        used        free      shared  buff/cache   available
Mem:             125          47           9           2          68          73
some avg10=0.08 avg60=3.88 avg300=8.10 total=885316387418
full avg10=0.03 avg60=2.03 avg300=4.46 total=584731798874
```

## 3. 预检（原文）

```
=== precheck
h5_size=10747758300
gpu1 used_mib=19 compute_apps=0
picked_gpu=1
```
说明（照脚本结构描述）：选卡循环按 GPU1、GPU0 的顺序检查，GPU1 满足条件后即停止，所以输出中没有 `gpu0 used_mib` 一行。

`speed.py` SHA256 原文：
```
b71e67d91e76a3a31c886aa77a8e4863ea47d5ce4899052a66002ad448bfeac3  /mnt/evo/thsxw/cl121_trainspeed/speed.py
```

## 4. 运行结果

`speed_rc`：
```
speed_rc=0
```

`RESULT_JSON` 原文：
```
RESULT_JSON {"compute_mean_s": 0.1218, "compute_median_s": 0.1209, "data_wait_mean_s": 0.0291, "data_wait_median_s": 0.0142, "data_wait_share": 0.1926, "dataset_build_s": 0.02, "dataset_len": 15772, "first3_steps": [[0.846, 1.161], [0.0, 0.119], [0.006, 0.118]], "h5_paths_after": ["/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5"], "h5_paths_remapped": 15772, "note": "throughput test only; not a study training run", "peak_mem_mib": 8489.5, "samples_per_s_excl_first3": 848.7, "steps": 124, "torch": "2.11.0+cu128"}
```

整理表（数值均取自上面原文；"去掉前 3 步"按 `speed.py` 的计算方式）：

| 项 | 值 |
|---|---|
| 等数据时间 均值（去掉前 3 步，秒/批） | 0.0291 |
| 等数据时间 中位数（秒/批） | 0.0142 |
| 计算时间 均值（秒/批） | 0.1218 |
| 计算时间 中位数（秒/批） | 0.1209 |
| 等数据占比 `data_wait_share` | 0.1926 |
| 每秒样本数（去掉前 3 步） | 848.7 |
| 步数 | 124 |
| 峰值显存 `peak_mem_mib` | 8,489.5 MiB |
| 数据集构建秒数 `dataset_build_s` | 0.02 |
| 数据集样本数 `dataset_len` | 15,772 |
| 改写路径数 `h5_paths_remapped` | 15,772 |
| 改写后 h5 路径 | `/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5`（唯一一个） |
| 前 3 步原始时间 [等数据, 计算]（秒） | [0.846, 1.161]、[0.0, 0.119]、[0.006, 0.118] |
| torch | 2.11.0+cu128 |

没有 `import_error` 或 `error` 字段。

PROMPT 中给出的对照原文（未重新测量）：seed 1 在 243 上读取 1 时等数据约 0.594 秒、计算约 0.381 秒（每批）。

stdout 末尾（原文）：
```
--- stdout tail
Loading training data...
Loaded 15772 samples from data/train-s02-batch-0001-autobot-full/h5_trainorder
Data loaded
```

stderr 末尾（原文）：
```
--- stderr tail
/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/autobot/autobot.py:198: UserWarning: enable_nested_tensor is True, but self.use_nested_tensor is False because encoder_layer.self_attn.batch_first was not True(use batch_first for better inference performance)
  self.social_attn_layers.append(nn.TransformerEncoder(tx_encoder_layer, num_layers=1))
/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/autobot/autobot.py:202: UserWarning: enable_nested_tensor is True, but self.use_nested_tensor is False because encoder_layer.self_attn.batch_first was not True(use batch_first for better inference performance)
  self.temporal_attn_layers.append(nn.TransformerEncoder(tx_encoder_layer, num_layers=1))
```

## 5. 运行后 GPU 状态、I/O 压力与目录列表（原文）

```
=== after
index, memory.used [MiB], utilization.gpu [%]
0, 6968 MiB, 100 %
1, 19 MiB, 0 %
some avg10=2.15 avg60=3.61 avg300=7.68 total=885317379607
full avg10=1.00 avg60=1.74 avg300=4.18 total=584732257646
total 24
drwxr-xr-x 2 thsxw users 4096 Nov 10 00:53 .
drwxr-xr-x 6 thsxw users 4096 Nov 10 00:53 ..
-rw-r--r-- 1 thsxw users  840 Nov 10 00:53 speed.err
-rw-r--r-- 1 thsxw users  675 Nov 10 00:53 speed.out
-rw-r--r-- 1 thsxw users 4723 Nov 10 00:53 speed.py
=== end
```
（服务器上新写入的只有 `/mnt/evo/thsxw/cl121_trainspeed/` 下这 3 个文件。）

## 6. 照实记录的事项

- 运行时 GPU 0 被另一个账户的进程（PID 605225，`...ynecheng191/env/WC/bin/python`）占用，利用率 100%；测速只用了 GPU 1，运行前后 GPU 1 显存均为 19 MiB。
## 7. 证据文件

`evidence\speed\stdout.txt`、`evidence\speed\stderr.txt`、`evidence\speed\run_record.json`；SHA256 见 `SHA256SUMS_CL121.txt`。
