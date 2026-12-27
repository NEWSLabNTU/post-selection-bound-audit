# 派发 CL1118：三条账本线各交一次 WOMD 读取要的无标签件与身份事实（只读）——MTR 线先交噪声账本齐备表

Tier 1 - 判错的代价：读取线拿到不全或身份不对的输入，放行前的正对照白做一轮；恢复途径：本件全是只读，可以重交 [N01]。
Action: read-only

写于 2026-12-13 21:47，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件取代同目录未交出的首稿 DISPATCH_CL1118_WOMD_LABEL_FREE_INPUTS_THREE_LINES.md（提交门不认首稿里一个说明标签的类别而拒绝，回执保留；正文、访问块与各条要求未改）[N01]。
本件有三个收件会话，各做自己那一节，别的节不用做 [N01]：
- 甲节：交付过 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md` 的会话（DenseTNT 账本线）[C01]。
- 乙节：交付过 `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1073_NDP_DETERMINISM.md` 的会话（NDPNet 账本线）[C02]。
- 丙节：交付过 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\REPORT_SHARED_ROWS_133_139_20261213.md` 的会话（MTR WOMD 线）[C03]。

转发即可执行。本件不含读真值、读评估标签、停任何进程、在服务器账本目录里写任何东西的授权 [N01]。

## 0 为什么做

- 负责人 12-13 21:09 定：有检查点的五块先做完，其中三块是 DenseTNT、NDPNet、MTR 的 WOMD 读数 [C04]。
- 读取线已在 PC 合成输入上把主读取程序走通，交了两份收件清单 [C05][C06][C07]。我已接受 [C08]。现在卡在收件 [N01]。
- 允许用子代理和工作流。代理的结论要由保存下来的脚本重新推出才能写进交付；交付附代理工具调用的范围记录 [N01]。

## 1 三节共同的约束

- 全部只读。打开账本库用只读且不产生旁文件的方式；账本目录里不新增任何文件 [N01]。
- 整库摘要是长时间的读盘。用 nice 19，不用 idle 这一档的 I/O 级别；同机有主线任务在跑时照做，但把起止时刻写进交付 [N01]。
- 不给任何进程发信号；不用 sudo；不动别人的进程 [N01]。
- 清单里写的位置出自当时的启动文件，是当时的安排 [C06][C09]。实际位置不同就照实际的报，并写明依据的记录；不要因为位置不同停下 [N01]。
- 各线自己的 SSH 记录工具照旧写它自己的记录目录，本件的访问块没有逐个列出 [N01]。
- 身份事实由你的检查脚本从文件读出并打印实测值；我只写要哪些，不写应当是多少 [N02]。
- 交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C10]。
- **工程问题** [N01]：连接、路径、工具、脚本的毛病自己修了接着做，逐次列出。停下来报的只有：要碰评估标签或受禁目录；要在账本目录里写东西才能完成；发现账本文件与你已交付的摘要不一致。

## 2 甲节：DenseTNT（133）

依据读取线的 DenseTNT 清单 [C09]。逐项回报实测值 [N01]：

| 编号 | 要的 | 用途 |
|---|---|---|
| D-1 | 三颗主账各自的库文件字节数、行数、整库 SHA-256；回执原件拷到 PC 及其 SHA-256；读回签收记录的位置与摘要 | 读取前逐颗绑定 [N02] |
| D-2 | 08 实际用的输入根与其窗口表的摘要 | 清单写“08 实际输入根待回执” [C11] |
| D-3 | 历史包现在在哪、总大小、描述符与摘要；K31 特征表若已有，同报 | 清单写“历史包现存位置及 K31 特征表待交” [C12] |
| D-4 | 初始名单、排除表、缓存名单三者的身份与排除原因的出处 | 清单写“需实际排除表与原生前全集绑定” [C13] |
| D-5 | 源端可用空间；本线已有记录里从 133 到 241 的传输路径与实测带宽，没有记录就写没有 | 排传输 [N02] |

不做：不制作传输件，不往 241 传。传输的格式与目的根我另发 [N01]。

## 3 乙节：NDPNet（243）

依据读取线的 NDPNet 清单 [C06]。

| 编号 | 要的 | 用途 |
|---|---|---|
| N-1 | 06、07 两颗主账：库文件字节数、行数、整库 SHA-256；回执原件拷到 PC 及其 SHA-256；实际落点与启动稿是否一致 | 同 D-1 [N02] |
| N-2 | 08 主账：进程退出后做同样的事；退出之前先报进度，不读正在写的库做摘要 | 08 当时还在算 [C14] |
| N-3 | 三颗各自的全部 S0 行抽成无标签件，落在 PC：十三列原样，另交建表语句、元数据、抽取脚本摘要、源库与回执摘要、抽取行数、抽取件摘要 | 清单第 23 行；NDPNet 的原生分数约定要逐颗核 [C15] |
| N-4 | 逐颗的窗口表、历史包位置与摘要；适配器摘要（清单记 06 与另两颗不同） | 清单 MENU、HIST 两行 [C06] |
| N-5 | 源端可用空间；从 243 到 241 的传输路径记录 | 排传输 [N02] |

N-3 的落点：243 上不在账本目录里写。能直接流到 PC 就流到 PC；必须在 243 落临时文件时，放在本线已有的自有目录，在交付里写明路径，用完留着不删 [N01]。
N-3 不新增前向，不读评估标签 [C15]。

## 4 丙节：MTR（241、139、133）

**先交 M-0，它不用连服务器也能先给一版** [N01]。

