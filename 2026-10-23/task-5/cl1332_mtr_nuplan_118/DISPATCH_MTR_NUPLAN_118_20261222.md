# MTR nuPlan 07 开发集：查明 K7，补完核对，接上生产

Tier 2 - 错了会白占 118 GPU1 一两天。账本不读标签，能续跑，改了再跑一遍即可 [N01]。
Action: release run118.py

写于 2026-12-22 18:59，统筹（Claude 会话）。收件：正在写 `T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222` 的 Claude Code 会话。118 这条从查因到生产都归你。先调用 research-core。

## 一　做什么

把 20261007 在 nuPlan 开发集上的正式账和证书账做出来。MTR 在 nuPlan 这一格还没有能读的数：06 的账做完了，在等评分许可；07 停在第 7 项核对；08 还在 142 上训练 [N01]。

07 停下的原因：2,915 个窗里，单条跑和成批跑，11 个窗的差超过 0.1 mm，其中 1 个超过 1 mm，都落在首选和六条保留轨迹之外 [C03]。原界限不改，这一项照样记为没过。

118 GPU1 现在就能用。17:17 读数是空闲 19,038 MiB，别人的一个进程占着约 5.1 GB [C04]。共卡跑，不等空卡。

## 二　K7 查因：你手里的 r3 可以上

06 当年同一项也没过，用五条判据查明是单精度舍入 [C05]。07 要拿自己的数据查，不套用 06 的结论。

- 放行的是 `remote\launch_k7cause07_r3.sh` [C06]。里面嵌的主程序、计算模块 [C07] 和运行脚本，我取出来核过摘要，也逐行读过 [N02]。不读标签，五条判据用的是 06 那支原程序 [C11]，对外只出汇总数。
- 你的 r3 本机验收十四条全过就发，不用再送我看。收到本件时已经起了，就接着跑。
- 验收有不过、要出 r4 的，只要不碰这六样就由你自己定，差异清单随结果给我：五条判据、受检窗的取法、精度、模型装载、卡、显存增量。
- 要 14,336 MiB [C08]，17:17 读数放得下 [C04]。06 的两遍一共 225 秒 [C12]。

发之前先把这几件写进你的记录，免得看了结果再解释：

- 判语和对照那一行总是一起引用。能不能接生产只看五条，对照只作说明。
- 对照进程始终跑不完，结论是“未定”，不算“没查明”；已经存下的两遍仍然有效。
- 这次每进程一个线程，06 的查因是四个 [C10]。
- 任何一个窗和存档对不上，这一步就会停。所以跑完就说明每个窗的身份和批长都核过；原装批清单和张量摘要留在原账本里。
- 发出去以后还要改主程序，就换新目录，三步都重跑。

五条全过，写“原因查明”，直接接第三节。有一条不过，停下报我。

## 三　补完其余核对

- 第 3、5、6、7 四项已经跑完，退出码都是 0，按摘要沿用，不重跑 [C13][C14][C15][C16]。
- 还差第 1、2、4 三项。它们没跑，是因为每项估 19.3 GB 上下，比当时的空闲量多出约 200 到 250 MiB [C17]。我把这三项和正式生产账由三进程改成两进程，约 13 GB。改动就一个字段，逐字段比过 [C18]。06 的 K2 核对过，换进程数以后 18,832 个动作逐位相同 [C19]。
- 四份两进程作业在 `T5\cl1332_mtr_nuplan_118\jobs_w2`。上 118 时放进新目录 `prod_r1/jobs/checks_gpu1_s07_w2`，不覆盖原来那几份。
- 不再套 CASE07 那层一次性外壳。照 06 的 `chain_checks.sh` 跑作业、比较 [C20]，判定用 `judge07.py` [C21]。
- K5、K6 若有超过 0.1 mm 的动作，照 06 的写法用 `diag_float64_r3.py` 判别，同样五条 [C22][C23]。
- K1 或 K8 不过，停下报我。

## 四　接生产，不用再等我

本件就是 07 两份生产作业的放行件。先正式，后证书，都在 118 GPU1：

