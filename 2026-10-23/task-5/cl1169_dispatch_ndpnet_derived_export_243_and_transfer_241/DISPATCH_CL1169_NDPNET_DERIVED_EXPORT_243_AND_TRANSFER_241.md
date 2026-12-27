# 派发 CL1169：NDPNet 三颗主账在 243 上导出“前三十帧”派生件，经 NAS 传到 241 的 /home；08 主账交付收下

Tier 1 - 判错的代价：派生件错序或改了精度，读取时动作配不上，或到站字节与源不同；恢复途径：导出与传输都不读标签，源库不动，可从源库重新导出重传 [C01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-14 11:35，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 NDPNet 08 主账本终稿的 Codex 会话 [C02]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C03]

转发即可执行 [N01]。服务的论文句子：NDPNet 在 WOMD 上的主读数 [N01]。**本件不批准：** 读标签或真值；删除任何文件，包括 243 上的导出件和 NAS 上的中转件；占卡；改源库；改动 243 上现有的 NAS 挂载 [N01]。

## 0 交付把关

- 08 主账交付收下。摘要相符，旁件末行 PASS [C02]。正文我读了全文；事实表和文件清单只核了摘要、看了表头与三行的开头，没有逐列读 [C04][C05][N01]。
- 你报的：08 的退出文件 05:05:16、退出码 0、正式读回 PASS，三颗各 3,299,254 行 [C06][C07]。这与我 10:59 只读看到的文件时间一致 [C08]。所以 **243 上 NDPNet 08 的主账作业已全部结束**；11:15 你也报启动壳、写库和读回进程都不再匹配 [C09]。
- 你报没有 243 到 241 的实测传输路径 [C10]。路线在第 3 节定。

## 1 要做什么

1. 在 243 上从三颗主账各导出一份派生件，格式以读取线那一份为准 [C01]。导出程序、验收计划、小规模试导出都由你做；试导出过了接着做全量，不用再问我 [N01]。
2. 三颗都过了你自己的独立核对，就接着传到 241，不用先等我把关导出 [N01]。有一颗没过，那一颗不传，另两颗照传 [N01]。

格式我只摘两个数：每颗 3,299,254 行、每行 2,933 字节 [C11]；每颗 9,676,711,982 字节 [C12]。字段次序、切法、随附清单都读原文，不要按我的摘录写程序 [C01]。那一页写着 NDPNet 的实际库大小当时没有核 [C12]；你现在有实测，与那一页不符就停下报我 [N01]。

## 2 导出的性质

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C13] |
|---|---|---|---|
| T-1 | 每颗一个无头文件，行数与每行字节数符合格式件 [C11] | 接收端按固定行宽读 | 少写一行，核对报错 [N01] |
| T-2 | 逐模态各取前 30 帧的原字节，不是整块的前一半 [C01] | 登记量用的是每个模态的前三十帧 | 取整块前半的那种切法，逐窗摘要与独立从源库算的不同 [N01] |
| T-3 | 行序是窗口表原序加动作生成器原序，动作序号从零起连续 [C01] | 动作配对 | 调换两行，核对报错 [N01] |
| T-4 | 不转精度、不重排、不重新归一、不做坐标变换；分数保留原生值；派生件每行的切片字节等于源库对应字节 [C01] | 数值输入与整库相同 | 把一个双精度值按单精度重写，核对报错 [N01] |
| T-5 | 导出前后源库的字节数、整库摘要、回执摘要都等于你事实表里的值；源库以只读方式打开，不产生旁文件 [C04] | 源库不被导出改动 | 源库摘要与事实表不同，导出不开始 [N01] |

核对要独立于导出：由源库另算逐窗的键与切片摘要，再读回派生件比 [C01]。随附清单按格式件“随附”一句给齐 [C01]。

## 3 路线与落点

| 段 | 路径 |
|---|---|
| 243 导出 | `/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export/` [N01] |
| NAS 中转 | NAS 主机上本账号家目录下的 `ndpnet_densetnt_evalprep_20261203/cl1169_recv_relay/`；在 241 上看是 `/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1169_recv_relay/` [C14] |
| 241 落点 | `/home/thsxw/womd_recv_v1/ndpnet/`（本地盘，不是 NAS 挂载）[C15] |

- **243 上 NAS 的挂载是只读的**：我 10:59 看到的挂载命令带只读选项 [C08]。所以从 243 不能经那个挂载写 NAS [N01]。
- **定的路线：** 243 用 sftp 或 rsync 直接连 NAS 主机写中转目录，就是那个挂载自己连的同一台主机、同一个账号 [C08][N01]。241 再从自己的 NAS 挂载读到本地盘；DenseTNT 的三份昨夜就是经这个挂载到的 241 [C14][C16]。
- 现有的只读挂载不动，不重挂，不另建挂载 [N01]。
- **第 1 步先只读确认两件事，一起报我，不用等导出：** 243 能不能不输密码连上 NAS 主机；241 上那个挂载此刻可读 [N01]。连不上就停下报我，不要换别的路；我再定走电脑中转 [N01]。
- 243 那个挂载为什么是只读，我不知道 [N01]。我的判断是它不等于禁止本账号往自己的 NAS 家目录加新文件：118 与 133 的同一挂载是可写的，昨夜就写过 [C14][N01]。这一点我同时报给负责人；他若说是特意设的，我改路线 [N01]。

