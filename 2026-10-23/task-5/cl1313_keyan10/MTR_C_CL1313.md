# CL1313 · MTR 单行阶段的实测与调序判断 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-16 23:00 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

**维持 07 验收后接 08。** 单行 C 已在跑。每路若能保留六成单跑速度，139 收尾可早约 13 小时 31 分，三颗最多早约 7 小时 16 分。按 HP07 中速或慢速优先的实际排队规则，含 W3 的整表均不提前。尚无共卡速度实测，未启动 08 或修改生产。[C001][C005][C006][C007][C008]

## 收货与实测

139 原端按 REPORT 第 25–33 行调用两次独立短采样 c1312001、c1312002。07 F 全部 5,858 窗和 3,150,786 动作。生产与原回读分别约 6,678 秒、131 秒，两者退出均 0。两次收集的正式回执、四摘要及 RUNTIME_END 一致，完整摘要在 TIMING 第 1 行。父进程 2496744，C 进程 4126006。没有 07 终态，未作科学验收。[C009][C010][C011][C012][C013][C014][C015][C016][C017][C018][C008]

| 台北 PC 观测结束 | C 已提交 | 实测速率与范围 |
|---|---|---|
| 22:53:52 | 13 窗，2,519 动作 | 去首次提交，后十二窗约每分钟 1,672 动作。[C019][C015][C020] |
| 22:56:11 | 18 窗，5,447 动作 | 后五窗 280、1613、993、24、18 动作。按账本提交时间差约 123 秒，约每分钟 1,429 动作。含启动累计约每分钟 1,350 动作，窗 2 至 18 的诊断落盘时间口径约每分钟 1,506 动作。[C021][C016][C007][C008] |
| 22:56:18 · 241 | 06 C 三套标记各 3,117 窗，1,728,735 动作 | #9636 原进程仍在。续跑首个新窗后约每分钟 354 动作，末十窗约每分钟 388 动作。推算分别到 12/19 17:57 或 12:01 计算结束。[C022][C023][C024][C008] |

139 的机器时钟比 PC 约慢 217 秒。耗时只取同一时钟差，推算落点以 PC 时间为基准。18 窗平均 303 动作，全体约 538，早段仍短。原端口述账本差与复算相差约 170 毫秒，采用两次稳定记录的原始 mtime 之差，详 TIMING 第 10 行。[C015][C016][C019][C021][C008][C007]

两段采样中 139 整卡峰值 6,454 MiB、单进程 6,444 MiB，利用率依次为百分之 28、28、28、30。两段各约三秒，进程各耗约三秒 CPU，延迟计数无增加。系统 I/O 等待约百分之 25、9，NVMe 忙 20、21 毫秒，home 忙 3,032、3,144 毫秒。为系统粗计数，不能认定是 C 在等盘。08 两臂按原选择器预计都在 home，仍需复测。显存看似能容下两进程，实际同卡时的吞吐及 I/O 干扰未知。[C015][C016][C020][C008][C009]

## 推算与反事实

按窗 2–18 的实测速度估两颗 C，08 F 先用本次 F 实耗。审改两小时与 07 C 并行，顺序交接 15 分钟，08 F 回读按半小时，各颗收尾两小时。假设重叠时 07 C 先与 08 F 共卡，08 回读时 07 独跑，随后与 08 C 共卡。秒级精度只供复算。[C007][C008][C025]

| 情景 | 07 收齐 | 08 收齐 | 三颗最晚 | 139 提前 | 三颗提前 |
|---|---|---|---|---|---|
| 顺序 | 12/18 11:44 | 12/20 03:12 | 12/20 03:12 | 基准 | 基准 [C008] |
| 双方各留四成半 | 12/20 03:13 | 12/20 07:38 | 12/20 07:38 | 晚 266 分 | 晚 266 分 [C008] |
| 各留一半 | 12/19 20:03 | 12/20 00:27 | 12/20 00:27 | 165 分 | 165 分 [C008] |
| 各留六成 | 12/19 09:16 | 12/19 13:41 | 12/19 19:57 | 811 分 | 436 分 [C008] |

纯计算各半持平。计入回读和交接的重叠，归一化合计速度打平约百分之 96。若复核六小时、08 F 回读一小时、交接半小时、各尾三小时、并行额外阻力四小时，且 F 按约 201 分钟，打平升到约百分之 99。此时各保留一半只提前半小时。当前 06 约每分钟 331 动作即能赶上 139 原顺序纯算时刻，不能固定沿用此前参考。[C008][C007][C025]

**分项收益。** 已授权的 07 单颗无标签核验，在六成情景反而晚约 21 小时 32 分。三颗无标签比较最多早 436 分钟。未查到正式标签用途获准，故无可兑现的提前评分时间。若日后另准不依赖训练表的独立读且其他条件早齐，其输入侧最多同样提前 436 分钟。[C005][C005][C026][C008][C001]

