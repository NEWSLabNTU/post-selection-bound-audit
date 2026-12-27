# CL1313 · 人工正控、两地交接与正式读数排程 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-16 23:27 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

## 论文判断

没有新增正式模型效应。正文仍按同窗双基线，B 为 C-eval 相对 S0 的校准收益，W3 单列训练校准，W4 为 N6 相对 C-eval 的输出修正收益，W2 为 S 相对 N6 的换对象增量，W1 为两项之和。真实场景中各部分有多大、是否跨架构成立仍待正式读数。[C001][C005][C006][C007]

**新证据限于全人工正控。** WF-PC-CL1313-a01 本机 CPU 一次，12 月 16 日台北 23:21:49 到 23:25:14，约 205 秒。进程 4776 正常退出，启动、结果和退出摘要一致。没有真实数据、重复运行或事后调阈值。[C008][C009][C010][C011][C012][C013][C014][C015][C016][C017]

每组 1,000 条，单位 mm，数值为平均 ADE 减少。门值是模型减 CV，负值有利。下表带仅属门值，三组均通过。八列及门值原精度见 DIAGNOSTIC。[C017][C013][C018][C019][C020]

| 组 | 门值及百分之九十五带 | B | W3 | W4 | N6−S0 | W2 | W1 | S−S0 | B−W3 | 依据 |
|---|---|---|---|---|---|---|---|---|---|---|
| 空白 | −8147.908 [−8413.626, −7888.294] | 176.259 | 49.801 | 0 | 176.259 | 0 | 0 | 176.259 | 126.458 | [C017][C013] |
| 植入 | −8148.129 [−8413.908, −7889.145] | 107.910 | 49.486 | 68.345 | 176.255 | 0.129 | 68.474 | 176.384 | 58.425 | [C017][C013] |
| 打乱 | −8148.129 [−8413.988, −7889.818] | 107.910 | 49.486 | 0 | 107.910 | 0 | 0 | 107.910 | 58.425 | [C017][C013] |

同折同速度循环移位使 500 条增量变号。双路折、选择和数值核验通过。这一次构造里，打乱后 W4 和 W2 同时回到零。植入后额外换对象只多 0.129 mm，不能声称换对象本身有大的增益。空白组只去掉符号增量，保留速度相关的背景偏移，B 仍有 176.259 mm。人工恒速外推与虚构目标差距很大，门值不能作为模型质量证据。只作实现核验，不套论文结论或改阈值。[C017][C018][C020][C019][C013][C016]

## 实际收货与下一步

**Wayformer WOMD。** 甲已收妥。23:07:42 预记，23:07:46 启动，23:07:58 双端六件核齐，业务、传输、外层及 SSH 均退出零。使用已独审本机内存转发端到端密文，未以小样推断带宽。选路考虑了小件先完成的时间，低估了本机断联风险。六件留 241 隔离区，不复传。乙只在另准首读内逐颗过门后生效。[C021][C022][C023][C024][C001][C025][C026]

第一读仍单独送审。正控使用 SOURCE 的历史确切版本，独立第一读候选以 FIRST_READ 为准。已接入同流第 12b 项、动作 ADE、普通替换的重抽前缀，补零候选时删除弃权、删除零分母和以实际收益断并列。第二读区分有据整幅缺失与错键，10 mm 不列 S，保留两幅 S′。单项静态和算术检查不能替代正式全链验收。[C009][C027][C028][C020][C029][C030][C031][C032][C033][C034][C035]

当前由科研（10）与原端完成第 7 项其余包装、父端绑定、故障后分量留证及三读出件复核。须锁定三份程序和句子、资格九例及 O 的实际身份，实读另签。人工正控获批后已完成，先前申请的乙项仍为首读草稿。辅助曲线和噪声实际出数不挡主读。[C009][C005][C006][C028][C017][C036]

按 241 的新推算，若 06 于 12/19 16:46 收齐并放卡，HP07 未就绪且空档足够，则 WF-O 三颗 445,404 行纯算约十一分钟，最早约 16:57 后再加装载与回读。HP07 就绪则优先，按中慢两档，O 纯算约到 12/20 23:20 或 12/22 01:50，再加前后核验。正式首行时间还取代码冻结、资格和首读许可的最晚者。尚不能给出确定出数日。[C037][C005][C038][C039][C001]