## 4 传输的性质

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C17] |
|---|---|---|---|
| X-1 | 241 落点上每个文件的 SHA-256 等于 243 上源文件的；摘要在 241 上对落点的文件算，不是对 NAS 上的算 [N01] | 到站字节与源相同 | 把落点一个文件改一个字节，核对报错 [N01] |
| X-2 | 每次往 241 的 `/home` 盘写之前读一次可用字节，不少于 460 GB 才写 [C18] | MTR 线在 241 上的起跑门与产物空间 | 给核对喂一个低于门的读数，不写 [N01] |
| X-3 | 不覆盖：目标处已有同名文件时，逐字节相同才接受，否则停；NAS 中转目录与 241 落点都适用 [N01] | 不毁掉已到站的件 | 目标处放一个不同的同名文件，停下 [N01] |
| X-4 | 拷贝在服务器的 tmux 里跑，脱离电脑上的会话，可续传，每个文件留一条回执 [N01] | 断线不从头来 | 中途结束自己的拷贝进程再续，结果摘要仍相同 [N01] |
| X-5 | 三份都到站并核过之后，最后才写 `LANDED_CL1169.json`：三份的文件名、字节数、SHA-256 与随附清单的摘要 [N01] | 读取线据此开始到站验收 | 有一份没核过时，这个文件不存在 [N01] |

## 5 约束

- 全程 nice 19，线程不超过 4，只用 CPU [N01]。
- 243 的卡上将有另一个会话的 NDPNet 重复前向（CL1167），和 Wayformer nuPlan 线的前台等待（CL1165、CL1168）[C19][C20]。都不碰，互不等待 [N01]。
- 提醒：Wayformer 那边的起跑脚本把本账号命令行里同时有 ndpnet 与 08 标记的进程算作占用 [C21]。你导出 08 时它会显示占用；现在它本来就因显存不够在等，不用为此改你的做法 [C20][N01]。
- 写每一颗之前读一次 243 的 `/mnt/disk1` 可用字节；低于 100 GB 停下报我。这个数只是“盘被别人写满”的提示线，现在可用约 2.9 TB [C09][N01]。
- 241 的落点根 `/home/thsxw/womd_recv_v1` 已存在，DenseTNT 的三份在它下面的另一个子目录，不碰 [C15][C16]。
- 请报 243 到 NAS、NAS 到 241 两段的实测速度 [N01]。

## 6 交付

验收计划（摘要在第一次运行前记下）、导出与核对与传输脚本及摘要、三份的源摘要与落点摘要、随附清单、每条必须失败情形的原始输出 [C13][C17]；243 与 241 盘余量的前后读数；用时 [N01]。第 1 步的两项确认先单独报 [N01]。交付后停下。

**停下来报的：** 源库摘要与事实表不同；独立核对有任何一窗不同；落点摘要与源不同；盘余量低于门；目标处已有不同的同名文件；连不上 NAS 主机；要碰访问块之外的路径。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C22]。

```access
READ   | pc  | T5\cl1169_dispatch_ndpnet_derived_export_243_and_transfer_241
READ   | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
WRITE  | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
WRITE  | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export
READ   | 241 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1169_recv_relay
WRITE  | 241 | /home/thsxw/womd_recv_v1/ndpnet
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\DELIVERY_NDP08_LEDGER_FINAL_20261214.md | a18dd274a46bc9da80f60e302699f41bea53b295731ae6efcd4789388b61a50c
C03 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\FACTS.tsv | 88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\FILES.tsv | 9da1da6bec204db8389c8811a3677a2d03be46218b8d7afd4bec8b4948831e01
C06 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\DELIVERY_NDP08_LEDGER_FINAL_20261214.md | 13 | contains "08 的退出文件修改时间为 2026-12-14 05:05:16，退出码 0"
C07 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\DELIVERY_NDP08_LEDGER_FINAL_20261214.md | 15 | contains "3,299,254 行"
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7662_10.4.42.243\stdout.txt | 95512b71a3633fb92b46012053057008618217ab2a0ef09239a3d6807a067e18
C09 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\DELIVERY_NDP08_LEDGER_FINAL_20261214.md | 43 | contains "08 的启动壳、写库和正式读回进程均未再匹配"
C10 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\DELIVERY_NDP08_LEDGER_FINAL_20261214.md | 45 | contains "未找到已实测的 243 到 241 账本传输路径或带宽"
C11 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | 13 | contains "每颗 3,299,254 行，每行 2,933 字节，无填充"
C12 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | 11 | contains "未核实际库大小和签收"
C13 | plan | CL1169.T-1:T-5
C14 | line | T5\cl1156_release_densetnt_derived_transfer_133_nas_241\RELEASE_CL1156_DENSETNT_DERIVED_TRANSFER_133_NAS_241.md | 28 | contains "/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay/"
C15 | line | T5\cl1156_release_densetnt_derived_transfer_133_nas_241\RELEASE_CL1156_DENSETNT_DERIVED_TRANSFER_133_NAS_241.md | 47 | contains "NDPNet 的三份以后放它下面另一个子目录"
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\DELIVERY_CL1153_CL1156_DENSETNT_DERIVED_20261214.md | 9dcb0763d658c5a4a63307c3e3beb246a169df354c95dd75384c293f2e849994
C17 | plan | CL1169.X-1:X-5
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 29 | contains "NEED_BYTES = 400_000_000_000"
C19 | sha | T5\cl1167_approval_118_ctrain_full_waiter_by_sha\APPROVAL_CL1167_118_CTRAIN_FULL_BY_SHA_AND_243_NDPNET_REPEAT.md | e4970d7774c4dd63b150129a4fa003b2205985428271c97c697d743d891b7455
C20 | sha | T5\cl1168_ruling_wf_nuplan_243_gate_stays_and_142_estimate_inputs\RULING_CL1168_WF_NUPLAN_243_GATE_STAYS_AND_142_ESTIMATE_INPUTS.md | 2e3cbebdff21e88671e21eefc3bc7f8bb8f7a0b0ee49f5fc48056539b80f3e86
C21 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 17 | contains "'ndpnet' in fields[1].lower()"
C22 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束、推断与未核事项
```