a02 的预测、配对与独算尚未闭合。按 06 约 12/19 19:57 收齐，接 HP07、已排 WF-O 和训练预测后，训练前向中速约至 12/21 03:27，慢速约至 12/22 05:57。尚未计入开 H、装载、回读、配对、独算及获批时间。W3 整表取三账、校正、读者和许可的最晚者，前述各情景在该队列下均提前零小时。若 HP07 未就绪且训练能直接排在 O 后，其他前提均齐时，六成方案才可能让完整输入早约 368 分钟。保留 12/17 06:00 核查，未改变任何队列。[C026][C006][C027][C007][C008][C001]

**现在需要负责人决定的事项**　暂无。07 在跑且结束时检查包身份，提前发 08 会改变前颗闭合条款。未证实正式收益前不改变签署顺序。[C005][C018][C028][C001]

```claims
C001 | sha | T5\cl_mainline_after_cl1312_20261216\FOLLOWUP_CL1312.md | 81e78d895f9b450c4740fc7fb236f2bb3ca1e60c88dee5ade9eec325a528e493
C002 | sha | T5\cl_mainline_after_cl1312_20261216\CLAIMS_FOLLOWUP_CL1312.txt | d85bee0dd03977d1d6c2b23caf0dbc090934fe64b3c39e0be5f9dc8929746c85
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C006 | sha | T5\cl_mainline_next_after1311_20261216\NEXT_KEYAN10_AFTER_CL1311_r2.md | 013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1
C007 | sha | T5\cl1313_keyan10\work\estimate.py | 49e85456b1e403013cde80930cd41a9e1dbf0aa9492bed8c96e9372e10f542b6
C008 | sha | T5\cl1313_keyan10\TIMING_CL1313.txt | 51ff298868f99701f8bf16e6e46f1a99a35977503cffb9f9ba2c396e88f4e57a
C009 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\REPORT_139_CL1312_r2.md | bdc3e5ef20c21b12524fa7b88b2e95704ae8f4462949be68e3d0fe4660dba872
C010 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\observeC.py | b95d68cb14b2ad0926541cf826348d5fb28e278ca8b653e5db725dd4e02f3aa8
C011 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\Csample.sh | b3ce6074894fdb304121fa706e9274375b1e3826cdf35869fcf5241b3c61faab
C012 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07c1312001.out | 2756ae9e51424dc34a50e24416f494d36bf3f42818915041baca850584690946
C013 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07c1312002.out | ec4a6c23d98d4df7234f95e9a73cd4c1ffb460742104e6f522e24d64b7f969a7
C014 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07c1312002.status | eed7a38920ad236948dca8481848f1f5f9d523f2e2d8dd3df74f94b75863b5d6
C015 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312001_139.out | d5315cf47a4b999e43f7356ae8ab577b7fd593b95c28dd4348bb7ce2e81c3747
C016 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312002_139.out | 2f462974f69df5556b7bdc042053433a7fef13beaf2110665a2045ef4d5620da
C017 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect.py | 9ed7e52ce4b2120505617156481933d0dc01bd54ddb90d4e8f52e01413a8c0ce
C018 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\control.py | 756da731da80f99d1e48e3ae1d21129e7f9fc70e8dffda58b23ba3901f747390
C019 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312001_139.json | 23afda7f040173fdf741dec137f295d4845db309d25cca844c982c669206a140
C020 | sha | T5\cl1312_keyan10\C_ESTIMATES_CL1312.txt | 502ccd1426b7a221f593dc0dce5e784e8a0502ac49e21f0c5d32f807af28b3d2
C021 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312002_139.json | 415d2493c5f018d60d2d15244c9a1a5aec980057b0211c1c4e7a880cf8d11365
C022 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9636_10.4.42.241\stdout.txt | 54bf09f3801d34945fadabb7b8967b34c206c1fbae55618e514832cb089472af
C023 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9636_10.4.42.241\meta.json | 5a11876993c5a3e4406e80bc7e1149e192c7a12a2656383df72c3c481f66bfc8
C024 | sha | T5\cl1312_keyan10\work\check241b.sh | 687df83c3e5e7f9e8f58d607aa9f3e22dd354135f6014a04f574d92490a0dcd7
C025 | sha | T5\cl1312_keyan10\mt\compare.py | d4e258cafecd4eca33ddc0d07438cebb11f20a75b4da295060d3d9e2bc9672a0
C026 | sha | T5\cl1312_keyan10\SUMMARY_CL1312.md | 10bc55b0c0bc2359d951ba19ac0b08382fcdc0dbf6032cce48efd37e86c8d3d6
C027 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_mt241_admin\REPORT_MT241_CL1312_r2.md | 2afea4be7c1c50013aa944d4a4a26287f5e395221998d9f4f51343c1f218d4b5
C028 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\release.py | 36e4129b1851de910696fc3f5cc4bc4197505158b69ea4bd615f6b0acb6bded9
```