**DenseTNT WOMD。** 118 原子集 23:14:07 为 198/288，06、07 总检正常，四进程占用。仅释放已经重新核实两份备份的闲置传输归档，实得 2,661,359,616 B，保留在用解包目录。两盘约 41.375、61.894 GB，三颗按原规划差 1.648 GB。按 21:52 的 190 片及 22:56 的 196 片两段平均外推，余 90 片约在 12/17 12:33 至 14:30 算完，另计收尾。[C040][C041][C042][C043][C044]

放卡实核后能同批就同批，否则先 B2，复测后排 B1 的 06、07 和末批 08。首批前已选共用清单及匹配的转出版本。默认预留 30 与 15 GB。仅 B2、前两颗及退出均收齐，原计划不足且实测满足时末批可用 25 与 15 GB，另留至少 2.5 与 0.5 GB。快照方案 08 两盘分 1,906,257 和 1,392,997 行，仅余约 352 MB，按实测整窗调整，压力高时不能发。生产理想约 14.39 小时，约 12/18 03:00 至 05:00 后才具备生产端收货可能，未计写入与等待。[C044][C045][C046][C047][C033][C005][C037]

负责人新建私人目录下只用 DenseTNT_AB。两侧小样有效载荷 35 B，三个包 474 B。PC 首次检查把十六进制 ACK 文本按原始摘要算成 442 B，保留拒绝和未观察的 PC 尾读。按原回执重算无重发，不能从留存件独算最早的公钥通道，未实测断网和大文件速度。原交付首稿受路径保护拒绝，r2 只引用清单与独审范围。[C048][C044][C049][C050][C051][C052]

正式传输不靠本机长连。首次公钥绑定后，两台服务器自行完成密文、签收和关闭，桌面断开只回核原记录。静态复核通过，仍须绑定真实独立运行的父进程、时限覆盖三颗、初始至少 51.42 GB 加附加开销、每颗前至少 32 GB 与 241 实际接收空间。三颗 B1、B2 全收后才逐颗 B3，保留 118 原 60 帧，241 前 30 帧共约 29.03 GB。如有效端到端速率每秒 5 MB 则纯传约 97 分钟，若每秒 20 MB 则约 24 分钟，非实测。全读核收后才 B4。C、D、E 及正式评估仍分开，旧源与 CL1205 不动。[C045][C044][C053][C049][C054][C055][C001]

**MTR WOMD。** 早报保留，排程以 UPDATE 替代。23:24:04 原行政命令 #9648，241 的 06 C 三套标记 3,143 窗和 1,741,966 动作，续跑速度约每秒 6.17，中心推算 12/19 14:46 算完，另计回读验收约一个半至三小时。[C038][C039][C056][C057][C058][C059]

139 的 07 首次补录因本机标签格式拒绝，未接服务器。沿原系列 c1312003 于 23:24:42 核 F 全窗生产与原回读均退出零，四项摘要不变。C 已提交 100 窗 56,042 动作，累计每秒 28.70，近 32 窗每秒 27.10。进程显存 6,444 MiB，利用率约百分之三十一至三十二，三秒内 CPU 约三秒，延迟无增加，系统 I/O 等待约百分之三点五。home 忙不能归因于 C。[C056][C038][C039][C060][C061][C062]

保持 07 后 08。顺排推算 07 于 12/18 07:21 至 09:07 收齐，08 于 12/19 18:27 至 22:02 收齐。以累计速度、共卡各留六成为例，139 收尾可早 11.90 小时，三账早 1.68 小时，但已准单颗 07 收货反晚约 18 小时。未查到正式评分许可。HP07、O、a02 顺排时 W3 主表提前零小时，训练前向代理到 12/21 00:16 或 12/22 02:46，配对独算另计。无 HP 排队时前述情景也只早约 33 分钟。08 依原条件择盘，不提前启动。[C038][C039][C056][C063][C005]