- `jobs_w2\prod_formal_s07.json`：`50e1d4a540c62f3efedb7b61d405c7c508af8a1dde0666dd649c1e49900ed363` [C24]
- `prod_certificate_s07.json`：`954689da35c6b21d8a906576afb8ad49fa3d57a058928d5ee5c50ca7b35cdcf2` [C25]

三条都满足就自己起：

1. K7 和其余超线都已查明，K1、K8 通过。
2. 负责人那句“07、08 沿用 06 的处置”已经发在你的会话里，并逐字存档。06 的原话见 [C26]。
3. GPU1 的可用显存够。不够就在服务器上自己等，每分钟看一次，够了就起，不靠本机。

启动脚本照 06 用过的 `make_prod_start_r2.py` 和 `chain_prod.sh` 改 [C27][C28]，改动限四处：作业组与种子，程序换成 07 版，查卡由空卡改成可用显存够，环境变量里的种子。差异清单随报告给我，不用等我回话。

起来后报一次：进程号、开始时刻。一小时后再报一次实测速度和预计完成时刻，因为共卡会比 06 当时慢 [N01]。跑完报退出码、窗数、动作数、整份读回结果。

## 五　验收

|条|要成立的|保护什么|改一处就该拒的例子|
|---|---|---|---|
|M1|五条判据在 07 自己的数据上成立|差异来自单精度舍入，不是程序串批|包里 `weights`、`leak`、`residual` 三个反例|
|M2|生产作业与核对作业相比，差别限于名称、用途、窗口范围、路径、进程数和状态间隔|数值口径没有变|批大小改成 64|
|M3|两份账各 2,915 窗、2,563,170 个动作，整份读回零问题|三颗同窗、同动作|少一窗|
|M4|没有打开标签|评分机会还在|读取记录里出现标签路径|

## 六　读代码时看到的坑

- 06 的两支链脚本把 `PYTHONHASHSEED` 写死成 20261006 [C20][C28]。07 要用 20261007，照 `CASE.json` 的 env [C29]。
- `diag_float64_r3.py` 和它载入的 `diag_map_selection_r2.py` 都载入 06 版的账本模块，并且查空卡 [C23]。07 要换成 `ledger_4090_s07_pc`，查卡多传一个显存增量 [C30]。
- `run118.py` 要求脚本第一条命令是 `nvidia-smi`，而且会把显卡遮住，用卡的命令要自己写明卡号 [C01]。

## 七　顺手备好 08

08 约 12 月 25 日上午训完，这是推算 [N01]。把第二到第四节这套做成换种子就能用，检查点一落盘就能接上。这次先不为 08 上站。

## 八　停下，还是自己处理

自己处理，事后记一笔：脚本报错、路径、显存一时不够、SSH 断线、Lab Drive 断线后续跑。

只有这些情形停下问我：五条判据有不过的；K1 或 K8 不过；要改判据、精度、装批或换卡；要碰标签或评分；要删东西。

提交闸只因缺标注拒了你自己的草稿，属于工程问题，补上标注再过一次，保留被拒的回执。其余照核对纪律 v4 [C31]。可以用子代理，它的结论进交付之前要由你存档的脚本重算。

负责人的授权原话逐字存成 `exec\OWNER_MT118_01.txt` [N01]。没有那段话，就做本机准备，不登服务器。

收到后先回两行：摘要核对结果，K7 起了没有。

## 九　交付

