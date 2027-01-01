# MTR nuPlan 留出接标签第三版差异审查与 POLICY 交付
Tier 1 - 若把合成结果误报为实账验收，可能遗漏四条臂。可由既定真账配替身标签演练复核。
Action: none

审查日为台北 2027 年 1 月 1 日。只读比对，无部署、无真实标签访问，也未改接标签程序或 s5.py。本件留在研究工作区。〔[N01]〕

**结论。** 同意用第三版继续已批的真账配替身标签演练。配对臂、原有统计和补算路径没有发现需要退回重写的差异。正式读取仍由负责人单批。只收到合成世界 117 项的验收表，不能把它记成真实 POLICY 的全量结果。〔[C01][C02][C09] 1–13〕

## 可交给 CC-NODE_A 的绑定
正式输入所在机为 NODE_A。三颗施加完成，21:25:25 落盘，退出码 0，59,793,332 字节，只读位 0400。原岗回执 [private receipt]。下列两项写入配置 policy，批准件的 policy_sha256 行用同一摘要。〔[C11][C10] 36–47〕

```json
{"path":"/REDACTED/local_047","sha256":"a221e6b63aa2874e53a46a796d082c51a7f7ad4979118e55b16c6ce21ef0044d"}
```

## 我独立核到哪里

- 用仓库 a25d0f06 版加第一份差异，得到清单 8c3caa77。接本次 b53ea272 差异得到第三版。再将第二版逆向还原到演练入口 55765d3d，单独套用演练到第三版的差异。两个结果逐字节相同。清单列出的每件都核回，SHA256SUMS 为 d1da1b7652e17deee68a4dbe73f030c8e740e2466aff3d61e80de42c0729e10d。s5.py 与施加源文件逐字节相同，摘要 ace72d42 开头。以上在内存还原，未改原文件。〔[C02][C03][C04][C05][C06][C07][C08]〕
- 第三版 join_mtr.py 第 235–275、641–695 行统一由同一入口核批准与配置。读取 POLICY 的四条臂，先校冻结包和三颗正式账索引，再逐窗查键、合法替换、出手位和轨迹关系。join_o.py 第 11–30 行保证传了 POLICY 后每窗四条齐。程序仍允许显式空 POLICY，批准与配置都写空时会缺这四条。此次已有成件，应填实际摘要。旧 s5.py 的启动方式不再适用。〔[C02] 7–87、181–204 [C06] 610–646 [C10] 36–47〕
- 续跑时核对原模式、冻结包、尺度锁、H5、POLICY 和六份索引，重现已有封存评分摘要。副本核成后，续跑路径不再打开 H5。读完到副本完整封成前仍有中断风险。第 707–708 行先记 h5_opening 再尝试打开，第 851 行由这个事件生成 h5_opened，因此该位表示已走到打开步骤。若此时失败，需对照访问记录，不能仅凭它认定已完成读取，更没有自动重读权。〔[C05] join_mtr.py 第 591–637、695–719、851–855 行 [C10] 61–85〕
- 先封正式评分，再办证书与补充。供体抽号由正式账固定，证书供体方向无定义保留缺项，不擅自换人。异常有问题记录并以 4 收尾的路径，副本可用于补算。统计模式只重做原统计，不能独自补出供体或配对臂。已有评分的重现检查只覆盖相应评分封件。〔[C05] join_mtr.py 第 649–652、742–771 行，join_o.py 第 45–69、98–104、230–253 行 [C09] 44–53 [C12]〕

## 原计划还要交什么

按原性质 3、11、13、14，在同一真实冻结包、六本账和真实 POLICY 上配替身标签。用第三版入口核副本续跑，分别列正式和证书的 F1、F2、F3 各 201 和 101 两档及逐窗等式，核带与不带 POLICY 时原评分、登记比较和四条预测的 11 个键。收原日志、实退及窗数。不开真实留出标签。〔[C01] 43–53 [C09] 9 [C10] 47–69〕

claims
C01 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\SUPP01_CC_NODE_A_MTR_JOIN_PAIRED_ARMS_20270101.md | 765959e52408e038d4e97bf07c344fb30ee961f8ce5a6e5641ce4c812495d348
C02 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_MTR_JOIN_DIFF_r3_vs_r2_8c3caa77_20270101.patch | b53ea2724a39b8e83a5ae563089c58f0d75e63bfc5fd3b81bfedd730897c350c
C03 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_MTR_JOIN_DIFF_vs_repo_a25d0f06_20270101.patch | a2862739cba0c3237f3bbf6d5b0b49e9906aa79ccf39af42905dbb847e71b954
C04 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_MTR_JOIN_DIFF_vs_rehearsal_55765d3d_20270101.patch | 372c8cbe01bc482eb93c0b12974eb9f473f8f83b7148aefbcc2c306d45694797
C05 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_MTR_JOIN_DIFF_r3_vs_rehearsal_55765d3d_20270101.patch | fafc62c3c486c4d96a784faa5666be3ba7d71faa89f6ec45e5905c215a6dcd78
C06 | sha | T5\cl_supp04_paired_futures_20261229\mtr_nuplan_s5\s5.py | ace72d4270447c20bc7b318678b2e59d7743c6e4f1e2410a1b5a93b5c607e5d8
C07 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\review_patches_readonly_r2.py | 7949ec9db4b880cf6cb5933f2816e48f1fd3d12608c5e35babe60eac9da995de
C08 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\PROOF_CC_NODE_A_JOIN_DIFF_r3.txt | 8b91771742076e34a365d31c493f33944f974648690d263577681107f0f9e511
C09 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_MTR_JOIN_RESULTS_r3_20270101.md | dc8e972bfc935f08ec77241a37f8dc3d9343cc98df760a84960e8e760bd83254
C10 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_MTR_JOIN_STEPS_r3_20270101.md | b24d5871eeed7c3f88431a0404748fc571537ce30410bd4f10efeefdc733b1a0
C11 | sha | WITHHELD_INPUTS/record_046 | 033a987ad243232ff77866df26fe3f12dd164242b33fa2ec523842860baf1211
C12 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\external_readonly_reviews\ADVICE_MTR_JOIN_AND_NODE_A_DISK_20270101.md | 164896413595ed164e4ebb03a7b558fbcf09f01b31bb9c8b9c1c4d4b48aeb332
N01 | nocode | 本轮独立代码审查，在内存还原与核对。117 项来自 CC-NODE_A 的既有交付，未由本会话重新跑。