**AutoBot 多对象留出。** 241 最新可用 RAM 104,874,332,160 B，减已知底数及三颗部分量仅余 23,392,772,433 B。单片解包宽界 44,055,075,329 B 已超过该数，此宽界不能当实测峰值。H 未开。原端下一步从已存非敏感记录收紧分片上界，补各项峰值、有效限额与写者排除。保留 H 与三颗 CPU 核验至 GPU 连排。中速 30.38–30.48 卡时，慢速 56.88 卡时。无标签只报 H 到 O、O 到 U 及总变化和两项点值偏移界，不能替代双带或 Q6。[C064][C065][C066][C057][C038][C067][C001]

**其余任务。** 沿上次已核状态。142 的 MTR nuPlan 07 自然完训，08 不恢复。Wayformer nuPlan 首次成功锁号，启动令暂停。243 保留 NDPNet 原队列、三账及 V，噪声暂停、无噪声另核。AutoBot WOMD 原判读不变。未另取这些任务的新现场。[C007][C005][C001]

## 现在需要负责人决定的事项

暂无。已批准的人工正控一次用毕，正式第一读待完整证据后单独送审。原定次晨核查保留。长任务继续原收货，交付仅给负责人。[C008][C017][C005][C001][C056]

```claims
C001 | sha | T5\cl_mainline_after_cl1312_20261216\FOLLOWUP_CL1312.md | 81e78d895f9b450c4740fc7fb236f2bb3ca1e60c88dee5ade9eec325a528e493
C002 | sha | T5\cl_mainline_after_cl1312_20261216\CLAIMS_FOLLOWUP_CL1312.txt | d85bee0dd03977d1d6c2b23caf0dbc090934fe64b3c39e0be5f9dc8929746c85
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl_mainline_next_after1311_20261216\NEXT_KEYAN10_AFTER_CL1311_r2.md | 013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1
C006 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C007 | sha | T5\cl1312_keyan10\SUMMARY_CL1312.md | 10bc55b0c0bc2359d951ba19ac0b08382fcdc0dbf6032cce48efd37e86c8d3d6
C008 | sha | T5\cl1313_keyan10\OWNER_PC.txt | 82f680055889b5785b68e5ffa8b48099fcb95310d8f34aadbd79f2f8bf35d7b5
C009 | sha | T5\cl1313_keyan10\REQUEST_WF_CL1313.md | 4e561176eb8240fd0c3ab438a10033db3c8c60522c21622b130afa0e281f4bfa
C010 | sha | T5\cl1313_keyan10\RUN_PC_CL1313_r4.md | 349040d2fbd6c5e4849cf178a2debf255ddb8e4b3a19f277572a46b3390c265a
C011 | sha | T5\cl1313_keyan10\work\review_pc_evidence.txt | ff04ac7867699a85c02567ac78786b7cc846e31ae1f958cd1a5fdd1ccc04a046
C012 | sha | T5\cl1313_keyan10\WF-PC-CL1313-a01\start.json | 3077993f676916572ec7d2612f2381479ac88aac0b50f42e08093b4fe2f89d9b
C013 | sha | T5\cl1313_keyan10\WF-PC-CL1313-a01\result.json | 7d65db8d1c2e44186a3f2ef63ba5f40bda41c76c3fdbb6f5f2ed6426c16702d3
C014 | sha | T5\cl1313_keyan10\WF-PC-CL1313-a01\end.json | e37132f9c6f4ad105ebd243adb340a9656d684edac21b0854a247ee93b03138f
C015 | sha | T5\cl1313_keyan10\work\pc_outer\exit.json | 89eff51b4f369142e3f67d6fc163d4781d57c62eda9862410e53d566d6da7449
C016 | sha | T5\cl1313_keyan10\work\receipt_pc.py | 2ff5b6dbf2bb5d5a13ac8cb7a2a8c78aef971a9a490f9e6d34cdafcca49e24d9
C017 | sha | T5\cl1313_keyan10\DIAGNOSTIC.txt | 0de22842f2b06474f26c78202bb7e21d147622b9690c156600d717fa3c294024
C018 | sha | T5\cl1312_keyan10\wf\artificial_r2.py | 01f4fdf5489afd41f651dd232cfa00c7bb5d824091806cf495a7913fcc736020
C019 | sha | T5\cl1312_keyan10\wf\positive_r2.py | cd6e815d773d8385da77b9ca17853cd3c6f0c39c72c65692359c672d71abba26
C020 | sha | T5\cl1313_keyan10\wf\ingress_r3.py | ed0c07e0ffd2714503b7f9a2905e1172c020ef400ee61629b824d2859c3f7672
C021 | sha | T5\cl1313_keyan10\work\WF_RECEIVED.txt | aca1d24037e79b786fe40ec5311eae863fd6bb6b70b41fdbadf6396b8e1f0570
C022 | sha | T5\cl1313_keyan10\work\check_receipt.py | 0d87fc4378866004ba46a92c8ad33c08dd23c40ca1cf9fe592c7b4023979a049
C023 | sha | T5\cl1312_wf_a_site\WF-A-CL1312-a01\custody.json | eda757a31d2501e7a98d7293603bd4e11374cbd85f4686a163792cfee88c35a9
C024 | sha | T5\cl1313_keyan10\work\WF_A_r2_static.json | e6d31c3051a85c134979e5cb3ac8346896a8e42461682b1e2c8ac8e8c597d9ed
C025 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C026 | sha | T5\cl1312_wf_restricted_handoff\REQUEST_WF_HANDOFF_CL1312.md | fada3b3a1552231d153454181ff7cfb802c73a838c78736ba0b5a56d0ffee7ac
C027 | sha | T5\cl1313_keyan10\wf\SOURCE.tsv | 8b6eec20822e9c72ce5476bc68ac1c0063fbf07daef1c8c0c0b16b68b4dd3b50
C028 | sha | T5\cl1313_keyan10\wf\FIRST_READ.tsv | b915ebc39bcd4aeff11f5f81c603ae8745e57ac57d3fdf520a3eac836a3de18a
C029 | sha | T5\cl1313_keyan10\wf\paired_r3.py | 7fa4a5c79975309892ca9d90376958502ab6ad51fb8f801192f32c1abcbbdbfa
C030 | sha | T5\cl1313_keyan10\wf\profile_eval.py | 4598fe459155f6ade67ffdc0c72e5835f667edeb95dbeeeaad38e69213fd31bb
C031 | sha | T5\cl306_womd_wrapper_port_and_window_order\SPEC_CL306_v0_2.md | 0bc77729cd21eeb438cda8ba6f5c9e86e7cf022a91427f992a8d33b65e7bf863
C032 | sha | T5\cl1313_keyan10\wf\secondary_r2.py | e966d79453b6e8ea71f2695936292d99b843e8216731a4c745994057254f0d9a
C033 | sha | T5\cl1313_keyan10\work\rv_capacity.txt | a92d37cdf7ee529032365dbc75b29ca9361750e15c396fc994bca60e2a000704
C034 | sha | T5\cl1313_keyan10\wf\PAIR.txt | 0d5c9d0c47b845a6ad7b8361da6c2aaaa0ae939cf79978a8a390058bed475158
C035 | sha | T5\cl1313_keyan10\wf\ALGEBRA.txt | c76813486f925403c5b4bd1d75d2e68bb32f29cfb75e336977c07b39b0a4071b
C036 | sha | T5\cl1312_keyan10\READINESS_CL1312_r3.md | a74e3b9b81802e0f7a5815d769294b8a246f29e4177c05555144b7c9aa5ca346
C037 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C038 | sha | T5\cl1313_keyan10\UPDATE.txt | 9c7416e4f22c85ca994382084134eb9d244d1cf4f62d2bdbd94a37e33415cf6c
C039 | sha | T5\cl1313_keyan10\work\late.py | 803cfc51da7bbc4633eb8cb52536f2a1f9bf7ade42eb484aba9c212006484172
C040 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1312_state01 | 4840202fd9acd2c0807c3eb3ecc290c0a5e8b2559e42a1b7ca016a482529f41b
C041 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1313_state01 | 235f742eb3f6c1699b7494483719ac1f884c58bb4aa0735555bc8835ec2e974d
C042 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1313_post_state01 | e83d5af33c7ad0d05731c1bd65b612491ec3415f3da130ab2081026a28ccf9c2
C043 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1313_archive_release01 | d49eeb05593df3fd236f80f3cb097a6d185b05894abd1276133ebf2b9c27216d
C044 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\REPORT_CL1313_DENSE_r2.md | 65b426d0d4d7a346624c07e63b311f727c039e0b01e1a28279ae935489cb5207
C045 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\HANDOFF_CL1313.txt | 6606af6d4c1c82f9a938e789cd649f831897566be7d0d7bfa332bb29e75d2eb3
C046 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\option08.txt | edb2c3d45de7117e647517d932a4a2d0e7838d5507ad5d083b7adbac498c57b4
C047 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\b1_conditional\ENTRY_PINS.txt | fbf0bdb4ba99e1ea87322c29357be70194e9f2e860b26c421a7c8a57e14d506d
C048 | sha | T5\cl1313_keyan10\work\owner_home.txt | 4bf88e7516610117918452d2751989f521852d116f3f68e781276ed27a244981
C049 | sha | T5\cl1313_keyan10\work\rv_lab.txt | e01757f7c45bc88453dbfcfc654d94144fe9e7c5333e25a5bea06550de804072
C050 | sha | T5\cl1313_keyan10\work\LAB_CHECK.txt | a2df3865be901d62f752b1487d9ce9c0362887c27206f8641289efef7753d4cd
C051 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\lab\standalone\sample_receipt.txt | 65b9b746bcd663b89ecabc7334ef63c550762a5188ed8a017e8a75874f2e27c3
C052 | sha | T5\cl1313_keyan10\work\check_drive.py | c83806eebc099c8fd76291eda43a9bfefe5070dffc27e0395590e17f8ef6b777
C053 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\lab\standalone\LAB_ENTRY_PINS.txt | ce453c21a4e5314b6f0a47c49b35392ebe1bfea719c0809e7bba05965b7d29a0
C054 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\DECISIONS.txt | 0a518eee7b43fb6cb351eba25ac4d0b1c415a37825dba0081837bc84bc0d082d
C055 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\REQUEST_CL1312_118_r2.md | 64a76db4e64728e691f2e531276b641ecedfd84682e4634b2693efd72cbc9ece
C056 | sha | T5\cl1313_keyan10\MTR_C_CL1313.md | 11ec8612b0c9c6587f5db4b1d0f1e39a372d696b2bd39734ca7c6618cb6005d5
C057 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9648_10.4.42.241\stdout.txt | 61e5ec8c1dc14f266f066e871b6917866e903dfb66514c411adcfecc86ee0d25
C058 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9648_10.4.42.241\meta.json | bd19ee160d85323ff3caa6ff78c0ce4418e36a7751a5789e21ae79db29502fbd
C059 | sha | T5\cl1312_keyan10\work\check241b.sh | 687df83c3e5e7f9e8f58d607aa9f3e22dd354135f6014a04f574d92490a0dcd7
C060 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312003_139.out | 39e637dd96a1d27c216fa33a1023d5920e32ab93bcc234f02e3d7b9cb65a13c0
C061 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312003_139.json | cfe80d0f55bab4267960bac5e7635dddf41626e818abdba550a38d57744cfe4f
C062 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07c1312003.out | d2edbd520afb92515fa74744a9c8086d6a79091742156006fbf6c230676c0eca
C063 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C064 | sha | T5\cl1313_hp_origin\HANDOFF_CL1313.md | 28b8899d6f4b0c73716e14d842f37eb5753b6d14e5fe915eb550cfa890222418
C065 | sha | T5\cl1313_hp_origin\operator_inputs.py | f6c2dcc1f3bb6fdcac564b5caaeafefbd7b0a4d6e362445282d53f9f3dba05e7
C066 | sha | T5\cl1313_hp_origin\sizing.txt | 8d8361dd539072cdc187e7d9bd9e987385bdafd42f2088fca7453f71cd2c2a29
C067 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
```
