# MTR nuPlan：12/29 前还要在服务器上做的事（清单）与三颗种子的训练状态

Tier 1 - 若写错，统筹会按错的工期或错的前置排卡；恢复途径：本件只读，各行附依据，实测一出即可替换。
Action: none

写于 2026-12-11 15:10，CL829 MTR nuPlan 执行会话。收件：科研（6）。

范围：只读、不占卡、不读真值。唯一的服务器读取是 142 调用 #2607，15:07，只看进度与进程 [C01]。

“本线”只指 MTR nuPlan，MTR WOMD 由 CL829 的另一个执行会话负责。时间都是台北时间。

用时依据分四种：
- **实测**：本线自己的读数；
- **推断**：由别的读数换算；
- **估计**：假设；
- **估不了**：写明缺什么。

## 1 三颗种子的训练状态

| 种子 | 状态 | 卡 | 预计结束 | 依据 |
|---|---|---|---|---|
| 20261006 | 已完成，40/40 轮，结束记录 12-08 05:07:43 [C02] | 142 GPU1（已让出） | — | 实测：今天 ADM06 探针读到 40 轮、40 份 NAS 发布回执 [C03] |
| 20261007 | 未开始，142 上只有 06 的运行目录 [C04] | 142 GPU1，甲案排在 Wayformer WOMD 08 之后 | 台账锚点 12-19 17:56 至 12-20 07:08；外推锚点 12-19 15:30 至 12-20 04:42 [C05] | 推断：116.4 h，用 06 最近三轮均值 2.911118 h × 40 [C06]；另需本颗放行 |
| 20261008 | 未开始 [C04] | 142 GPU0 MIG，WF WOMD 07 训完并做 MIG 验收之后 | 台账锚点 12-17 23:36 至 12-18 12:54；外推锚点 12-17 20:15 至 12-18 09:33 [C05] | 推断：MIG 短测 2.54–2.86 h/轮 × 40，短段、可能热缓存 [C07]；另需验收与本颗放行 |

两种锚点：

- **台账锚点：** WF06 约 12/12 02:00 训完，WF07 约 12/13 16:00 训完 [C08]。
- **外推锚点：** 按今天两次读数的步数外推。
  - WF06：10:28 在第 122 轮 [C09]，15:07 到第 132 轮 [C10]，推出约 12-11 23:34 训完 [C05]。
  - WF07：11:15 在第 45 轮 [C11]，15:07 到第 53 轮 [C10]，推出约 12-13 12:24–12:39 训完。它的每轮步数前后两处不一致，所以给的是区间 [C05]。

两种锚点都另加两项：今晚 GPU1 吞吐实测约 1 小时，每换一件作业 1 小时交接（估计）[C05]。

## 2 12/29 前还要在服务器上做的事

