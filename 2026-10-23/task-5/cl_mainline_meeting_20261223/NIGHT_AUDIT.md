# 为什么有可用主存，三路计算仍停了近两小时

Tier 1 - 只核已有进程、调度条件与结果交接。本文无发令效力。
Action: none

**2026 年 12 月 22 日夜班记录，截至台北 07:06。** 两项工程选择写成了不可跳过的程序判断。NDPNet 确有持续停算，MTR 曾等显存。判断有无资源冲突要看当时实占与下一段的需要，不能把预留值直接当作实验的科学要求。以下均为原任务的现场记录与本机复算。没有更改进程、精度、抽样或科学口径。〔[C01]–[C18] [C22]–[C27]〕

## 1　NDPNet 三路为何同时等

01:16:28 到 03:10:31，相同进程、父进程及启动标识下，三路累计 CPU 时间分别停在 18,481.72、3,896.95、3,893.13 秒。**相隔 6,843.703 秒，三路新增 CPU 时间全部为零**。同期 DenseTNT 平均使用 4.92 核，NDPNet 独立计时任务使用 0.99 核。三路有效工时没有增加，不能把经过的墙钟时间算成计算进度。〔[C01]–[C05] [C26] [C27] 1–11〕

原调度把 DenseTNT 的 70 GiB 规划额减去已反映的匿名驻留后，作为将来还可能增长的量。**已启动的三路每次切换阶段也按三路共同的未来增长量复核**。复算如下，单位 GiB，最后一列小于零就继续等待。〔[C12] 44–48 [C13] 75–94、156–202、229–255 [C14] 44–45、69–85、162–170、182、229 [C26] [C27]〕

| 取证时刻 | 有效可用 | 为 T1 预扣 | 为计时任务预扣 | 管理 | 三路剩余增长 | 相减后 |
|---|---:|---:|---:|---:|---:|---:|
| 01:16 | 66.98 | 51.55 | 5.77 | 2.00 | 8.76 | −1.10 |
| 02:09 | 65.57 | 51.62 | 3.41 | 2.00 | 8.76 | −0.23 |
| 03:10 | 65.80 | 51.47 | 3.99 | 2.00 | 8.76 | −0.42 |
| 03:59 | 69.00 | 51.55 | 2.60 | 2.00 | 8.87 | +3.98 |
| 07:05 | 74.95 | 51.54 | 2.29 | 2.00 | 9.12 | +10.01 |

采样时刻与所附最近一次资源判断有秒级偏移。自 03:10 至 03:59，三路实际增加了 1,736、1,370、1,888 秒 CPU 时间。05:31 到 07:05，三路分别平均使用 0.988、0.988、0.987 核。现号按现场变化自行续行。不能精确定位全部停等的起止秒，也不能把 114 分钟等同于可挽回的完工时间。〔[C05]–[C08] [C27] 5–11〕

**纠偏。** T1 自身在进正式计算前核现场。把同一启动预算延用到另一任务的每次阶段切换，是额外工程选择。后续接续设计用当前实占和下一步可核增长量排工作，优先限制新增并发。运行中保留真实上限与异常保护。不能以进程驻留峰值替代整机需求。现有父进程没有在线改额口，真实在位和交还凭据仍据实处理。〔[C12] [C13] [C14] [C15] 193–199、226–237 [C29] 9〕

## 2　MTR 的 233 MiB 是什么

05:27，07 顺序对照有效空闲显存 17,899 MiB。原程序要求 12,288 MiB，外加为 08 C 从 6,444 MiB 增至 12,288 MiB 保留的 5,844 MiB，差 233 MiB。这是进入程序所差的预算。没有证据证明再运行一步实际会多用这 233 MiB。08 原程序还会在两臂读回和对账后、行政闭合前重新核查 24,576 MiB 显存和 24 GiB 主存，不能忽略尾段程序风险。〔[C17] 109–138、171–192 [C18] 108–151 [C22] [C31] 97–108 [C32] 76–87、103–129 [C33]〕

之后现场条件变化，07、08 顺序对照 O 均已自主完成，每颗 5,858 窗、148,468 个动作，生产和独立回读均为 0。139 机时 07 于 06:12:09 完成，08 于 03:32:55 完成。各自 32 窗分批抽查中，首选最大单坐标差分别为 0.0229、0.0153 mm，无首选翻转。抽查不能证明全量相同，也没有锁定旧 07 失败成因。〔[C23]–[C27]〕

08 C 在 139 机时 07:01:47 为 1,466,711 / 3,150,786 动作，46.55%。相邻两段均速由 8.77 升至 13.63 动作/秒。即使只按后一段速度，剩余 1,684,075 动作也约需 34.3 小时，尚未计回读和后续控制。剩余不足 180 万动作，两项 O_CERT 仍待原 C 与原顺序的真实交接。不能承诺会前取得该模型的正式 W2。〔[C18] 89–140 [C19]–[C25] [C27] [C34] [C35]〕

## 3　DenseTNT 与断线处理

02:06 电脑连站超时。仅接回已断的 NEWSLAB442，02:08:01 两站端口恢复，原进程标识未变。后续证据来自同一任务。03:59 尚只有 06 预约，05:31 已有 06 闭合与 07 预约，07:05 仍在该阶段。预约和闭合都是运行标记，仍须等三颗全部结束、核验正式接收。之前特批保留全部 49 项诊断标志、P1 未认证、P2 只限指定植入及衰减，不以小值证明无效应。〔[C04] [C05] [C09]–[C11] [C16] [C28] [C29] [C30]〕