| 编号 | 要的 | 用途 |
|---|---|---|
| M-0 | 噪声账本齐备表：按颗（06、07、08）、按登记的噪声项逐行——N1、N1b、N2 各幅值的读数子集，曲线各幅值——写已算完、在算、未排、不在计划内，各自的账本位置与结束估计；共用表 80 行各对应哪一行；证书三套各自的状态 | 已签附录写每颗一次读取，原生、策略、噪声在同一进程里 [C16]。噪声账本齐不齐决定 MTR 这一格的最早读数，也决定要不要请负责人改登记 [C08] |
| M-1 | 清单 L06、L07、L08：四件与分片目录是否就位，四件摘要对你那张正式账本表；分片个数与总字节 | 清单前三行 [C07][C17] |
| M-2 | 真实分片头：正式根里任取一窗，给窗口键、分片 SHA-256、全部字段名、形状、类型，含 side_json 字节数组的头；不带预测值。版本不同的每版一份 | 清单 HEAD 行 [C18] |
| M-3 | 08 的两部合并实例：两部各自的身份、覆盖范围、合并回执 | 读取线写“合并实例未验” [C19] |
| M-4 | 输入名单三件（INPUT.json、SELECTION.json、BUILD_RECEIPT.json）与逐窗历史件的实际根与摘要 | 清单 MENU 行 [C07] |
| M-5 | 顺序对照账本的根与回执，没有就写没有 | 清单 O 行 [C07] |

M-0 的口径：登记的噪声项以已签文本为准，你列的是你这条线实际排了和算了的；两边对不上的地方照实列出，不要替我判断够不够 [N01]。
133、139 上正在跑的队列不要为本件停或让 [N01]。

## 5 要交的

每条线一份交付，放在访问块里写给它的 PC 目录下：事实表（每行实测值与出处）、拷回的回执与头文件、检查脚本与原始输出、自行修复清单 [N01]。
先后：丙节 M-0 最先；其余各节哪项先好先交哪项，可以分两次交 [N01]。

## 6 我读了什么

- 读了：读取线两份报告与两份清单；DenseTNT 清单；已签 MTR 文本的相关各行；MTR 正式账本表；MTR 线的共用表回报首 30 行 [C05][C06][C07][C09][C16][C17][C03]。
- 没读：三条线各自的生产脚本与读回工具；243、133、139、241 的任何现场记录；NDPNet 的确定性报告正文这次没有重读 [N01]。所以上面没有写任何应当的行数、字节数或摘要 [N01]。

```access
READ   | pc  | T5\cl1118_dispatch_womd_label_free_inputs_three_lines
READ   | pc  | T5\cl436_womd_reader_implementation\k31_cl1027
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ   | pc  | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\*
WRITE  | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\*
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\*
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 133 | /var/tmp/thsxw_dense08_root_20261211
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
READ   | 241 | /home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal
READ   | 139 | /var/tmp/thsxw_mtr_womd07_139_20261210/production/formal
READ   | 139 | /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal
FORBID | 142 | *
FORBID | 118 | *
```

访问块说明 [N01]：243 上 07 的目录在启动稿里写的是家目录下的相对位置，我按清单里同机另一条路径的家目录写成了绝对路径，没有核过；实际不同照实际的读并报。丙节噪声账本与证书的位置我不知道，由丙节在 M-0 里报，读它们算本件范围内。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | d80531db763207715ff27e40c1e97b2226409d993a59cfb90064ffdd6fef1dac
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1073_NDP_DETERMINISM.md | f009287085ccecd08a57979d3eaf5610de88a5aed2651179877dafd49027ac08
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\REPORT_SHARED_ROWS_133_139_20261213.md | e0978eb6710070ae5c99523333e2d1e170c9ec9421056e6ed5a4874d6978b5c3
C04 | line | T5\cl1113_mainline_five_blocks_backward_plan\USER_INSTRUCTION_20261213_2109_FIVE_BLOCKS_FIRST.md | 7 | contains "DenseTNT和NDPNet的全部做完"
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | c61d6a42658ef94e04cfd8fcd8542807189ca9869632d22877347c8506d8b9e1
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\INPUTS_H6_NDPNET.md | f68fbc996d355e2db296010c0e9ad824dd15e9bda9f9a644116af7657f1c9652
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\M6.tsv | 6d62ccdb7c19075e1172ea3cfc951a805ba9afd25c4bc68afeaa1e1d2e271035
C08 | sha | T5\cl1117_gate_reader_stage_h_and_mtr_noise_order\GATE_CL1117_READER_STAGE_H_AND_MTR_NOISE_ORDER_r2.md | 5c800ca99e00c690515fde77da2ff9c80b779e3780c073adbcfc4402c158b030
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 481acc0d0e313f3024b475727eaae21358622aa96e34302de605383079c0aa56
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 14 | contains "08 实际输入根待回执"
C12 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 16 | contains "历史包现存位置及 K31 特征表待交"
C13 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 15 | contains "需实际排除表与原生前全集绑定"
C14 | line | T5\cl1082_mainline_priority_and_card_schedule\MAINLINE_PRIORITY_AND_CARD_SCHEDULE_20261213.md | 77 | contains "12-14 04:07 到 07:01"
C15 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\INPUTS_H6_NDPNET.md | 6 | contains "不新增前向，不给评价标签"
C16 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 355 | contains "in one evaluation-label process per seed"
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv | c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506
C18 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\M6.tsv | 6 | contains "需一次无标签只读头回传"
C19 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\REPORT_MTR.md | 23 | contains "合并实例未验"
N01 | nocode | 统筹的决定、要求、范围、约束与阅读说明
N02 | nocode | 此句说明用途或分工，不是验收条目
```
