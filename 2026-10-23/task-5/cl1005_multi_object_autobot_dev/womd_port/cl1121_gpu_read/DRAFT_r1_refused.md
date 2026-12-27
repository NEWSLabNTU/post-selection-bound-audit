# 报告 CL1121：241 两张卡的占用（两次只读读数） [C01]

Tier 0 - 判错的代价：统筹按错的占用排多对象 WOMD 的起跑；恢复途径：重读一次即可，本件没有改动任何东西 [N01]。
Action: read-only

写于 2026-12-13 23:09，执行方：AutoBot 多对象 WOMD 会话，答派发 CL1121 [C01]。

## 0 结论

- GPU0 上没有我们自己的进程；占卡的是 waynecheng191 的两个任务，两次读数共占 3,741 与 4,013 MiB [C02][C03]。
- GPU0 空闲 28,410 与 28,138 MiB [C02][C03]。我的正式运行要 4.4 GiB，起跑门是 8,192 MiB，按这两次读数都够 [C04][N02]。
- 统筹引用的 21:49 那次读数（GPU0 占 18,004 MiB）已经不是现状 [C05]。当时是哪个进程，我没有查到 [N01]。
- GPU1 上是我们自己的 Wayformer WOMD 07 噪声链，占 22,676 MiB，估计到 12-14 06:44 前后 [C06][C07]。
- 另有一件要注意：`/mnt/evo` 只剩 196 GiB，见第 4 节 [C08]。

能不能同卡起跑由统筹定，这里只报数 [N01]。

## 1 两次读数

卡（总显存都是 32,607 MiB） [C02][C09]：

| 读数 | 卡 | 已用 MiB | 空闲 MiB | 利用率 | 出处 |
|---|---|---:|---:|---:|---|
| 第一次 23:02:08 | GPU0 | 3,741 | 28,410 | 79% | [C02][C10] |
| 第一次 23:02:08 | GPU1 | 22,706 | 9,445 | 27% | [C09][C10] |
| 第二次 23:07:43 | GPU0 | 4,013 | 28,138 | 100% | [C03][C11] |
| 第二次 23:07:43 | GPU1 | 22,706 | 9,445 | 47% | [C12][C11] |

两次隔开 5 分 35 秒 [C10][C11]。

进程（两次是同样的三个） [N01]：

| PID | 账号 | 卡 | 启动 | 显存 MiB，第一次 / 第二次 | 出处 |
|---|---|---|---|---|---|
| 2551501 | waynecheng191 | GPU0 | 12-13 22:57:11 | 1,924 / 2,048 | [C13][C14] |
| 2553919 | waynecheng191 | GPU0 | 12-13 23:01:54 | 1,776 / 1,924 | [C15][C16] |
| 2280118 | thsxw（本账号） | GPU1 | 12-13 22:14:03 | 22,676 / 22,676 | [C17][C06] |

完整命令行 [C18][C19][C20]：

```text
2551501  /mnt/evo/waynecheng191/env/WC/bin/python swin-t/alloc.py --model swin_base_patch4_window7_224.ms_in1k --seed 2 --mlp_crit obs --outdir results/swin-t/alloc_obs --phases profile main --methods mlp_only uniform_phi0.25 knap_kl --bs 16 --stats_store cpu --mbs 16
2553919  /mnt/evo/waynecheng191/env/WC/bin/python swin-t/alloc_reprof.py --model swin_base_patch4_window7_224.ms_in22k_ft_in1k --seed 2 --mlp_crit obs --outdir results/swin-t/alloc_obs --phases reprof --bs 16 --stats_store cpu --mbs 16
2280118  /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/code_p7g/noise_r30.py /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07_later/params_02_positive.json 77d297ad3311e13f7a9fa2f9f455c55e4f416407a1df1e2421b3816c19589a72
```

上面最后一串是那个任务自己的参数文件摘要，照命令行抄录，我没有核对 [N01]。

## 2 本账号的进程

**GPU1，PID 2280118：** Wayformer WOMD 种子 07 的 P7 后续段 [C21]。
- 依据是它自己的放行文件：零门一段，加十段噪声 [C21]。读数时在跑第 2 段（N1b，幅度 0） [C22]。
- 当前段之后还有 8 段 [C23]。
- 照种子 06 同样各段的实测时长，整条链估计 12-14 06:44 前后结束 [C07]。这是估计：07 已完成的那段噪声比 06 快约 5% [C24]。
- 段与段之间这张卡会空出约 15 秒，别的程序可能趁机进来 [C22][C25]。

**等待中的程序，不占卡：** `waiter_s06` 与 `waiter_s06_r2` 还活着 [C26][C27]。两个的目标都是 GPU1，都在等放行文件，现在没有 [C28][C29][C30][C31]。我没有查到本账号有程序在等 GPU0 [N01]。

## 3 不属于本账号的进程

事实见第 1 节。没有读他的文件，也不估他什么时候结束 [N01]。
GPU0 上 5 分钟内他的占用变动不大，但 21:49 到 23:02 之间变过一万多 MiB，所以空闲显存以起跑当时的读数为准 [C05][C02][N01]。

## 4 多对象正式运行的需要与余量

- **显存：** 子进程实测 4.4 GiB，起跑门 8,192 MiB [C04][N02]。第二次读数 GPU0 空闲 28,138 MiB [C03]。
- **盘：** 正式运行的环境检查要求 `/mnt/evo` 至少剩 70 GB，约 65 GiB，不足就在打开标签之前拒绝 [C32][C33]。
  - 12-12 21:03 剩 405 GB，现在剩 196 GiB [C32][C08]。
  - 07 这条链按 06 的大小还要写约 71 GiB，写完约剩 125 GiB [C34][C35]。前提是别人不再写 [N01]。
  - 目前够用。种子 08 的几步若在多对象之前起跑，请重新算 [N01]。