[本机复算记录](SHIFT.txt)　·　[本次收回的两模型正式补充结果](BRIEF.md) 〔[C27] [C36]〕

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10411_10.4.42.241\stdout.txt | 0c352f609c15c2d5282cae73eb9c92e2b5c1fb6e21f724db0ded894090502e94
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10413_10.4.42.241\stdout.txt | 6fff1632f5a4ff122d322262de5caa6814655e86ee7ea31f47ac721cb7231965
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10418_10.4.42.241\stdout.txt | f6d79cf44d693e924d4a29d6a2be79eebee4ee5dc2aeb59133ea7d28e25f8424
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10421_10.4.42.241\stdout.txt | 2a4916b9331a5ab83501e187f439d5ed96beec9714d75276cbc4f452323135ca
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10423_10.4.42.241\stdout.txt | 9cc6b5a69a21bc7c529d93cb02e48d9f47ed980a07610e52e21ca50174ed1f4e
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10425_10.4.42.241\stdout.txt | aa4ace91b4fda608541116bcd0514753a953305ba60cc7e477288329b76cbeae
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10427_10.4.42.241\stdout.txt | 9d6124046f20ee7f50a104ba15547bd850ed5f202b4daf00a9dfa284f7f04fb5
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10429_10.4.42.241\stdout.txt | 0eadb7a2f3bb891fd786eb75aa51e729f2c09f543c2cbc8f7740eba6725afd89
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10424_10.4.42.241\stdout.txt | b2407caf6c18e44ccb8c0780c124dd0a5842077f0544ab688bee6e97fe129e41
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10426_10.4.42.241\stdout.txt | 41c2a8e00696100a3ce1ef955202ac562f0ece23c888372a7031aaf0fe170a92
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10428_10.4.42.241\stdout.txt | 3f0776c1ce2ed30ebe675a50ea754132dcd9dd1f6c0f5c6cb456c101f2da9cba
C12 | sha | T5\cl1330_keyan10\ndp\s5_staged\authority_pc.py | 076812e3a12e0c191dbf3f8a758859f26650742695d3dec4daf2038be68938e6
C13 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\site_resources.py | d2f3950250a3ba5896dc42a17553b5af52163f02986f143c4eae61d12022367b
C14 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\parent.py | 1aaf2658de607c9d1972bac0ced74200218dd53be3a49f1ffa29a5f5e7e82be9
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\worker24.py | 758a3cc314b2ce863f9bab6e84d8f7dd8a7e917b71f30c137d8c802470700f40
C16 | sha | T5\cl1330_keyan10\t1\ISSUED_T1_r4.json | 327f5c1f1ea6c4043399db2e818784542d00d9d1041db8cffcc0bf131b32a57e
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s07\supervisor.py | a623a25be0da23bdf8989391c748430e5a1439112bfca6108032ec9eac13fc83
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s07\concurrent139.py | 3d186748a47a47f571eaf1bba89d5c74c5dccd19033832a47b9c19c7e266a5af
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\phaseC08_0358.out | 2728f613f8c143a9e38c312505aa5fb694645fcd7721a5e23a62ed3fc22530c0
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\phaseC08_0530.out | e56e0f86fb7dcc04eb42713089d6d3c13d744412f3d33bc3cf092692111e0343
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\phaseC08_0704.out | 3e0a59ab2061f67f77e45636f778a2bba9743621e50810281c3ce7961967a252
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139s07_collect07_handover_0530.out | 926984027f67227d5c1ef882f351c21bd7b73d32aa24be33ebde35d5de495eec
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139s07_collect07_handover_0704.out | 44e34286af362163de4936a0e3f110505c7889e342451fd36bea3fbdf9639a0a
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139s08_collect08_handover_0704.out | 9e77a859a4a088bae43e56449a297f921b3ba4bc2950a65f93fa521e8d2b0da1
C25 | sha | T5\cl1330_keyan10\records\primary30_high_20261222_0704.json | 219ea10b466667808584477b3c7c37dfeb0f8dc78a7c91b4cfbf6a521e0d0d3a
C26 | sha | T5\cl_mainline_meeting_20261223\verify_shift.py | 1f13b8631b5429c26570dbc509015efe1e7a9b6bffaa0cc97aff6920dfaaba18
C27 | sha | T5\cl_mainline_meeting_20261223\SHIFT.txt | 01809cc97e8c50a0af82fd6fb82233d7171c640a829b8ad2cba3ce265a02308a
C28 | sha | T5\net_tools\records\reconnect_20261222_020752_vpn_only.txt | 57198849932eb67e7419009f42b74de76b9994ee4562f8e6b934559f995e13e8
C29 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10419_10.4.42.241\stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\control.py | 2d40db552e072c715c0cb128b16aae1c28272be6b4ea8e7948310f39c640fdbb
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\site139.py | 7b03dfd59cd35751fe931c93b1caad27232d4f24c6f005f47f0f42a2ffd92c46
C33 | sha | T5\cl1330_keyan10\mt\decision08p\resource.json | 27257236365373bd58a5631eafe9a40346ba007d6522f88d341a067ede8bd62d
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s07\peer07.py | ff8efdbc9daec4f5991353c95f7f3310753c81e4d556248213fb85d35cdbcbce
C35 | sha | T5\cl1330_keyan10\mt\primary30\DELEGATED_139_07.txt | dc28ebd88e3679069a7650e3253ee435fbfde376ea799193b639ddcffb218802
C36 | sha | T5\cl_mainline_meeting_20261223\BRIEF.md | 866889669247b2c648a4bc019ed1e5b7f24843cf0afa6cb94bc893b6ef12da51
```