都放 `T5\cl1332_mtr_nuplan_118\exec\`，一份 Markdown，末尾带 claims 块。路径和 SHA 放在同一个代码块里。

```access
READ | pc | T5\cl1332_mtr_nuplan_118
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl958_reviewer_tools_v6
READ | pc | T5\cl829_mtr_formal_training_entry\exec
READ | pc | T5\cl1330_keyan10\mt
READ | pc | T5\cl_mainline_operations_20261222
READ | pc | T5\cl1020_mtr_resume_release
READ | pc | T5\cl820_labdrive_loader\exec
WRITE | pc | T5\cl1332_mtr_nuplan_118\exec
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py
READ | 118 | /home/thsxw/cl820/cl823/venv
READ | 118 | /home/thsxw/mtr_formal_118
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212
WRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
WRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
```

```claims
C01 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C03 | line | T5\cl_mainline_operations_20261222\MTR07_LOC_K7_RECEIPT_20261222_r2.md | 7 | contains "差异超过查因线的 11 个窗各有一条查询，其中 1 条也超过 1 mm"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k7cause07_preflight_01.txt | 6 | contains "615.71.09, 19038 MiB, 5126 MiB"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_21_PACKING_CAUSE_20261212.md | 10 | contains "四组超线的原因都是单精度舍入，被地图折线的选择放大"
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\remote\launch_k7cause07_r3.sh | 1064e2af5667bdf5aa12f802fdfd5b66e269e9c211b9073f091fbff1f319874c
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_cause_impl_pc01\cause07.py | 8927ef2b4eacdbeff8549f5e945507fe3a838fe56ed86b9d2831e27b76cb8bf9
C08 | output | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\remote\launch_k7cause07_r3.sh | regex ^INCREMENT_MIB = 14336 | exactly 1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\diag_float64_originals.py | regex set_num_threads\(4\) | exactly 1
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\judge_float64_r2.py | 85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f
C12 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | 97 | contains ""precision": 64, "elapsed_s": 225"
C13 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S001.txt | regex ^SSH_EXIT 0$ | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S002.txt | regex ^SSH_EXIT 0$ | exactly 1
C15 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S003.txt | regex ^SSH_EXIT 0$ | exactly 1
C16 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S004.txt | regex ^SSH_EXIT 0$ | exactly 1
C17 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_capacity_S003.txt | 8 | contains "19307 19297 6949 19257 10985 2623 19001"
C18 | sha | T5\cl1332_mtr_nuplan_118\jobs_w2\JOBS_W2.txt | 3c2eb782e474d0e05d16e9d83cbf981613b22fe5c216f6829cb8329021205ab0
C19 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PAIR K2[cf]\s+equal 18832/18832 maxgap_m 0 | exactly 2
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\chain_checks.sh | a49d9e9be921b27ee74ae587170fea6821b43d59451a52676a03302c2c240adc
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\tools\judge07.py | c0620b9be9a33968ce01684b90b6f9a99a4bd0995774dc55d034d8b48cdba889
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\PLAN_DIAG_FLOAT64_r2.md | 6309b7c3a3ebd52d8e98ef45e5d81af36149dad0921faf5fbc8e098987b73541
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\diag_float64_r3.py | 8708d533e96067e028e30fe2c176446ac9878d09c3d0078254dbfb9b132461f9
C24 | sha | T5\cl1332_mtr_nuplan_118\jobs_w2\prod_formal_s07.json | 50e1d4a540c62f3efedb7b61d405c7c508af8a1dde0666dd649c1e49900ed363
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\unreleased\prod_s07_gpu1\prod_certificate_s07.json | 954689da35c6b21d8a906576afb8ad49fa3d57a058928d5ee5c50ca7b35cdcf2
C26 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1519_FOUR_RULINGS.md | 4 | contains "正式装批不改，判据不放宽，双精度判别 F1–F5 全部通过、放行件到位、卡空才自动起 06 生产"
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\make_prod_start_r2.py | 07ee5b6bdc2297330e41478d132ff8b1495be5821241298b76416160de3c1986
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\chain_prod.sh | 92e586371b317c4368acac9fcdf7dc7be3305b91971b117e55e3adbb1c2444ee
C29 | sha | T5\cl1330_keyan10\mt\nuplan07_case\CASE.json | 963dac90cc47953f794adb5d5e970e34bd499da5daca29e4f515ace5cfa28fd9
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C31 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 分级、用途、各颗现状的转述、时间推算和共卡影响的说明
N02 | nocode | 摘要由我用脚本从发令文件里取出来重算；r3 的启动、运行、读取脚本和三支验收程序也读过；验收结果写本件时还没出齐
```
