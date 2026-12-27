# HP07-a01 受理后异常锁停及后继号范围
Tier 3 - 原号已预记，复用会混淆计次。异常证据永久保留。
Action: none
Kind: supplement

台北 2026-12-19，CL635，v6。**a01 已受理，H 未读，无科学结果。** 本件取代 11:34 准备状态。科研（10）已在 241 独立进程落实连续排程、有效额度、共性故障核查与原端、CL253 的并发安排。MTR 资源已交还，科学仍待查，未获完整内核故障史。团队内互斥，未取得校级独占预约。[C01][C04][C05][C06][C07][C08]

11:52:25 下单，计划运行 72 小时另留入场 1 小时，作业主存 108 GiB、额外并发 4 GiB、净显存 27 GiB、有效盘额 4 GiB。11:52:26 完成预记。事后对账核实 P 和 PA 原文、身份、订单、前后摘要和全部 18 项与原计划相符，H 15 项和权重 3 项。11:52:29 隔离客端退出 80，协调外层退出 1，未形成握手绑定、运行目录、三颗租约或 CL253 成功供核。11:57:34 四个原 PID 均不在，GPU0 无计算 PID，空闲 32,135 MiB。未生成正常关闭凭据，保留 K6 互斥。[C05][C08][C09][C11][C13][C15][C16]

原端和 CL253 按绑定代码核清，可能已接触 H 路径并只读挂载，未到业务读取、权重打开或前向。原入口将多种异常合并为退出 80，无法唯一定位。此前合成验证只到预记前。241 独立空目录复现原启动下 26 条 master 标记会被 hp07_fd.mounts 拒绝。普通用户先隔离本次子进程的挂载传播，再走原启动，两种传播标记均为 0，双端身份、权限、视图和解释器核符。未挂研究件或 GPU，未验证正式全链。[C09][C10][C12][C14][C16]

## 后继号的次数与范围 [C01][C02]

1. 保留 a01 全部预记、原锁、异常与退出，按失败单独结账，不补成功。允许以独立后继号 HP07-a02 重新受理和逐件预记一次，允许再次定位及只读挂载原 H 路径。两号合计业务内容读取仍按原次数，每项至多一次。[C02][C03][C11]
2. 仅把原 HP07 的 241 受理、实际字节核验、MTR 交还替代科学通过、H 与全菜单配对条件延续到该后继号。保留同账户证据限制。互斥连续转接至后继关闭，若不续则按失败交还。新根、新订单，差异复核和无数据隔离验证通过，临场重核空卡、时段、额度、并发及共性故障，直接按原角色一次执行。三颗 CPU 全过方接权重和 GPU。无评分、无 Q6、无自动重试。[C01][C02][C03][C04]

```claims
C01 | sha | T5\cl_mainline_next_keyan11_k6_20261219\NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md | a37a19c0a767d20ebefab6e5ebf34862bab4ac6448df31c419393342886562ea
C02 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C03 | sha | T5\cl1321_keyan10\OWNER_HP_BYTES_CL1321.txt | 2441bfab72f3310e7d4eb49bbd8389ba9a1da5480fcc4012ddb945bde0c09d1c
C04 | sha | T5\cl1324_keyan10\OWNER_HP24.txt | aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d
C05 | sha | T5\cl1329_keyan10\decision.json | 623c466be8274e9f88f44c9dd49e43a0b418786fc468a5022c5f7f4931b9ebc3
C06 | sha | T5\cl1329_hp_origin\holder29.json | ee53a49236ab348612d853a969d105aab86090af86cfdc6078d8bff2cf190320
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9835_10.4.42.241\stdout.txt | 24348a52e5b5f739db2fbb8ae9d3c7dab0be368cecb5d90414eeec8a182564aa
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9836_10.4.42.241\stdout.txt | 1bffffca34dca6208cb988502a1a23503c8a4f8497a21b6083bc6e0cf7ff7bcc
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9837_10.4.42.241\stdout.txt | 729f5744732d74eaa6a0ff84ce5a91d55b7e68d1b98b3d6c5a5f7680d8f7dd3e
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9839_10.4.42.241\stdout.txt | 637075809ad6db431edacee82e1a9e5af306bc65b6ae382012305e6c147cd188
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9840_10.4.42.241\stdout.txt | b8db54d437ef4e79db9d78c86e878a411e8bb19313313b2cd6f901b5f76e9ed8
C12 | sha | T5\cl1329_keyan10\private29.sh | 1912c294e26a3504cc3a1e9109bbce821edc303a4572d5b48ec54d570887e2b6
C13 | sha | T5\cl1329_keyan10\audit29.sh | d51c8f86e2f06a7a0c7b79fdd0d2a4b67623b2056228a04bfccdbfa8db568505
C14 | sha | T5\cl1329_keyan10\hp29\bound24_r2.zip | 507e6421aa5f2d09f1f5a4c4cb61561b67eb68f41e7de17fb7fc512fdcf4291f
C15 | sha | T5\cl1329_keyan10\hp29\registry24.py | 4214bfd7b4b0e39b78aba056e4447587cd512173b0d69fa58517755c6fddccfc
C16 | sha | T5\cl1329_keyan10\hp29\split24.py | c37edea1a79c7a92766f63961beee75d7a248f5ac1f324a6320412ecf1346ff6
```
