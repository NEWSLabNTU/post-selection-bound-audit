# REPORT CL119：241 NVMe 读盘基准

- PROMPT：`PROMPT_CL119_readbench_241.md`，SHA256 `80217cd95e3808b967b01f78f4ba4097c35884bf9900283dedc839fc872a2647`（已核，一致）
- 批准：用户「批准 CL119：241 NVMe 读盘基准」；第 0 步用户确认 VPN 已连接
- 本次只做描述，不做结论推断。

## 1. 绑定文件 SHA256（运行前核对）

| 文件 | 期望 | 实际 | 结果 |
|---|---|---|---|
| `tool\bench_241.sh` | `d7814e695e6f5d6045b3c5cd04c73a89d3360c62f161f2be9c647e394ddfa11e` | 同左 | 一致 |
| `tool\run_cl119.py` | `f9a1a2843a8a6aaa01969c760deccc460150e6250b035fd99f8a7e03a4eed636` | 同左 | 一致 |

## 2. 运行

- 命令：`python tool\run_cl119.py bench`，只运行一次；SSH 共 1 次（`thsxw@10.4.42.241`），无重试。
- runner 输出原文：`10.4.42.241 bench: rc=0 end_marker=True`
- `run_record.json`：`start` 2026-11-10T00:37:02+08:00，`end` 2026-11-10T00:37:40+08:00，`rc` 0，`completed_marker` true
- `stdout_sha256` `f8d83d55e05d5320c94942a316a331e6075bc10f0716b2471b266457474eb9ac`
- `stderr_sha256` `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`（SSH stderr 为空，0 字节）
- 停止条件核对：输出不含 `STOP`；rc 0；有结束标记 `=== end`；未超时。

## 3. 原文摘录（evidence\bench\stdout.txt）

GPU 摘要：
```
index, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 6990 MiB, 32607 MiB, 99 %
1, 19 MiB, 32607 MiB, 0 %
```

主机 / 负载 / nproc：
```
newslab-server-241
2026-11-10T00:37:02+08:00
 00:37:02 up 53 days,  7:38, 10 users,  load average: 10.77, 16.02, 19.88
24
```

预检：
```
h5_size=10747758300
cl116_status=STOPPED_BY_USER incomplete=data/h5_trainorder/train-s02-batch-0002-autobot-full
some avg10=0.00 avg60=0.02 avg300=0.49 total=885236412766
full avg10=0.00 avg60=0.00 avg300=0.17 total=584691126279
10.77 16.02 19.88 16/2630 1301002
```

`bench.py` SHA256：
```
ed035b464faa795d9a141e318611aaf28f78d60f5d830348d5fc85f6afb2592e  /mnt/evo/thsxw/cl119_readbench/bench.py
```

fincore（运行前）：
```
RES PAGES SIZE FILE
 0B     0  10G /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5
```

`bench_rc`：
```
bench_rc=0
```

`RESULT_JSON` 原文：
```
RESULT_JSON {"A_1proc_cold": {"MB_per_s": 243.4, "bytes": 2766471546, "samples": 4096, "samples_per_s": 360.3, "seconds": 11.367}, "A_1proc_warm_repeat": {"MB_per_s": 558.9, "bytes": 2766471546, "samples": 4096, "samples_per_s": 827.5, "seconds": 4.95}, "B_4proc_cold": {"MB_per_s": 1018.2, "bytes": 2766471520, "samples": 4096, "samples_per_s": 1507.5, "seconds": 2.717}, "C_raw_sequential_2GiB_cold": {"MB_per_s": 2648.7, "bytes": 2147483648, "seconds": 0.811}, "groups": 15772, "groups_without_offset": 0, "h5": "/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5", "h5py": "3.16.0", "hdf5": "2.0.0", "metadata_pass_s": 16.54, "n_per_mode": 4096, "numpy": "2.2.6", "python": "3.10.22"}
```

stderr 前 40 行（`bench.err`）：
```
--- stderr (first 40 lines)
```
（标记行之后无内容，即 `bench.err` 前 40 行为空。）

fincore（运行后）及之后的 I/O 压力、负载：
```
RES PAGES SIZE FILE
 0B     0  10G /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5
some avg10=1.63 avg60=0.71 avg300=0.61 total=885237103772
full avg10=1.15 avg60=0.50 avg300=0.29 total=584691685800
11.95 15.66 19.59 11/2643 1301344
=== end
```

## 4. 整理表（数值均取自上面 RESULT_JSON 原文）

| 项 | 样本数 | 秒 | 样本/秒 | MB/秒 | 字节 |
|---|---|---|---|---|---|
| A 1 进程 冷 | 4,096 | 11.367 | 360.3 | 243.4 | 2,766,471,546 |
| A 1 进程 热（原样重读） | 4,096 | 4.95 | 827.5 | 558.9 | 2,766,471,546 |
| B 4 进程 冷 | 4,096 | 2.717 | 1,507.5 | 1,018.2 | 2,766,471,520 |
| C 原始顺序读 2 GiB 冷 | — | 0.811 | — | 2,648.7 | 2,147,483,648 |

| 其他 | 值 |
|---|---|
| 元数据遍历秒数 `metadata_pass_s` | 16.54 |
| 样本组总数 `groups` | 15,772 |
| 无偏移组数 `groups_without_offset` | 0 |
| 版本 | Python 3.10.22；h5py 3.16.0；numpy 2.2.6；HDF5 2.0.0 |
| `import_error` | 无（拷过去的环境可导入 h5py 与 numpy） |

## 5. 照实记录的事项（不做推断）

- 运行时 GPU 0 显存 6,990 MiB、利用率 99%（他人任务），GPU 1 空闲；本工具不使用 GPU。
- 运行前负载 10.77 / 16.02 / 19.88，nproc 24。
- 运行后 fincore 为 0 页：`bench.py` 在 C 项后再次执行了 `evict()`。
- 服务器上写入的只有 `/mnt/evo/thsxw/cl119_readbench/` 下的 `bench.py`、`bench.out`、`bench.err`（按工具设计；本次未另行读取核对该目录）。未删除、移动任何文件，未发送信号，未连接 243 或 139。

## 6. 证据文件

`evidence\bench\stdout.txt`、`evidence\bench\stderr.txt`、`evidence\bench\run_record.json`；SHA256 见 `SHA256SUMS_CL119.txt`。
