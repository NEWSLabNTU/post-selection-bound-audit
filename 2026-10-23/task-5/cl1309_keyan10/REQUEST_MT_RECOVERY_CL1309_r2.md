# CL1309 · MTR 241 训练身份核验的一次替代申请 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 14:41 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 原端回执与执行准备 [C002][C003][C001]


**原号永久保留。** MT-CL1308-a01 已预记一次，原端停报第 13–22 行和 241 原回执 #9518–9520 相符。台北 14:36:12.128556 START，14:36:12.623026 HOLD，未见工作进程 EXIT 与 CLOSED。PARENT 为零字节。issue.sh 第 39–41 行在等待子进程后向二进制流写 JSON 文本，能解释外层收货丢失。launch_cpu.py 第 125–143 行无法定位先前 HOLD 的确切失败语句。不能证明没有读过输入，不能将候选退出码当作实测，不能重试原号。[C001][C004][C005][C006][C007][C008][C009][C010][C011][C012][C013][C014][C015]

**已查到的解释。** CL829 迁移回执第 28–38 行、完成核对第 47–53 行与 #5520 原输出相符。按原 407 路径排序，第 308 项起是 100 个身份文件。若当次仍为历史布局，launch_cpu.py 第 131 行最晚在第 308 项便会拒绝，早于第 137 行的实件子进程调用。旧记录不能证明当次布局。[C016][C017][C018][C019][C014]

## 待决定的范围 [C001][C004]

**建议准许一次替代。** 请允许原 MTR WOMD 241 执行端在原训练域用 MT-CL1308-a02，独占新根 /home/thsxw/mtr_formal_241/mt_cl1308_a02，替代未验收的无卡身份段。不修补、不重用、不读取 a01 的任何私件，不掩盖此前可能已发生的部分或全部训练输入访问。接受原次实际读取次数未知、同一原件可能多读一次。原身份核验只服务同源训练校正和正文 W3，不从本次失败推断校正方向。[C001][C004][C006][C007][C014][C012]

**先核元数据。** 仅按原 407 项固定白名单核预定路径、类型、权限、非空、同源与别名等元数据，不枚举旁支、不读内容。在原域可先验无输入隔离与回执链。仅对原 100 个身份文件允许核实 CL829 既有上级 /mnt/evo/thsxw/womd_train 指向 /home/thsxw/cl829_evo_relocated_20261202/womd_train 的准确映射。只准这一已登记重定位，核物理目标及同一对象，原逻辑名与逐件预期摘要不变，拒绝其他链接。不打开该目录的其他文件。只回传行政阶段、类别、计数、退出及摘要等准许信息。若缺件、路径不符、无权、身份冲突或无法保证原域隔离，停在开件前，不自行跨机、改路径或替代。[C004][C020][C021][C022][C023][C019][C024][C016][C017]

**通过才预记并执行一次。** 原申请第 12–16、22 行不变，仅以本件替代执行号、新根、上述次数和映射核实。修正后的实际入口、外层签发与收货、故障分段和新绑定须经指定技术复核，现场复核通过后再开。保留 100 根各一次身份投影和原配置、顺序、成员、H5 绑定与键，三颗共用，私件留 241。核 48,379 场景、486,484 正式成员和另 507 条排除，逐场景至多一个自车。必须有完整退出、身份及独立对账。任何失败或不明仍锁停，无第三次。[C001][C004][C005][C025][C022][C023][C019][C006][C026][C027]

**接续与代价。** 成功才允许未执行的原第 18、20 行后续阶段改绑该号和新根，沿用原次数、分进程、GPU0 优先级及独算要求，原号后续作废。新增仅一次无卡核验及其准入，0 新增卡时，墙时取决于 100 个 H5 全文件核摘要与成员遍历。原 0.494 秒不能估全程。不同意则保留 MTR 06 原任务和无数据准备，训练同源校正及依赖它的现行正式入口继续等待。两种选择均不涉及评估、评分、07/08 评估重算、训练更新或噪声。[C001][C004][C021][C025][C028][C029][C006][C012][C030]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，授权范围与实际执行分别列示。

