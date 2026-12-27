# HP07-a04 三颗 CPU 通过，配对启动失败，241 已交还
Tier 1 - 保留成功的历史核验和失败的整批状态。
Action: none

台北 2026-12-19，CL635，v6。科研（10）作为本号受理及排程方，依据原批准的失败交还条件和本号订单，于 14:42:36 核实退出后按失败结账，解除 HP07 对 241 的项目内资源互斥。既有占盘证据、锁、失败记录和真实计次保留，不续约，不发后继号。科研（11）可按其自身条件重新核资源，本件不授予其他作业权限。[C03][C04][C05][C06][C07][C08][C09][C10]

原受理订单与占位、P 和 PA 摘要一致。原域核实 H 共 24,104 对 CONSUME 和 OK，错误零，CLOSED 一次，绑定三颗进程与同次历史核验，14:40:51 出现 cpu.closed。三颗均通过上次异常位置。这个结论仅限 H。[C01][C02][C03][C04][C05][C11][C12][C16]

06 取得首个租约，权重计次只有 START，未消费。07 和 08 无租约。三颗均无 claim 或两次 GPU 核验记录，未进入全菜单配对。首错在 06 模型准备阶段，原域仅报 weights.py 第 31 行 KeyError，该行调用确定性算法设置，早于第 43 行权重读取。未取得缺键名称或库内原因。随后父端在 transport.py 第 21 行收信失败。06 退出 81，另两颗清理信号 9。原端退出 80，调度外层 14:40:58 退出 1。保留 stop，不补正常签收，无结果。[C03][C04][C05][C11][C12][C13][C14][C17][C18]

原外层、受理父端、原端、隔离客端和三颗子进程均已结束。tmux 套接字已解绑，主目录活动锁为零。交还时 GPU 0 无计算进程，显存空闲 32,135 MiB，主存可用 123,006,636 KiB。仅为当时快照。未重开 H、权重或任何评分件。[C01][C03][C04][C05][C13][C14][C15][C19]

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9867_10.4.42.241\stdout.txt | edf96a10a4a60d8bd115fc8f5813fb178d409034ce645564f79d285aa064bb46
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9868_10.4.42.241\stdout.txt | 6f8e4d2b32ccba45dddcc0b43d516b530e28e2651f4eea3b61e2248924659179
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9876_10.4.42.241\stdout.txt | 039cf4015041fd92297edd82e9a836f837007f852830b395ce7cb56988cf61b3
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9877_10.4.42.241\stdout.txt | 48e9c9dd5a3e1262e946032c7b5283ad29d4c4cf2d728f5bfe7a34dd987769e6
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9878_10.4.42.241\stdout.txt | bca429b1c9cc11dc4ac8ba719ef563332f4605de6e82488025dc11a4f084d78a
C06 | sha | T5\cl1329_keyan10\a04\decision.json | 54e0595a182c6eaf421181dc0020d6c98133a1545eca50a49460b2963ecf534e
C07 | sha | T5\cl1329_keyan10\HP07_A03_DIAGNOSIS29_r4.md | 05b5461ea03e77c19e94e57bfa2b7239bd95e9930611972792b6fd3f5b2408b6
C08 | sha | T5\cl1329_keyan10\a04\OWNER.txt | 991d8671a299e1e1d0a03f401bf7e345974ff99fd41930f84a95004d946d8ada
C09 | sha | T5\cl1329_keyan10\a04\PRIORITY.txt | e3bb6ddf80112d2e70c24d79c10854616808652fa5e2a5ea7943845faff2aaef
C10 | sha | T5\cl1329_keyan11\SCHEDULE_RECEIPT_KEYAN11_HP07_A04_20261219_1418.md | 751815cbb97fa3365f6504793b646d95da8cef860c93f5731044a812ec904700
C11 | sha | T5\cl1329_keyan10\a04\hp29\bound24_r2.zip | 0db9c5d4a9bbe1036b69fa68deb4f8874784cb4394b4110b9bd2e70c49ddf280
C12 | sha | T5\cl1329_keyan10\a04\cpu_verify.tsv | 1a9d20f5ca28831bf6c90a930c6974c54ba4124cbc96e4cc94147fdc37ac0d92
C13 | sha | T5\cl1329_keyan10\a04\handover_check29.sh | 469dfcdada9ac3f13fe2af9e3460cd40a9a53da03adc23bdb33eff4faad54c9a
C14 | sha | T5\cl1329_hp_origin\a04\admin04.sh | 6a729861e2c7cef29df3335734e6cae1b907433fccb504cee76130a7f1c5d4c2
C15 | sha | T5\cl1329_keyan10\a04\handback29.sh | 92a363c3c00d267e2029828481b909d7679b5c35c148ccc5a2b07bccb1035fb8
C16 | sha | T5\cl1329_keyan10\HP07_A04_START29.md | e686fe410a77448a855596024952ac711462322e4c1f92b17912f7c6330d3558
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9876_10.4.42.241\meta.json | 87a89742d70d95772e7ef063e347a91b07592a3f4aecf380642452fb8e73970e
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9877_10.4.42.241\meta.json | 4103c5c64e2bd0b35ac60b3744d8531906897a8f4133556741546a37290245d2
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9878_10.4.42.241\meta.json | e63bf70b59966e1b4e9e83ce1db6e308ec951039aec561296a5192d02e338db1
```
