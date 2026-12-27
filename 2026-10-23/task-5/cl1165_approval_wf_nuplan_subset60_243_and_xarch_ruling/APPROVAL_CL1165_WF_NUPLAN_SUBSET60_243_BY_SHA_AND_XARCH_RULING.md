# 批准与裁定 CL1165：Wayformer nuPlan 在 243 上只跑 31 窗子集（按摘要批准）；跨架构的身份条件怎样处理；默认全部留在 142

Tier 2 - 判错的代价：一次尝试作废、243 的卡白等，或把两台机器算出的数当成一样；恢复途径：全程只用开发集输入、不读标签，可重做，分担另等我裁定 [N01]。
Action: approve T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py

写于 2026-12-14 01:56，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1160 回报的会话（Wayformer nuPlan 执行）[C01]。

SUPERSEDED-OK ssh_log.py 243 的连接工具一直是这一份，同目录里名字相近的文件是别的任务留下的副本，不用 [N01]。

转发即可执行 [N01]。**本件不批准：** wait60.py 的 full 入口与 finish；经 241 的中转；任何“可以分担”的说法；读标签或留出；删除或改名 243 上的任何文件；碰别人的或 NDPNet 的进程 [N01]。

## 0 我的判断

- 回报收下。摘要相符，回执通过 [C01]。停在架构这一点上停得对：没有复制、改名架构文件，没有回填 [C02]。
- 走查表与证据清单已出，没有挡批准的行 [C03][C04]。
- 生产是 aarch64、243 是 x86_64，这一点是你的报告，我没有另核 [C05]。

## 1 按摘要批准的东西

只批准 wait60.py 以 `--scope subset` 运行这一种用法，不带 `--approved-241-relay` [C06]。身份结果用实际摘要绑定，不填 pending [C07]。

| 文件 | SHA-256 | 依据 |
|---|---|---|
| wait60.py | 0282b22ba2c60c184f46d3e81ff506406ca1a6c94b709faf68c44dad796b5997 | [C06] |
| start60.py | 558101e867e65f92e11eeb4e6673cb976d9242a8433a69460e4bcf90eb621053 | [C08] |
| compare60.py | ab312f8b4cce1edc860b9bf7eb3fb4b3c1a48c9e4f2776bc992cb5d25acea55d | [C09] |
| put41.py | 62b941a5ef58d2009ca2fc8c83a8785ab15a9eb02a7be1ef61efd816a8eb491e | [C10] |
| decision60.json | 65545b831c306ddb5647d0b94a8d78e2194ca31908f6920d32129b05c10b866d | [C07] |

这四个脚本我读了全文 [C06][C08][C09][C10]。任何一个字节变了，本批准失效 [N01]。

## 2 起跑之前：一次只读连接，三项读数

脚本在登记之后才第一次碰 243，登记只有一次 [C11]。所以先用连接工具只读看三样，再决定起不起 [C12]：

1. 243 工作根下这五个名字现在都不存在：compare60.py、start60.py、loaded51.tsv、decision60.json、comparison60。传输是独占新建，已有同名就会失败 [C13]。**有任何一个在：不起，原样报我，不删不改名** [N01]。
2. start60.py 第 29 行那条查询在 243 上的输出：只有一行，且卡的编号就是脚本里写的那个 [C14]。**不是一行：不起，报我** [N01]。
3. NDPNet 08 那个进程在不在；在的话，它自己的日志显示到哪一步、按它已有的速度还要多久 [C15]。等待上限是 12 小时 [C16]。**估计 10 小时之内结束，或者已经不在：起。超过或估不出来：先不起，把读数报我** [N01]。

## 3 运行中的条件

- wait60.py 在 PC 上前台运行，不做成后台服务，不改它的参数 [C06]。
- 登记之后的任何停下（传输失败、远端非零退出、超时、连接中断）：原始输出原样报我，不第二次起，不在 243 上删除或改名 [N01]。
- 不读标签、不读留出；脚本自己拒绝这些路径 [C17]。

## 4 跨架构：身份条件怎样处理（现在定，在任何数值结果出来之前）

- X-1 是我在派发里加的条件，不是登记的量 [C18]。两种架构的机器码不可能逐字节相同，CL1160 第 2 节第二种情形要建的私有环境没有可对齐的目标 [C02][C19]。**不建私有环境。** X-1 对这条线记为“无法确立：架构不同”，照 CL1160 第 2 节第三种情形同样的办法处理：分担放行改以开发集正式账本全量逐位相同为准，并在跨机记录里披露 [C19]。
- **子集结果出来之后只有三条路，现在写死：**
  1. 三颗、两遍，对生产参照与彼此全部逐位相同：我再放开全量入口（那时你改身份分支的映射，我只审那一处差异），三颗各 2,915 窗全部逐位相同才谈分担 [N01]。
  2. 对生产参照有任何一位不同：243 不分担这条线的留出集账本，全部留在 142。差异的大小我原样报给负责人；容差只有负责人能签，我不替他定，也只在 142 一台赶不上 12-20 时才去问 [N01]。
  3. 243 自己两遍之间不同：243 退出这条线，不提容差 [N01]。
