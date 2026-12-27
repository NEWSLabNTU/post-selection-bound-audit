# 派发 CL1153：DenseTNT 三颗主账在 133 上导出“前三十帧”派生件；传输等你报完路径再放行

Tier 1 - 判错的代价：派生件错序或改了精度，读取时动作配不上；恢复途径：导出不读标签，源库不动，可从源库重新导出 [C01]。
Action: run T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py

写于 2026-12-14 00:53，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 DenseTNT 输入清单的会话（NDPNet 和 DenseTNT 执行）[C02]。

转发即可执行 [N01]。服务的论文句子：DenseTNT 在 WOMD 上的主读数 [N01]。这件事与你手上 118 的两件不抢卡：它只用 133 的 CPU [N01]。

**本件不批准：** 把派生件写到 NAS 或 241；读标签或真值；删除任何文件；碰 133 卡上的进程；改源库 [N01]。

## 0 要做什么

读取线已定接收格式 [C01]。按它在 133 上从三颗主账各导出一份派生件，放在 133 的 `/mnt/p5plus`。导出程序、验收计划、小规模试导出都由你做；试导出过了接着做全量，不用再问我 [N01]。

格式以读取线那一份为准，我这里只摘两个数：每颗 3,299,254 行、每行 2,933 字节 [C03]；每颗 9,676,711,982 字节 [C04]。其余字段次序、切法、随附清单都读原文，不要按我的摘录写程序 [C01]。

## 1 性质

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C05] |
|---|---|---|---|
| T-1 | 每颗一个无头文件，行数与每行字节数符合格式件 [C03] | 接收端按固定行宽读 | 少写一行，核对报错 [N01] |
| T-2 | 逐模态各取前 30 帧的原字节，不是整块的前一半 [C01] | 登记量用的是每个模态的前三十帧 | 取整块前半的那种切法，逐窗摘要与独立从源库算的不同 [N01] |
| T-3 | 行序是窗口表原序加动作生成器原序，动作序号从零起连续 [C01] | 动作配对 | 调换两行，核对报错 [N01] |
| T-4 | 不转精度、不重排、不重新归一、不做坐标变换；派生件每行的切片字节等于源库对应字节 [C01] | 数值输入与整库相同 | 把一个双精度值按单精度重写，核对报错 [N01] |
| T-5 | 导出前后源库的字节数、整库摘要、回执摘要都等于你在输入清单里报的值；源库以只读方式打开，不产生旁文件 [C02] | 源库不被导出改动 | 源库摘要与清单不同，导出不开始 [N01] |

核对要独立于导出：由源库另算逐窗的键与切片摘要，再读回派生件比 [C01]。随附清单按格式件“随附”一句给齐 [C01]。

## 2 约束

- 落点：`/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/cl1153_recv_export/`。不落系统盘 [C06]。
- 写每一颗之前读一次 `/mnt/p5plus` 的可用字节，12-13 晚的读数是 61,207,379,968 [C07]。三颗写完后余量会低于 10 GB 就停下报我；这个数取自你自己判为不建议的那个余量 [C08]。
- 08 的主账在系统盘上，只读 [C06]。
- 全程 nice 19，线程不超过 4。133 的卡上有 MTR 的队列在跑，不碰 [N01]。
- 代码用 133 工具的 deploy 方式送到上面的落点目录，运行用 run 方式 [C09]。

## 3 第 1 步请同时报我（不用等导出做完）

1. 你记录的那条 NAS 中转路：133 上与 241 上的挂载路径各是什么，出自哪份记录 [C02]。
2. 241 的 `/home` 盘与 `/mnt/evo` 盘此刻的可用字节（只读）[N01]。
3. 全量导出三颗估计多久 [N01]。

我拿到 1 和 2 就发传输的放行。241 的落点已定为 `/home/thsxw/womd_recv_v1/densetnt/`，写前门是 `/home` 盘可用不少于 460 GB；到站验收由读取线做 [N01]。

## 4 交付

验收计划（摘要在第一次运行前记下）、导出与核对脚本及摘要、三颗各自的派生件摘要与随附清单、每条必须失败情形的原始输出 [C05]；133 盘余量的前后读数 [N01]。交付后停下。

**停下来报的：** 源库摘要与清单不同；独立核对有任何一窗不同；盘余量不够；要碰访问块之外的路径。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C10]。

```access
READ   | pc  | T5\cl1153_dispatch_densetnt_derived_export_on_133
READ   | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\*
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\*
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 133 | /var/tmp/thsxw_dense08_root_20261211
WRITE  | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/cl1153_recv_export
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\DELIVERY_CL1118_A_DENSETNT_INPUTS_20261213.md | e8e254020d54166381a4282475c4c64efebe5df9fb27514f243525dfe3609509
C03 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | 13 | contains "每颗 3,299,254 行，每行 2,933 字节，无填充"
C04 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | 10 | contains "9,676,711,982"
C05 | plan | CL1153.T-1:T-5
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\DELIVERY_CL1118_A_DENSETNT_INPUTS_20261213.md | 26 | contains "/var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_20261008/"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\DELIVERY_CL1118_A_DENSETNT_INPUTS_20261213.md | 86 | contains "61,207,379,968"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\DELIVERY_CL1118_A_DENSETNT_INPUTS_20261213.md | 90 | contains "只剩约 10.2 GB"
C09 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 7e58ad31a40ccf432bf16f47840a571e331dd29cd24eef2aa10d868ee5ddfe3c
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束与未核事项
```