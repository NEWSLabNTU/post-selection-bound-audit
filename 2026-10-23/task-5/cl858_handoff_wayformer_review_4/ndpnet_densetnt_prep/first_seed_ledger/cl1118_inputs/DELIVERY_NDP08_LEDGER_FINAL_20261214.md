# NDPNet 种子 20261008 主账本在 243 上跑完，三颗无标签件已签收

Tier 1 - 若身份对应有误，后续会绑定错误的账本。可从原库重新只读核对，原库未改动。[C01][C07]

Action: read-only

交付时间为 2026-12-14 11:21（台北）。CL1118 r2 乙节，交给科研（8）。依据活动技能发布 cl635、核对纪律 v4 和审查工具 v6。[C05][C44][C45]

Inputs: 243 正式生产日志、退出文件、三颗原库及回执、逐颗历史输入和 PC 原生窗口表。源端时刻均按 243 的 UTC+08:00 记录，SSH 包装器另记 PC 时间。[C01][C03][C07]

## 1. 结论

08 的退出文件修改时间为 2026-12-14 05:05:16，退出码 0，日志末有 NDP08_FORMAL_READBACK_COMPLETE。生产日志创建于 12-11 20:43:08，可据此估计启动时间，首个模型调用的准确时刻未测。断连期间的终态由恢复后的 SSH #7657 和 #7658 交叉确认。[C03][C15][C31]

08 正式读回 PASS，覆盖 5,858 个窗口和 3,299,254 行，其中 S0 为 5,858 行，D、O 各 148,468 行，R 为 2,996,460 行。文件 28,961,202,176 字节。08 权重摘要以 91260117 开头。三颗库的实测落点都与启动稿相符。[C01][C16][C17][C18][C31]

|种子|退出文件时刻|字节数|实查行数|库 SHA-256 前 16 位|原回执 SHA-256 前 16 位|原始 SSH|
|---|---|---:|---:|---|---|---|
|06|12-11 16:10:04|28,961,202,176|3,299,254|abdb9e425b77682d|c40360c86bda6c5d|7370 [C13][C29][C32]|
|07|12-13 06:51:54|28,961,202,176|3,299,254|9e19d2b45d256180|2d76c56ab7caee4b|7375 [C14][C30][C33]|
|08|12-14 05:05:16|28,961,202,176|3,299,254|b8e81e216438d39c|3a19ff0f93e96840|7658 [C15][C31][C34]|

N-1、N-2 的完整摘要和逐行出处在 [FACTS.tsv](FACTS.tsv)。三库各自重算字节数、行数与整库 SHA-256，都与原回执、正式读回记录一致。06 另对旧配置的完整回执摘要，07 另对旧交付给出的前八位。07 的全长值来自这次实测。[C01][C06][C11][C16][C17][C18]

## 2. 文件在哪里

源端每个根下的 ledger_ndpnet_加八位种子目录内有 predictions.sqlite 和 receipt.json。三颗原始日志路径、签收记录所在行及其摘要见事实表。PC 文件名、字节数和完整 SHA-256 见 [FILES.tsv](FILES.tsv)。[C01][C02]

|种子|243 实际根目录|PC 子目录|整库散列起止（服务器，精确到秒）|
|---|---|---|---|
|06|/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203|[s06_a](s06_a/)|12-13 22:07:17 至 22:10:39 [C13]|
|07|/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210|[s07_a](s07_a/)|12-13 22:32:17 至 22:33:08 [C14]|
|08|/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211|[s08_a](s08_a/)|12-14 10:56:57 至 10:59:33 [C15]|

N-3 共 17,574 行，每颗 5,858 行。各目录含原回执 receipt.json、原日志读回行 readback.json、建表语句 schema.sql、原 metadata 值 metadata_raw.json、解码后的 s0_meta_种子.json、s0_rows_种子.gz、签收 transfer.txt、逐文件历史清单 history.tsv 和 facts.json。[C02][C06][C29][C30][C31][C32][C33][C34][C35][C36][C37]

