# HP07 尚无新增正式数字，a03 已开 H，三颗 CPU 核验待收
Tier 1 - 混淆原件计次、三颗核验与 GPU 交还会导致误发。按状态分开记录。
Action: none

台北 2026-12-19，CL635，v6。本件替代同名初版。**HP07-a03 运行已启动，仍在 H 阶段。** 负责人批准后继号，科研（10）在 241 受理，原端执行，CL253 供核。原两号永久保留失败账，不补成功，三号合计每个 H 成员至多两次，三权重各至多一次。仅准无标签核验和配对，不得评分、开 Q6 或自动重试。[C01][C02][C09][C10][C18][C19][C20][C23]

## a02 确认的故障与证据缺口 [C03][C04][C05][C06]

- 原端已核实 24,104 对 CONSUME 和 OK，计划次序及摘要链错误零，H 账没有 CLOSED。外层另存 stop。客端退出 80，协调外层退出 1，无 cpu.closed 和权重租约。保留计次及摘要，内存投影随父子结束消失，记录无法重建投影。[C03][C04][C06][C23]
- 监督端留存的固定错误位置为 hp07_fd.receive 第 56 行。已经握手，无首个租约，在等首个 AUTH 帧时接收长度或截断检查未过。没有保存收取字节数或标志，不能认定网络故障。未获客端原始异常位置。父端先派生三颗后顺收，早期错误可延迟暴露，无法指定某颗出错或声称仅末颗需要补核。[C03][C04][C05][C06]
- a03 保留科学计算和原核验，补充受限阶段、代码位置、异常类别、单调时间和等待状态。合成窗口验证了历史菜单构造、三进程身份及控制帧，注入故障可区分子端异常、父端收信失败及清理。此为局部合成核验，无法证明 a02 首因已消除。异常限原域核固定记录，不回传输入或异常正文。[C07][C08][C10][C11][C24][C25][C26]

## a03 已实收的进度 [C12][C13][C14][C15][C16][C17][C18][C19][C20][C21]

- 被动安装 18 件回读一致，旧号锁链和空卡检查通过。12:53:40 显存空闲 32,135 MiB，主存可用 127,414,829,056 字节。连续订单按 72 小时另留入场 1 小时，主存预算 108 GiB，另留 4 GiB 并发余量，GPU 净额 27 GiB，有效盘额 4 GiB。项目内互斥，未取得校级独占，不能保证外部负载恒定。MTR 资源交还与科学验收分开，K6 保持互斥。[C09][C10][C13][C14][C15][C16][C19]
- 12:54:33 单次发令。原订单与占位一致。12:54:34 完成预记，12:54:36 完成握手。外层 2881340，受理父端 2881348，原保管端 2881367，隔离客端在宿主显示 2881374。12:54:37 已见 first.fd。[C17][C18][C19][C20]
- 12:54:44 按原文核实两份预记、H 15 项共 24,104 成员、配对 3 个权重、订单和入场摘要。父端在，未见 stop、三颗总收口、租约、退出、结算或交还。首开不代表整件核完。后续只凭实际记录报告，三颗全部通过且设备复核通过才按序接卡。服务器自主运行，禁止另发。已留行政状态脚本，不作重复签发入口。[C19][C20][C21][C22]

12:56:01 行政查询核对原进程身份，此时 H.events 已写至 306,381 字节。无停止、退出、故障标记、CPU 收口或权重租约。GPU0 无计算进程。上一号从首开到 H 账最后变更约 36 分钟，若同速，本号约 13:31 到达相近读取位置。此为检查时点参考，不能承诺 CPU 通过、接卡或出数时间。继续保留原排程互斥，须真实交还再接续。[C03][C09][C16][C19][C20][C22][C27]