YA00 [C001]　H91 [C002]　H92 [C003]　XM23 [C004]　XM24 [C005]　YM26 [C006]　YM27 [C007]　YS20 [C008]　YS23 [C009]　YS25 [C010]　YS26 [C011]　YS27 [C012]　YS29 [C013]　YM06 [C014]　YM23 [C015]　YM30 [C016]　YM31 [C017]　YM33 [C018]　YM14 [C019]　YM05 [C020]　YM07 [C021]　YM12 [C022]　YM13 [C023]　YM15 [C024]　YM08 [C025]　YV04 [C026]　YV06 [C027]　YM09 [C028]　YM10 [C029]　YA01 [C030]

```claims
C001 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C005 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C006 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\REPORT_MT_HOLD.md | 68f86d6ab6f32de4e9b3981f8a7a93f4ff1bddd260cb0632d7a680f80d2869ed
C007 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\CLAIMS_REPORT_MT_HOLD.txt | d7e994a63fe887b6263b95373cc5119b52d45bba4e65a909c35edcfc9e930a0b
C008 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9518_10.4.42.241\stdout.txt | 3727e39b0cc41993489de161394c18341f9da1c69186fa18a6e913c3ebf4ec82
C009 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\stdout.txt | f146eb9989576f49076492fa2c11c7685b9f159ddf036a725d4c29758fefbb70
C010 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\meta.json | 66e53774623c6da3348e56cc25667f21f0e4adb726998af8540cdda2fe137165
C011 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\stderr.txt | c3ffa0e28371fcec20e2dc1adcbc89b24171863d9e5e866b243fc1da4e1fbec0
C012 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9520_10.4.42.241\stdout.txt | b75feb88a04c0867ee63f8c2dae95ed29d3bd1eebefa13e240f5e0f89a079975
C013 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9520_10.4.42.241\meta.json | dfd6d1994d2e108a6bf8407b101f946ebc5518e814ab978d921535ed5cc11fec
C014 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\launch_cpu.py | e17c45efe49c66541646eb15b7b8f74a413a5ee2d790b8583b081995c5bc307f
C015 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\issue.sh | 8056ffd9c4fe79e9e4820774754e523e7f75e6320c45845f52edcac451cdc671
C016 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\MIGRATION_COMPLETION_SUMMARY.json | 9048bf53b03a410478f4195ed33c0d938061f1db428bc190f316e10999b96326
C017 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\completion_readback\COMPLETION_READBACK.json | 1eca843df879848b7a6603bbf123865b1d54896b471bbeb08623eda2ef349d7d
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5520_10.4.42.241\stdout.txt | 356c6d316795d529d27a29fab96d833e64b21e56bb95292ea327b29cfab4c4b4
C019 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\EXPECTED_SCOPE.json | 25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05
C020 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\PACKAGE.tsv | 42ccf8464d5034fa63345190b0ac8f70ec2aece92037a4811c252fafe28deaff
C021 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\cpu_origin.py | a8ecf14796cbbc1f6893c7085fc8a0c45b6ac1389b941dfcd0d3d84c410760a5
C022 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\REVIEW_r2.md | 9d648e78d828007636ad22d0e47a92f2c06119d03195b16b833ad1e730ef7042
C023 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\CLAIMS_REVIEW_r2.txt | 73632f2bade10e3379107764072008450b3f6c90b4e4006b3483855d97e1b4cc
C024 | sha | T5\cl1309_keyan10\work\mt_scope.py | 0f4684d0d99836cac722502c3b49424699d7f5701c645fff3592b5e97676f93b
C025 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\origin241.py | 05a63fe7343fee59f023715b4e1430cbdbe59b90962423b5094405ac94dcc3f4
C026 | sha | T5\cl1309_mt_independent_review\REVIEW_MT_CL1308_CPU.md | cc5b799f39f2c17a84956be96eb0bb125ff37018cabbbc4bd6e97741e1a9a840
C027 | sha | T5\cl1309_mt_independent_review\CLAIMS_REVIEW_MT_CL1308_CPU_2.txt | 6cb9f9480e6c314ab5c0ce6f0d1fcfcae065722a41046f7b78874f0d956247f0
C028 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\calibration.py | c37496f5ef0a4447ca7594c9c1c50a9dd0ef2c002f0a8e5f4d454a86a6944efa
C029 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\parent241.py | 972b822c5e7b89650c131ab54c9d582e1c453c36b7aceab76e473d970d912f20
C030 | sha | T5\cl1308_keyan10\SUMMARY_CL1308_r3.md | d3e24d8d3564480bc5e8f670b3a455057a766d6f151ea14ccc224a0d97be2353
```