每行沿用读取线的 S0 流格式。前三个小端无符号 32 位整数是三段长度，后接前十一列的 JSON 数组、原 xy60 和 scores 两个 BLOB。两块分别为 5,760 和 48 字节。PC 比对压缩和裸流摘要，用原 DDL 在内存重建，逐窗核物理键、原始名单顺序、空进出对象、形状、有限性、分数均在闭区间 [0,1] 及首个最大值索引。保留原生分数，未归一化。三颗实测极值见事实表。此次没有重放前向。[C01][C16][C17][C18][C19][C20][C21][C22][C46]

N-4 三份 native_v1/windows.jsonl 均与 PC 的 final_evidence_r4/native/windows.jsonl 逐字节摘要相符，摘要以 7ebad77d 开头。每颗 native_v1/payloads 下按索引引用的 5,858 件历史输入共 2,653,450,001 字节。每件先核解压后 payload_sha256，再将相对路径、压缩字节数、压缩和解压摘要按窗口表顺序以制表符分列、LF 结行。三份清单摘要一致，以 19beb889 开头。这里绑定的是实际部署的历史文件集合，未读 NAS 打包档。适配器 06 为 0c6702b5 开头，07、08 为 c223049d 开头。描述符、适配器、动作代码及抽取脚本完整摘要逐颗列于事实表。[C01][C06][C13][C14][C15][C19][C20][C21][C47]

## 3. 现在的状态

12-14 11:15:37 的源端快照显示，06 与 08 共用 /mnt/disk1，可用 2,965,409,501,184 字节，不能重复相加。07 所在 /home 可用 150,093,303,808 字节。08 的启动壳、写库和正式读回进程均未再匹配。显卡当时占用 10,232 MiB，未推断其他任务状态。[C04][C27]

N-5 在本线四个目录顶层的 161 份既有文本中未找到已实测的 243 到 241 账本传输路径或带宽。查到的共享盘权重中转、241 作为源端的历史流和四动作摘要对照，均不能证明该方向的账本传输。检索范围和命中原文见 records/sources02.txt，未探测目标端。[C05][C25]

## 4. 没有做的

本次 SSH 访问限 243。只读库使用 mode=ro、immutable=1、query_only 和内存临时表，检查前后无 SQLite 旁文件。整库读盘使用 nice 19，未指定 idle I/O。S0 经标准输出直达 PC，未在 243 暂存，未复制主库或历史包本体，未往 241 传。没有接触评估标签、运行模型、评分、重启、停进程或发信号。这里签收的是无标签输入，没有给出读取许可或研究结论。[C07][C19][C20][C21][C22][C23][C40]

## 5. 记录

**第 0 步。** 派发 r2 的填时后摘要与收到值一致，旁件末行 PASS。复核乙节清单、三份启动稿、06 启动回执、原读回程序和格式依据。首次进度为 5,169 窗，尚无退出文件，与派发所述当时在算相符。没有发现与乙节依据矛盾的实测项。[C05][C12][C28][C44][C45][C46]

**验收计划。** PLAN_PROGRESS.md、PLAN_TERMINAL.md、PLAN.md 及 PLAN_FINAL.md 分列进度、终态、逐颗核验和汇总。检查脚本及单字段反例见计划。原始输出在 records/ 以及 CL131 的 ssh_log 目录，各次请求、输出文件和行范围见 records/scan_2.txt。逐颗导出脚本经 fetch.py 交 SSH 包装器，verify.py 从原始记录解码，bundle.py 汇总。观察时刻、服务器读盘区间和 PC 收件区间分列。[C01][C07][C09][C10][C19][C20][C21][C22][C23][C24][C38][C39]

**前提与范围。** 第 1 至 3 节以 FACTS、FILES、三颗原回执、读回行、逐颗核对输出及终态记录为前提。第 4 节以访问记录和抽取脚本为前提。DenseTNT 08 交付仅作版式参考，CL1073 只作既往进度背景。未读其他服务器现场、评估标签或其他模型的预测。所需收件无缺失。Codex 会话自查到第 897 行，脚本对自身风险词表有一次词面命中，服务器请求未命中破坏性操作。扫描后为 PC 本地核对、报告生成与提交检查，无子代理。[C05][C07][C26][C48]