| # | 做什么 | 哪台机、哪张卡 | 前置条件 | 预计用时及依据 | 读真值 / 签字 |
|---|---|---|---|---|---|
| 1 | GPU1 吞吐实测 r4：等待程序已挂起，06 训完后自动起跑 [C12] | 142 GPU1 | WF06 结束记录出现、GPU1 无计算进程、08 读验配置不存在 | GPU 段上限 2670 秒，另有不占卡的回读上限 1800 秒。这是脚本上限，不是实测 [C13] | 不读真值；已放行 |
| 2 | 明早回读实测，交 SUMMARY.json 读数 | 142，只读 | #1 项结束 | 分钟级（估计） | 否；否 |
| 3 | MTR 08 的 MIG 确定性验收 | 142 GPU0 MIG | WF07 训完；验收脚本、WALK、EVIDENCE 还没备齐（本线待办） | 60–90 分钟，推断：旧整卡八次调用合计 2637 秒 [C14] | 不读真值；要放行 |
| 4 | MTR 08 训练 40 轮 | 142 GPU0 MIG | #3 项通过；08 启动材料与本颗放行 | 101.6–114.4 h，推断 [C07] | 不读真值；要放行 |
| 5 | 08 第一轮实测速度上报 | 142，只读 | 08 第一轮完成 | 开训后约 2.5–2.9 h，推断 [C07] | 否；否 |
| 6 | MTR 07 训练 40 轮 | 142 GPU1 | WF WOMD 08 训完（甲案）；07 本颗放行 | 116.4 h，推断 [C06] | 不读真值；要放行 |
| 7 | 07、08 终态核对与 NAS 归档回执（06 已做） | 142 CPU 与 NAS | 本颗终态 | 分钟级。推断依据：今天 06 的同一探针几十秒跑完 [C03] | 否；否 |
| 8 | 开发集全量 MTR 输入：定路线并放到评估卡所在机 | 场景库在 241（2,915 个、11.12 GB）[C15]；142 上没有 [C16] | 评估入口定稿：读场景库，还是读原始 DB 加地图 | 估不了，缺路线决定，也缺原始 DB 与地图的体量。只算搬场景库，经 PC 中转约 12–46 分钟（推断）[C17] | 无标签输入，但场景库是混合场景，读法要按入口定稿；要放行 |
| 9 | 评估入口在评估卡上就位：真实权重、S4 评估前向核对 | 142 GPU1（现行同卡型规定）[C18] | 本颗终态、入口定稿、放行 | 估不了：只有 CPU 替身证据 | 否；要放行 |
| 10 | 每颗正式账本，批 128，2,563,170 个动作 | 评估卡 | #9 项 | 2.17 卡时/颗，推断，来自 CL722 微基准。微基准在 MIG 上、精度 medium，可能偏乐观；今晚实测替换 [C19] | 否；要生产放行 |
| 11 | 每颗单动作证书账本 | 评估卡 | #10 项 | 8 进程 27.47、单进程 66.23 卡时/颗，推断，同上微基准 [C19]；多进程要裁定 | 否；要放行 |
| 12 | 每颗 F3 与正式→证书打分 | CPU，主机待绑定 | #10、#11 项；开发集访问放行 | 估不了：没有 MTR 打分计时 | 读开发集真值；要访问放行并记访问日志 |
| 13 | 登记噪声 N1、N1b、N2 的无标签预测 | 评估卡 | 权重就绪；噪声放行 | 每颗 25.4 卡时（批 128 微基准）到 322.1 卡时（单样本 8 进程），推断 [C19]；今晚只测替身噪声 | 预测不读；噪声打分读开发集真值；要放行 |
| 14 | 三颗 native 汇合，锁 Delta_MTR | CPU | 三颗 F3 与 native 合格 | 估不了 | 用开发集打分结果；要放行 |
| 15 | 自有拟合、第一轮策略、D2、盲终拟合与封存 | CPU；盲终拟合也可能用 GPU（AutoBot 用了） | #14 项 | 估计：链长报告把 #14、#15 两项合在一起按 24–72 h 算（S1），没有先例 [C20] | 读开发集真值；D2 要裁定，封存要签字 |
| 16 | MTR 自己的 7b 放行 | — | #15 项 | — | 负责人签字 |
| 17 | 留出资格与 MTR 留出无标签输入构建 | CPU，主机待绑定 | #16 项 | 11.65–29.81 h，推断，用 AutoBot 先例 [C20] | 不读标签；要 7b 放行 |
| 18 | 三颗留出正式账本 | 评估卡 | #17 项 | 约 12.09 卡时，推断：动作数 4,765,240 是推断值。7b 若要留出证书，再加 153.2 卡时（8 进程）[C20] | 不读标签；要放行 |
| 19 | 标签前封存、套用、单次接标签 | CPU | #18 项 | 2.30–35.84 h，推断，用 AutoBot 先例 [C20] | 读留出真值，只读一次；要负责人单独批准 |
| 20 | 留出读数：配对带等 | CPU | #19 项 | 估不了 | 用接标签结果 |

## 3 不确定处

- **外推锚点：** 假定 WF06 和 WF07 各训 150 轮、轮号从 0 起算，并按今天的平均步速一直跑完。WF07 每轮步数两处不一致，所以写成区间。两种锚点相差约 2.4–3.6 小时。
- **评估前向的卡时：** #10、#11、#13 项都借自 CL722。它是在 MIG 上、medium 精度、未训练权重、内存样本下测的，与正式设定不同。今晚的实测一出就替换。
- **接标签时刻：** 链长报告（80b1ef6b）按台账锚点算，甲案只用 GPU1、证书 8 进程时，接标签在 12-25 12:56 至 12-30 05:51 [C21]。按外推锚点，整体约早 2.4 小时。这一点没有重算。

