# HP07-a03 失败结账及资源交还凭据
Tier 1 - 仅交还调度资源，保留历史。 [C06][C07]
Action: none

台北 2026-12-19，CL635，v6。科研（10）作为本号唯一受理及排程方，依已批第 14–15 行和两方承诺，于 13:41:46 按失败结账，终止 HP07 在 241 的排他时段。HP07 资源互斥已解除，CPU、内存、GPU 和未用临时额度全部交回，原占盘证据继续保留。无后继预约。科研（11）可按其权限重新核实资源并另排任务。本件不签发任何任务。[C06][C07][C08][C09][C10][C05]

订单、P 及 PA 摘要与原受理相符。原域 H 计次链完整，24,104 对 CONSUME 和 OK，错误零，CLOSED 零。06 和 07 各退出 81，08 清理信号 9。三子进程均有等待回执。客端退出 80，调度外层于 13:30:38 退出 1。三权重均未租用，无 claim 或 GPU 阶段记录，未接卡。[C01][C02][C03][C04][C05][C13]

13:41:41–42 核实原外层、受理、隔离启动及客端进程 2881340、2881348、2881367、2881374 全部消失，原隔离运行结束，tmux 套接字未绑定，主目录无活动锁。GPU0 无计算进程，空闲 32,135 MiB，主存可用 124,602,932 KiB。仅为当时资源快照。原 stop 仍在，未正常结算。保留 a01 至 a03 原锁及访问账，不写成功、cpu.closed、CLOSED 或正常签收。原查收脚本及日志元数据附后。[C01][C03][C04][C05][C11][C12][C14][C15][C16][C17][C18]

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9857_10.4.42.241\stdout.txt | 61faab4f83f5259fa7214b12f15747c3e6a1d2ab17897f7a3b1593742d974740
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9858_10.4.42.241\stdout.txt | 090e51948258f06b975b947277d6265ed737734e9a41a4050da4503a0b19a754
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9860_10.4.42.241\stdout.txt | 7ab652fda577ba0d1744f371142aa5e778cb6736491f194eb4137a176ba1c8e0
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9861_10.4.42.241\stdout.txt | d0398d02d12951516e60a25f0c583ea8608729d283b5cbfb89c6ed885a987abe
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9862_10.4.42.241\stdout.txt | 27bfd9ec36871867331cd8f060bc64a4d9b0bcd718802da18d053769ea4585cc
C06 | sha | T5\cl1329_keyan10\HP07_RECOVERY29_r2.md | 8bd4ff08abfe401317041dfeaae37e09fd894fded067753b81a742c33e86241e
C07 | sha | T5\cl1329_keyan10\a03\OWNER.txt | 44e0f4332cb846279ab2f1fbd63cfe89f9bbbf0f3def79365bfbf892c60cf3da
C08 | sha | T5\cl1329_keyan10\a03\decision.json | a0e525bf724781ff93ea8e37efcce0f8f4e647200f54d6d6d666d5c4eb72c7e1
C09 | sha | T5\cl1329_hp_origin\a03\holder29.json | 319cd247516446723e2cbfcff6e541b27b62f086bb69e8acec7930161c525425
C10 | sha | T5\cl1329_hp_combo\a03\review29.txt | 7bdb095bffdba0653ba80077310cde490e87644a14dd53433c1f28b7c1300215
C11 | sha | T5\cl1329_keyan10\a03\handback29.sh | 9d1205a19eb1222c0bab6a2c2d0eca1239d88a45971645d5c8d8b933faed9dfe
C12 | sha | T5\cl1329_keyan10\a03\hp29\event241_r2.py | 21ef27dfe27c9adbdb3be94955c52099a5736c7a9576383180e2ff258d5d86e9
C13 | sha | T5\cl1329_keyan10\HP07_A03_STOP29.md | 7e3ad29bc59f4435af6b94f02b79672e08d1f5e24110ea28c5df43a1bd90cffa
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9857_10.4.42.241\meta.json | 6587869faf6b0a4569875814ed2b55eb3f59ac9ddc01a81ecc4f3027bfa77602
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9858_10.4.42.241\meta.json | de48dace80f84a2f2f28c747dcd45b6486cf834c84becae60bdf33869b0356db
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9860_10.4.42.241\meta.json | 5cec74fcc8c7b0c7b980b9325aced4f39810f399af2d5cffc559cb3f99931541
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9861_10.4.42.241\meta.json | 9b50a33251d3f07e734d360d7abdfce6d87d472b9f6bcb909cdafe255b28e001
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9862_10.4.42.241\meta.json | 0493b18878378784a984d83f15b83694b9658d6eec2bebd2a34ddcd7bee35d8f
```