**工程记录。** 自动审批首次拒绝 06 回传，原因是认为数据导出超过当时授权。说明范围并获用户明确授权后执行，拒绝与确认保留在 records/approval.json。探查时在启动目录未找到 shared_actions.py，改从实际 243 入口测摘要并对启动稿。一次 PowerShell 路径拼接错误已用同一读取目录的完整路径修正。首次路径记录输出因预览提前截断，原件 sources.txt 留存，同一脚本完整输出为 sources02.txt。[C05][C07][C08][C19][C20][C21]

断连时进度请求 07 至 21 共 15 次 SSH 超时。初查本机路由的 CIM 访问在沙箱内失败，获准后只读复核原路由，TCP 也一度超时。原入口恢复后以同一脚本取得第 22 次记录，确认已退出再做 08 摘要。没有改验收条件。连接异常不用于推断退出时刻。[C03][C07][C28][C41][C42][C43]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\FACTS.tsv | 88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\FILES.tsv | 9da1da6bec204db8389c8811a3677a2d03be46218b8d7afd4bec8b4948831e01
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\progress_22.txt | d1de218ea5ecf113350fe8fd0700ec422ac2fdbea02ed4ca07a7f7f61d3a77bf
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\space.txt | ee684cff4780d05ed733ad654d6c90eb78e29c953efdd60358f9c668a7e97359
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\sources02.txt | 6a704811adc153a0eb0ae05b00b8eaa1bc6903b156767207d7031fee3d80ccfe
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\bundle.txt | 4500ca7566ed1c8f0cd605d7ea6aed8d70a723d10aa78303acae4cc7a8bafd56
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\scan_2.txt | 71a4d6d5cea6b42a1d5e167495fd46965d413795dd950090404de88a14b52468
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\approval.json | 05348dde46b1d274eba9f4f0841486813cc96da29d1784a77119667a6b39c9e0
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\PLAN.md | 8c1a77c56ac682be02a2415ab93dcd57d2ff53457ae24abb7ea3179a5fbef799
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\PLAN_FINAL.md | a5e027724c4abdc92bc5a631c2877129dfa8a975545772b4d39024415fbf944b
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\terminal.txt | f5a4bd0dd8a6feb7964ac9af7887f6093312eeb5371e2bcbcefd9ce4576da607
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\progress_01.txt | befa9a7282e01e317b187ca412745649c0783320e3cfeb199429eac6ff07d313
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\s06_a\facts.json | 361ec9041a9ea11a81432696865d02228873d6ab41fdc37bb94fd6e0bbbedaac
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\s07_a\facts.json | 0cbcac28beac9096258920ccfc04c778753993e9b9d2331abdc5d13a4d96c0d6
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\s08_a\facts.json | 4353bd5c0b2bcf26e36b34d29fdbdc6da3035d32b0c8afa1a59966488e195844
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\verify06_a.txt | 659671fb96810f5d24a5006a416493bb6e2c2e2b62c27c23cdfb6cdd1b01377b
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\verify07_a.txt | 273461f9d3a19ec8d9da8fcc4ff080b287da46840e667e054132bb87dc74060f
C18 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\verify08_a.txt | e29c9a348f13fa5b668b33fc66c0c8a27c7b2ddbb7a93c6261f4b790cef90676
C19 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\export06.sh | 8ac7ec28ff807374f73be03cc6faea7c33c50f1e365248e7e0ac0faef6624aab
C20 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\export07.sh | 64de5665bf54202c983f4da42c6886f72ec1b4272fdf048e73a502a8d9bf0b20
C21 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\export08.sh | fb38892694864842159a589032dc31cfb88e185db6cbc92027f0ec6ddfe66670
C22 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\verify.py | 4bad2bdfb7bde81aa5c5cf4f021ce43f91c3118de0a65de587eed94fde6b2e54
C23 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\fetch.py | f29b7d04d7551ec4b69bd3f78533223186da411457599847a8424d1bfc42afe8
C24 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\bundle.py | 1596145f166f039c07374d3c6bb4e978707c0569d2866bf623b56078b3b7e8d7
C25 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\sources.py | b6265d6eaf65c06eaff0ad954af4035456ef359a99d3de324cb3872528cc0866
C26 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\audit.py | dba89aacf15dc627994026fdf8fb9d864b36aa8975de98a776ded914210cb8c6
C27 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\space.sh | 68542a72d6fea3a20551516d237126c3f6ad379fc5408afeebf61679f6fa9501
C28 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\progress.sh | 9297daed5a0ba4d87e7322618e8ecfec18da4480d132739a0bcca2f347332662
C29 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\s06_a\readback.json | 0e469b56b0462fefd8075fa7b2b3c6acd561f016c5890293865a6b20f2c7aa34
C30 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\s07_a\readback.json | a61b7fa8400353dbb07acae8ae309ed8d17e78930ec0b6f1c8bf64336fa660c0
C31 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\s08_a\readback.json | bd2aed3b7dd627f8e690da319743cb83f8b587da5c62e9ac04eff67916e38b8a
C32 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\s06_a\receipt.json | c40360c86bda6c5d31efcc179f14af00b241176af9c2725c90bd0362ec265dd9
C33 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\s07_a\receipt.json | 2d76c56ab7caee4bb34e91ec1c8f1c464432f41df9c0a7f830d398cbc4140f96
C34 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\s08_a\receipt.json | 3a19ff0f93e96840f3e074bbba69da40d1b88de57adfc728c8cfe50dca4d1dfb
C35 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\s06_a\s0_rows_20261006.gz | 0cdb962faf2c11d154e191f1ce08efb7cb1f9544c356a0d669e20e9d9b59dbc7
C36 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\s07_a\s0_rows_20261007.gz | 0f7cc3ec52f48cfcb6dbe459cf2f366f3563de38441b1ddce0ed7248531a5fdb
C37 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\s08_a\s0_rows_20261008.gz | 2b67fa424abfc72dac33f0cafadab7ca49bc7776d167801f5a4e0ee9092f70e1
C38 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\PLAN_PROGRESS.md | d5f5b65208710e09b6c4877ca13f7f8b63da45e53108a68c6aa141644de9fa49
C39 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\PLAN_TERMINAL.md | 09c5de02acfc171cdf8e3d3ea3ba24bb1b21e469d1c9fb461a07a4ace8fb33d6
C40 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\observe_own_2.txt | 1aa04720b8891ded1df09dadb07540cb2882df505aa45ba5dc40b6ee22fadf8d
C41 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\route243_04.txt | 7094cad1d66746ce8681fe591a9b40dd1a97fa37d12badb0492550a7adeb25d3
C42 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\tcp243_01.txt | 61d43d64564d0ff4ff59a39add12563ede7c21b61583d2b2a52c199a735daf02
C43 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\records\progress_21.txt | 6f4e114b2bd0f371356a8d305c0e470ac6ce2419f858c5bd9fee9829cefb70fa
C44 | sha | T5\cl1118_dispatch_womd_label_free_inputs_three_lines\DISPATCH_CL1118_WOMD_LABEL_FREE_INPUTS_THREE_LINES_r2.md | b7b730e84564154f2bc9a4916c22772a2ae7e7cb2ef788cb4800ebc1b8163f5a
C45 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C46 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\INPUTS_H6_NDPNET.md | f68fbc996d355e2db296010c0e9ad824dd15e9bda9f9a644116af7657f1c9652
C47 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\final_evidence_r4\native\windows.jsonl | 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90
C48 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | d80531db763207715ff27e40c1e97b2226409d993a59cfb90064ffdd6fef1dac
```