- 我在结果之前的估计：对生产参照逐位全同的可能约 0.15 [N01]。这次子集的用处是量出差异有多大，花的是 243 上几分钟的卡 [N01]。

## 5 默认方案与要你交回的

**默认：Wayformer nuPlan 留出集账本全部在 142 上做**，243 分担只是可能的加速 [N01]。

交回时一并报 [N01]：

- 六个统计块的原文、子集结论那一行、三项预读的原始输出、用时。
- 243 与生产机各是什么卡、什么驱动版本；从已有记录里取，取不到写“未知”。
- 142 一台做完三颗留出集账本大约要多少小时：用开发集正式账本三次已经量到的用时按窗数折算，写明是估计、用的哪份记录；并写 142 上排在它前面的作业。

## 6 我读了什么，没读什么

- 读了：回报正文全文、PLAN_X60 全文、四个脚本全文、离线演练输出的计数（50 行通过，0 行未过，脚本数的）、身份结果的顶层字段 [C01][C20][C21][C07]。
- 没读：test60.py、采集与核对脚本、逐文件表、扫描底单 [N01]。它们支撑 V-1 到 V-3 的数；这些数进入本件的只有“有确定不同的文件，且架构不同”这一点 [C02]。离线演练的每一行能不能在性质为假时失败，我没有逐行审 [N01]。
- 243 与 142 的现场都是你的报告，我没有核实 [N01]。

**停下来报的：** 第 2 节三项里任何一项不满足；登记之后的任何停下；要碰访问块之外的路径。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C22]。

```access
READ   | pc  | T5\cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling
READ   | pc  | T5\wayformer_posttraining_ports
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | 243 | /mnt/disk1/thsxw/cl1134_wf_xhost
```

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1160_W2_ARCH_AND_SUBSET_REVIEW.md | d4099f88a22dbc530892b9408e370f159e5f405e49613512f5267b7e874e3a5f
C02 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1160_W2_ARCH_AND_SUBSET_REVIEW.md | 27 | contains "libtorch_cpu.so"
C03 | sha | T5\cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling\WALK_CL1165_WF_NUPLAN_SUBSET60_243.md | 2384c0497e33f6d1cfac597b71594af91a71769f7422c4767891a38643bc8d44
C04 | sha | T5\cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling\EVIDENCE_CL1165_WF_NUPLAN_SUBSET60_243.md | 62802034975f6d31f894fe07c9c5e6df66e7489dfd7fbde1fb085c7c77603f6b
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1160_W2_ARCH_AND_SUBSET_REVIEW.md | 6 | contains "aarch64"
C06 | exec | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py | 0282b22ba2c60c184f46d3e81ff506406ca1a6c94b709faf68c44dad796b5997
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\decision60.json | 65545b831c306ddb5647d0b94a8d78e2194ca31908f6920d32129b05c10b866d
C08 | exec | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 558101e867e65f92e11eeb4e6673cb976d9242a8433a69460e4bcf90eb621053
C09 | exec | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | ab312f8b4cce1edc860b9bf7eb3fb4b3c1a48c9e4f2776bc992cb5d25acea55d
C10 | exec | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\put41.py | 62b941a5ef58d2009ca2fc8c83a8785ab15a9eb02a7be1ef61efd816a8eb491e
C11 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py | 131 | contains "lock(opt.scope).open('x')"
C12 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C13 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\put41.py | 33 | contains "with p.open('xb') as f:f.write(b)"
C14 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 29 | contains "--query-gpu=uuid,memory.free"
C15 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 17 | contains "'ndpnet' in fields[1].lower()"
C16 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py | 9 | contains "TIMEOUT=12*3600"
C17 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | 85 | contains "'labels','label','scores','truth','sealed','heldout','holdout'"
C18 | line | T5\cl1160_ruling_wf_nuplan_w2_production_file_digests_142\RULING_CL1160_WF_NUPLAN_W2_PRODUCTION_FILE_DIGESTS_142.md | 36 | contains "X-1 是我自己在派发里写的条件"
C19 | sha | T5\cl1160_ruling_wf_nuplan_w2_production_file_digests_142\RULING_CL1160_WF_NUPLAN_W2_PRODUCTION_FILE_DIGESTS_142.md | f208cce316a7e5c1e15eded2ffbae95c0d97ee257080477c715b8aa1e6e24114
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\PLAN_X60.md | 6d63f7da8397a3b5bb228db022b26cc365c8ee5b0fae467a6d3f31f2bf5ecbbe
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\testX60.txt | 902edea94e009e943367b9080c1e0ce14b593ae1404ad7485104e62bd13cab81
C22 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、估计、约束与未核事项
```
