# 给科研（11）与主线｜HP07-a02 已开 H，保留 241 互斥
Tier 1 - 这是实际启动及预记回执，错当释放将导致冲突，错当通过将造成误报。
Action: none

台北 2026-12-19，CL635，v6。**12:02:50 发令，12:03:01 已观察到首个 H 文件打开。** 由科研（10）在 241 独立进程受理，原保管端执行，CL253 供核。服务器独立运行，客户端断网无需补发。以本件替代此前准备状态。无评分、无 Q6。[C02][C04][C09][C10][C12][C17][C18]

## 真实进度 [C13][C14][C18][C19]

- 订单与站点占位一致。12:02:51 已预记，12:02:54 隔离双端握手完成。外层 2373652，受理父进程 2373660，原保管端 2373678，隔离客端在宿主显示 2373687。[C18][C19]
- 12:03:37 按原文对账，原号、两份预记、清单、授权、计划、订单及入场摘要串联一致。预记 H 15 项共 24,104 成员，配对权重三项。intent、first.fd 均存在。首次打开凭据先于内容摘要核验，不能作为整件通过或全部读完的依据。[C08][C14][C18][C19][C20]
- 此时受理父进程仍在，无 stop、cpu.closed、三颗权重租约、CL253 成功供核、关闭或退出。H 三颗 CPU 全部通过且实际资源复核通过才接权重和 GPU。后续须按原进程的真实回执区分 CPU、前向、签收及资源交还。不得因 GPU 暂时空闲而在本号期间并发新 K6。[C03][C04][C05][C06][C08][C18][C19][C20][C21]

## 占用与历史 [C01][C02][C03][C04]

本组连续时段从 12 月 19 日 12:02:50 至 12 月 22 日 13:02:50，含 72 小时计划和 1 小时入场余量。实际交还依关闭凭据判断。主存 108 GiB，另计并发 4 GiB，净显存 27 GiB，扣除预留后有效盘额 4 GiB。原保管端与 CL253 无其他增量承诺。团队排程不能排除其他账号临时占用。MTR 已交还资源，科学判读仍待查。设备、环境和输入未见已知共性冲突，无法完整核实内核故障史。[C04][C05][C06][C09][C11][C18][C22][C23][C24]

a01 按失败单独对账，保留预记及退出。其挂载可能已触及路径，未进入业务读取。a02 依据负责人批准独立受理，跨两号每项内容仍至多读取一次。隔离入口改为仅对子进程设私有挂载传播，保留全部原核验。空目录和设备挂载的双端握手通过，原保管端安装 18 件并逐件回读。共享账号下不能技术排除同账号改写记录；实际使用的内容仍逐件核验历史摘要。异常锁停，不自行重试。[C01][C02][C05][C06][C07][C08][C15][C16]

```claims
C01 | sha | T5\cl1329_keyan10\HP07_LOCK29_r2.md | 3b3e9ef18872d5a1a6007800f0e6ec310ba06e0998d675428cbaa7359a5297ab
C02 | sha | T5\cl1329_keyan10\a02\OWNER.txt | 9f5e73d2ebd198fa44fd2928f441e83c505556c04e8905869730ae65604497a3
C03 | sha | T5\cl_mainline_next_keyan11_k6_20261219\NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md | a37a19c0a767d20ebefab6e5ebf34862bab4ac6448df31c419393342886562ea
C04 | sha | T5\cl1329_keyan10\a02\decision.json | 0c7936ed158544a4b70201bcadb5a5768474264ee56d4a5b019c895dd3dea586
C05 | sha | T5\cl1329_hp_origin\a02\holder29.json | 4c090037667771b67c6c705fe5e443190bc8a9410755b7039b760cafaafff8f1
C06 | sha | T5\cl1329_hp_combo\a02\review29.txt | 673afb46425ad1153ac52a6929ef0101134f457614c167569eea9a3edae5a163
C07 | sha | T5\cl1329_keyan10\a02\hp29\FILES.tsv | c56f9aa4545049d1936de49634dc053da1f90db2733b7486a7c5172b7b77bedf
C08 | sha | T5\cl1329_keyan10\a02\hp29\bound24_r2.zip | f7ec26220805edc514cfed96fe5c11e042a7d7b7c6d1472700921c315107e202
C09 | sha | T5\cl1329_keyan10\a02\parent29.py | af2eb19f6ca6fa159c7a03c0d97f3ffde9d6aa1da1f5daa591c5adb9dfb7d3ea
C10 | sha | T5\cl1329_keyan10\a02\receive29.py | d561c25c6f677efe9c624c1e28d52bff8070add7f783c269dd520878d112daba
C11 | sha | T5\cl1329_keyan10\a02\schedule29.py | 671bc20c73737b052b8496df59cc47f9203b1f438aa01f6f25097f87fb2ad1fd
C12 | sha | T5\cl1329_keyan10\a02\one29.sh | 9fb1845ddc498195b07f641c4da4c73e9bb077bb5851bcc68e6cb8b9d3e49421
C13 | sha | T5\cl1329_keyan10\a02\status29.sh | 5eb4689f42d8e105a19025a6642700bcf16dbb3fb3c14f338d5fa9b20adfa68a
C14 | sha | T5\cl1329_keyan10\a02\audit29.sh | 36ea6b1b1e9e47ecf3ab2a098806ffa6d0d1e506d94428a92e424eb2cf584d3d
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9841_10.4.42.241\stdout.txt | a9a3e2e9d7e1729fa77b1138bd3eb593ba4bcd0f9af485eb2f0d85e155a5bd22
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9842_10.4.42.241\stdout.txt | 6d250ada93ec5d9202a08b787ab8c66fb7f449435873ec89fff9f75034770943
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9843_10.4.42.241\stdout.txt | 05031dd6284839786ab0cb1f7b1c623fd6b740d9b8bb94631b5e1efcc3417a69
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9844_10.4.42.241\stdout.txt | 7e5e179c812cb6f6ee234d179262e2122ddd25576267866fd4a9c1c562cfba91
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9845_10.4.42.241\stdout.txt | 4cb0d2e7509218ffef4f8d72fca790a938b279cd38538a83380c92f52797a8af
C20 | sha | T5\cl1329_keyan10\a02\hp29\registry24.py | 53115a5b0fe2850135af8709e9f78309cd615cabee368a2eabaadf3b92c41b50
C21 | sha | T5\cl1329_keyan10\a02\hp29\split24.py | 0ec83065bab0e5fbeb807dea8c93289a307ddebd1c90418ba62c9dd1a7ccd6be
C22 | sha | T5\cl1329_hp_origin\a02\environment29_r2.json | a36fb9b262e78c9f0e02991ade03e2212d6c11718e98702ba79f3fe0e3e65e1b
C23 | sha | T5\cl1329_hp_origin\a02\device29_r2.json | 774b32b5446fa9262cfa9e618c540ca884e46f6363f3ec0c80cc5da2f077d0e4
C24 | sha | T5\cl1329_hp_origin\a02\inputs_evidence29_r2.json | 40b9ed5230dfe800ddb95d966316d942ed07ce21bec73fbe39433f8a82b030b3
```