## 5 我做了什么

- SSH 五次，都是只读：两次读卡，三次读本账号 Wayformer 任务自己的配置、日志与目录大小 [N01]。原始输出是本目录的 `READ_01.txt`、`READ_02.txt`、`OWN_LOGS_01.txt` 到 `OWN_LOGS_03.txt` [C36][C37]。
- 没有启动或停止任何程序，没有发信号，没有在服务器上写文件，没有用 sudo [N01]。
- 多对象的正式运行没有开始，WOMD 标签没有打开 [N01]。

```claims
C01 | sha | T5\cl1121_dispatch_241_gpu_occupancy_read_only\DISPATCH_CL1121_241_GPU_OCCUPANCY_READ_ONLY.md | 20174aeaf3e8735764510c4b0ecfa9a84961129586df14fb04a21917b8e130d0
C02 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_01.txt | 5 | contains "32607 MiB, 3741 MiB, 28410 MiB, 79 %"
C03 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_02.txt | 5 | contains "32607 MiB, 4013 MiB, 28138 MiB, 100 %"
C04 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 237 | contains "子进程实测 4.4 GiB，建议起跑门用 8,192 MiB"
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7360_10.4.42.241\stdout.txt | 1 | contains "0, 18004 MiB, 100 %"
C06 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_02.txt | 13 | contains "pid=2280118 mem_mib= 22676 user=thsxw"
C07 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\ESTIMATE.txt | 4 | contains "chain end at seed 06 durations: 2026-12-14 06:44"
C08 | output | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\OWN_LOGS_03.txt | regex ^/dev/nvme1n1p1 +1833G +1619G +196G | exactly 1
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_01.txt | 6 | contains "32607 MiB, 22706 MiB, 9445 MiB, 27 %"
C10 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_01.txt | 1 | contains "2026-12-13T23:02:08+08:00"
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_02.txt | 1 | contains "2026-12-13T23:07:43+08:00"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_02.txt | 6 | contains "32607 MiB, 22706 MiB, 9445 MiB, 47 %"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_01.txt | 8 | contains "pid=2551501 mem_mib= 1924 user=waynecheng191 ppid=2933379 start=Sun Dec 13 22:57:11 2026"
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_02.txt | 8 | contains "pid=2551501 mem_mib= 2048 user=waynecheng191"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_01.txt | 10 | contains "pid=2553919 mem_mib= 1776 user=waynecheng191 ppid=2893838 start=Sun Dec 13 23:01:54 2026"
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_02.txt | 10 | contains "pid=2553919 mem_mib= 1924 user=waynecheng191"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_01.txt | 13 | contains "pid=2280118 mem_mib= 22676 user=thsxw ppid=3597348 start=Sun Dec 13 22:14:03 2026"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_02.txt | 9 | contains "swin-t/alloc.py --model swin_base_patch4_window7_224.ms_in1k --seed 2 --mlp_crit obs --outdir results/swin-t/alloc_obs --phases profile main --methods mlp_only uniform_phi0.25 knap_kl --bs 16 --stats_store cpu --mbs 16"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_02.txt | 11 | contains "swin-t/alloc_reprof.py --model swin_base_patch4_window7_224.ms_in22k_ft_in1k --seed 2 --mlp_crit obs --outdir results/swin-t/alloc_obs --phases reprof --bs 16 --stats_store cpu --mbs 16"
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_02.txt | 14 | contains "code_p7g/noise_r30.py /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07_later/params_02_positive.json 77d297ad3311e13f7a9fa2f9f455c55e4f416407a1df1e2421b3816c19589a72"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\OWN_LOGS_02.txt | 9 | contains "P7 seed 07: zero gates R and V, ten positive sets"
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\OWN_LOGS_03.txt | 16 | contains "seed 07 n 2 positive N1b 0 start 2026-12-13T22:14:04+08:00 end None"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\ESTIMATE.txt | 1 | contains "segments left after the current one: 8"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\ESTIMATE.txt | 5 | contains "seed 07 over seed 06 for N1 amplitude 0: 0.955"
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\OWN_LOGS_03.txt | 15 | contains "end 2026-12-13T22:13:49+08:00"
C26 | output | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_02.txt | regex ^ 260014 .*code_s06/waiter.py | exactly 1
C27 | output | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_02.txt | regex ^1168751 .*code_s06_r2/waiter.py | exactly 1
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\OWN_LOGS_02.txt | 132 | contains "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\OWN_LOGS_02.txt | 146 | contains "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"
C30 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\OWN_LOGS_02.txt | 221 | contains "no release file with sidecar"
C31 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\OWN_LOGS_02.txt | 230 | contains "no release file with sidecar"
C32 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 50 | contains "`/mnt/evo` 可用 405 GB。登记环境检查要求 `/mnt/evo` 至少留 70 GB"
C33 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\ESTIMATE.txt | 8 | contains "GiB required by the environment check (70e9 bytes): 65.2"
C34 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\ESTIMATE.txt | 6 | contains "still to be written by this chain at seed 06 sizes: 71.3"
C35 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\ESTIMATE.txt | 7 | contains "if nobody else writes: 124.7"
C36 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_01.txt | 26b6a79e1aa0a2fcd87d8fb44b29db95b59056fe822db997064149d3dc84db10
C37 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\READ_02.txt | 3e7aa841295ba79f88cd2a1ab0f989e25ea62163cf8b90852744ed2acffa3a59
N01 | nocode | 执行方的陈述、范围说明与没有查到的事项
N02 | nonvalue | 4.4 | 已交付记录里的实测显存，见 C04
```