```claims
C01 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2607_10.2.15.142\stdout.txt | 155e6f45e8c3b1efaaf70900180ac505cbe8c948407b52b68bc36127235297f0
C02 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 8493 | contains "结束记录 12-08 05:07:43"
C03 | output | T5\cl471_wayformer_training\remote\ssh142_log\2602_10.2.15.142\stdout.txt | regex ^ADM06_BAD \[\]$ | exactly 1
C04 | output | T5\cl471_wayformer_training\remote\ssh142_log\2607_10.2.15.142\stdout.txt | regex ^cl829-mtr-nuplan-s2026100[0-9]-a000[0-9]$ | exactly 2
C05 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_20261211\records\todo_eta_01_out.txt | regex ^(WF06 .*end \(extrapolated\) 12-11 23:34\|WF07 .*end \(extrapolated\) 12-13 12:24 to 12-13 12:39\|ledger fast: .*MTR07 start 12-14 21:30 end 12-19 17:56 . MTR08 start 12-13 18:00 end 12-17 23:36\|ledger slow: .*MTR07 start 12-15 10:42 end 12-20 07:08 . MTR08 start 12-13 18:30 end 12-18 12:54\|extrapolated fast: .*MTR07 start 12-14 19:04 end 12-19 15:30 . MTR08 start 12-13 14:39 end 12-17 20:15\|extrapolated slow: .*MTR07 start 12-15 08:16 end 12-20 04:42 . MTR08 start 12-13 15:09 end 12-18 09:33)$ | exactly 6
C06 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 7140 | contains "最近三轮均值2.911118小时"
C07 | line | T5\cl1004_mtr_nuplan07_card_feasibility\REPORT_CL1004.md | 36 | contains "较慢的 NAS 一次约 68.56/s 折 2.86 h/轮"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 8475 | contains "Wayformer WOMD 06 约 12/12 02:00、07 约 12/13 16:00"
C09 | output | T5\cl471_wayformer_training\remote\ssh142_log\2582_10.2.15.142\stdout.txt | regex "epoch": 122, "batch_idx": 3055, "global_step": 462977 | exactly 1
C10 | output | T5\cl471_wayformer_training\remote\ssh142_log\2607_10.2.15.142\stdout.txt | regex ^\{"batch_idx":(1434,"epoch":132,"global_step":499366\|642,"epoch":53,"global_step":198295), | exactly 2
C11 | output | T5\cl471_wayformer_training\remote\ssh142_log\2584_10.2.15.142\stdout.txt | regex WOMD07_LAST_STEP \{'epoch': 45, 'batch_idx': 391, 'global_step': 167636\} | exactly 1
C12 | output | T5\cl471_wayformer_training\remote\ssh142_log\2607_10.2.15.142\stdout.txt | regex ^(CALLED_MARKER_ABSENT\|4041409 /usr/bin/python3 -I -S -B /tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_cl1008/waiter_tp_cl1008\.py --mode real)$ | exactly 2
C13 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\launch_tp_a1.sh | regex ^(HARD=2670\|  timeout -k 15s 1800s .*)$ | exactly 2
C14 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 7329 | contains "预排 60–90 分钟，按旧整卡八次调用合计 2637 秒推断"
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\REPORT_EVAL_CARD_SURVEY_AND_07_7B_INVENTORY_20261211.md | c9807bce0ead3a6500874a598ad1271feea9a9922fc416c15d8f47733c3d08ab
C16 | output | T5\cl471_wayformer_training\remote\ssh142_log\2595_10.2.15.142\stdout.txt | regex ^/tmp3/thsxw_mtr_formal/throughput06_20261206/dry_02/EVAL_CONFIG_DRY\.json$ | exactly 1
C17 | line | T5\cl1004_mtr_nuplan07_card_feasibility\REPORT_CL1004.md | 30 | contains "15.08 MB/s 的理想纯搬运约 5.65 h；12/01 实际剩余 185.85 GB 用 9.2–12.8 h 估"
C18 | line | T5\cl858_handoff_wayformer_review_4\schedule_20261206\AMEND_CL824_CL829_NUPLAN_08_MIG.md | 21 | contains "nuPlan三颗仍用同一卡型、同一软件栈"
C19 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^(E1 .*ledger 2\.17 \+ cert 27\.47.*\|E2 .*cert 66\.23.*\|noise per seed: batch-128 rate 25\.4 GPU-h, single-sample 8 proc 322\.1 GPU-h)$ | exactly 3
C20 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^(segments: S1=24\.00-72\.00 S2=11\.65-29\.81 S4=2\.30-35\.84 h.*\|E1 .*held-out formal HF=12\.09 GPU-h\|held-out certificate .*8 proc 153\.2 GPU-h.*\|inputs: .*N_HO\(inferred\)=4765240 .*)$ | exactly 4
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\REPORT_MTR_NUPLAN_CHAIN_ESTIMATE_20261211.md | 80b1ef6b5f7163324021cd59122f6f0d5e07f9920cbaeda6132b633e8a601662
```
