# CL1116 第 1 步：Wayformer nuPlan 跨机前向事实表

Tier 1
Action: read-only

## 1. 三颗开发集正式账本

原生产均为 142 的 GPU0 MIG（MIG-1f985427-c4d5-5325-8248-9d6294931ce8），不是 241 的 RTX 5090；241 保存的是复本。原根是 /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_<种子>/formal，复制根是 241 的 /home/thsxw/cl812_s<两位种子>_rehearsal_01/ledgers/formal。三颗以各自第 150 轮训练权重（训练根 formal-s<种子>-v1）绑定；08 的正式前向是 s08_segmented_sharing_v1 包装，沿用登记的科学入口。以下为账本身份的摘要前缀；完整逐项摘要见同目录 STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv。[C12][C02][C03][C04][C05][C06]

| 种子 | 末轮 checkpoint SHA-256 | 账本头绑定的前向配置 SHA-256 | INDEX.json SHA-256 |
|---|---|---|---|
| 20261006 | aee1b31ce302ddc9… [C02][C12] | 15c9bc888dad5d11… [C02][C12] | 0010142df5088119… [C02][C12] |
| 20261007 | 1ed3f76a4214269f… [C02][C12] | b47c2cae1398e14b… [C02][C12] | e1ff1f4510f132a0… [C02][C12] |
| 20261008 | 112099a1fc6f7e1a… [C02][C12] | 84d056990f0d3de4… [C02][C12] | 23f2999d931aea3b… [C02][C12] |

三颗的账本头均绑定同一 Wayformer 源码摘要、账本实现摘要及历史缓存摘要，精确值见原始日志 #7355 的三行头摘录。读取该日志是复制件身份核对，不是跨机数值复算。生产身份出处：06 原完成报告正文第 9–11 行；07 绑定快照第 57、61 行和 completion；08 原启动报告第 10–14 行和后续报告第 47 行。[C02][C03][C04][C05][C06]

正式批大小 128。按缓存冻结窗顺序，每窗读取登记动作序列（S0、D、R 等以该窗索引为准），连续切片，不跨窗，保留不足 128 的尾批；不把证书一次一个动作的输入当作正式的基准。原实现的代码行见账本阅读器 14–18、87–101，生产入口与之同源。[C02][C07][C08]

## 2. 243 当时状态与能否进入第 2 步

12/13 22:12:19（服务器时钟），243 上单张 RTX 5090，驱动 580.105.08，驱动报告 CUDA 13.0。显存 9,741 / 32,607 MiB，瞬时利用率 36%。计算进程有本线 NDPNet 08（PID 1015678，5,104 MiB，命令与 08 主账根相符）及另一账户的 Carla（PID 1270957，4,509 MiB）；另有图形进程。08 仍在运行，不进入第 2 步的 243 GPU 核对。[C10]

家目录所在 NVMe /home 可用 152,021,344,256 字节；/mnt/disk1 可用 2,976,075,182,080 字节。登记的两个候选解释器路径均不存在，/mnt/evo 不在该机上。已见正在运行的 NDPNet 自有 Python，不证明装有匹配的 Wayformer 环境；兼容性未验，不写成“没有任意可用环境”。[C10][C11]

## 3. 241 当时状态

241 的最近可核本线读数（12/13 21:49:41）为 GPU0 18,004 MiB／100%、GPU1 22,706 MiB／66%。21:32:37 的完整清单可见 GPU0 三个计算 PID 1266397、1401258、1714450，GPU1 一个计算 PID 2234814；不把旧 PID 样本当作 21:49 的证明。另有 CL1025 在 241 完成的是替身 CPU 计时，不是同批 Wayformer 前向对照。本节没有启动 241 对照。[C02][C09]

## 4. 已知路径与操作边界

现有 PC 审计 SSH 可分别接通 241 与 243；直接 241→243 未试，也无固定实测带宽。在使用同一实验室存储作为中转前，需有已知源纸据和读取身份；同样不能从 118→243 或用户对 NAS 的说明推出 241→243 已演练。只做盘点，没传文件、没建远端目录、没用卡、没碰受保护数据。[C01][C02][C10]

前提：派发 [C01]；本地历史生产和仓库存证 [C02]–[C09]；243 的只读现场读数和探针源 [C10][C11]。未执行的步骤：逐位跨机、241 同机对照、传输、任何正式留出。本地生成 TSV 首次因 PowerShell 的加法与数组逗号结合顺序报错，未写文件；仅给同一算式加括号后用同一只读日志生成。读取中没有绕过或改变预期，未向任何现有进程发送信号。[C01][C10][C11]

```claims
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv | 84bf45e3fc3afb7d2ead2cf377bcaf07903c6c9f1dce167c89da093fc6492579
C01 | sha | T5\cl1116_dispatch_wf_nuplan_cross_host_forward_check\DISPATCH_CL1116_WF_NUPLAN_CROSS_HOST_FORWARD_CHECK.md | 1321b49abb88b4eeb6f2f22fd039e13d8a7b0ff1696992d21488baaf6738d2f4
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7355_10.4.42.241\stdout.txt | 301a9836acffc74ab21ecc072919ddc4b2849e865f9d247e91ead34846f7a7ad
C03 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_S20261006_FORMAL_20261130.md | 9024b0c3388253388e8a10b5ae074bc83251380c04a5bd3c57380fb9f0ad3834
C04 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_FORMAL_AVAILABLE_BINDINGS_20261205.json | 37728d09cc86370983e06b2e290ffd05a2cf64e1bfae60f525df468472571722
C05 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_S08_SEGMENTED_LAUNCH_20261205.md | dc6d9ab14f606580020f204ab8d4872b1788c5c78d98d79ecf0bbe7bbe145bbd
C06 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_S08_PART_B_RUN_20261206_02.md | ad8582c620fabd669d05c0aae6085d7e47d949217477cef92d4bd3fc403ff0cf
C07 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C08 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r6.py | dcfb0157d67b7987fcac7b2269bc6ea279c29220bff9163b76a737eb34e627d9
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7360_10.4.42.241\stdout.txt | cf0634c411f36e577176d6f3e30570591e3c0a9f9d7a36a0b5107e070bd69423
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7371_10.4.42.243\stdout.txt | 88fa54087eafa4101836834a29b173a4ebd0bbeafcd7e563bed035afb13e2420
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\READ_CL1116_STEP1_243.sh | be6e2d2248e958a6e9e32745ba66b297ab86cdc9cc5d754cda94823fb4a5b587
```