```claims
C01 | sha | T5\cl1329_keyan10\HP07_RECOVERY29_r2.md | 8bd4ff08abfe401317041dfeaae37e09fd894fded067753b81a742c33e86241e
C02 | sha | T5\cl1329_keyan10\a03\OWNER.txt | 44e0f4332cb846279ab2f1fbd63cfe89f9bbbf0f3def79365bfbf892c60cf3da
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9851_10.4.42.241\stdout.txt | 64e26aac0d9ade02301c441d3758284d0d36bbab819b8ffcc1fcdcacaaab2e43
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9852_10.4.42.241\stdout.txt | 15c0e421f59143e79c404468cd646ceea4c6b7dfa6f12e5b48176a09aaf2aaf4
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9853_10.4.42.241\stdout.txt | ee96c52a7a713f2dc557123796743cb8247fb21d47d41bc2ed62dc109d2aea4e
C06 | sha | T5\cl1329_keyan10\a02\hp29\bound24_r2.zip | f7ec26220805edc514cfed96fe5c11e042a7d7b7c6d1472700921c315107e202
C07 | sha | T5\cl1329_keyan10\a03\hp29\bound24_r2.zip | 78d9ae1b477bcd1f8f5418cf71207983836ad58f56e9e13f1a9660c1310c1fa0
C08 | sha | T5\cl1329_hp_origin\a03\bound.diff | 6f34ec69bfab74344d9ea081ecacc6c336bed2f214170158d0dace85ce1e4576
C09 | sha | T5\cl1329_hp_origin\a03\holder29.json | 319cd247516446723e2cbfcff6e541b27b62f086bb69e8acec7930161c525425
C10 | sha | T5\cl1329_hp_combo\a03\review29.txt | 7bdb095bffdba0653ba80077310cde490e87644a14dd53433c1f28b7c1300215
C11 | sha | T5\cl1329_keyan10\a03\local_receipts.txt | eedc384483f333393ed026ec71408bbd26f8cb3e79c46a6ba119a67b73879e85
C12 | sha | T5\cl1329_keyan10\a03\hp29\FILES.tsv | 67caa4a0f5cf95b4bd426c15bab0459e03794a97afd8c7630348b30786b7bf0a
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9854_10.4.42.241\stdout.txt | d3769a796ecd772f5975a48742c58fbb986b39dbb35d93f44ede7cada223b7c5
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9855_10.4.42.241\stdout.txt | a5d010a242fa3d33fde7fb74b68388a8769136913b4b31aec87f64b44fef2337
C15 | sha | T5\cl1329_keyan10\a03\parent29.py | 63457bb4814bd355afb05a4cf5d70e5b0cc85cb633c7016425ef5cda11f10b34
C16 | sha | T5\cl1329_keyan10\a03\decision.json | a0e525bf724781ff93ea8e37efcce0f8f4e647200f54d6d6d666d5c4eb72c7e1
C17 | sha | T5\cl1329_keyan10\a03\one29.sh | 685bc9cb4244ec70b1f73c90f56044cae743623e2afa81cf5b43575e9c8674b9
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9856_10.4.42.241\stdout.txt | 41f13789b5bb16a1e5d41b6a23ca7f03b8dd9d14924de550bde92bd063f53918
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9857_10.4.42.241\stdout.txt | 61faab4f83f5259fa7214b12f15747c3e6a1d2ab17897f7a3b1593742d974740
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9858_10.4.42.241\stdout.txt | 090e51948258f06b975b947277d6265ed737734e9a41a4050da4503a0b19a754
C21 | sha | T5\cl1329_keyan10\a03\audit29.sh | 547ee49e47f4786ee115b8a153125b0d24e8372533804f744223d74e79bacfc9
C22 | sha | T5\cl1329_keyan10\a03\progress29.sh | 5def8172ed4b23a5c37871d442a692d6c74ca015b4534f3b0561032886c878ad
C23 | sha | T5\cl1329_hp_origin\a03\lock_chain03.json | a085199da438f78553417e5d9bc4af5a0aadb891a2cf0d08e63fcbee35cae8fa
C24 | sha | T5\cl1329_keyan10\a03\synthetic.py | feeb8e7d293d75e7b57b55172d93421e7b67713cbd57a2fe03b0fb1ac88dc57e
C25 | sha | T5\cl1329_keyan10\a03\fault.py | b129d75da04aeb4f1267fe98091c0cace48e9740477ea73feefb9389d2de0615
C26 | sha | T5\cl1329_keyan10\a03\verify_order29.py | b9e24649f542a052fbeeda90e506218d53b90bda47af3b0fdbc5aff061b27da3
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9859_10.4.42.241\stdout.txt | 28dc2ab5d4b3bc51e70a94a9f7d28b57ad07297093fa08fed8450cb78740f3c6
```
