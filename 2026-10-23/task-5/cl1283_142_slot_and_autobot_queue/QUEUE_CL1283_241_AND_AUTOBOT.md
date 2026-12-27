# CL1283 | 241 双卡接续与留出多对象签署清单 [N01]
Tier 1 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 17:49 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 241 两卡排到 12 月 17 日 18:00，台北时间 [C05][C07][C13][C14][C16]

- GPU0 已跑 MTR WOMD 06 最高精度 F。按 17:43 实测推算约 12/15 19:27 写完，原回读、四件摘要与环境复核后自动接 06 单行 C。已核实接续器在等 F，C 预计另需 28.93 卡时加校验和 I/O。若 20:00 启动，按纯计算约 12/17 00:56 结束。届时全窗核对与终态回读仍需时间。若 12/17 00:56 释放且下项一直未批，到 18:00 的空档示例为 17 小时 04 分，实际以释放时刻重算 [C14][C15][C16][C17][C20][N01]。
- 下一顺位 AutoBot 留出多对象。主线许可和卡位均满足后由 CL253 执行方按核准入口接，不挂缺授权的启动器。12/14 完成的 WOMD 多对象不再占卡。不能再排跨机复现占位，07、08 的原机为 139，Wayformer nuPlan 盲拟合在 241 CPU、留出前向在 142，均不能顶替 [C01][C02][C03][C08][C14][C16][C18][C20][N01]。
- GPU1 为 Wayformer WOMD 08。#9455 第 35–47 行，四段已封存，第五段 N2_a1 在 17:47:18 达 2,601,079 行，最近均速 772.8 行/秒。以 07 对应 3,150,786 为代理，余约 712 秒加收尾。按原链自动接 N1_a1、N1b_a1、N1_a2、N1b_a2、N1_a3、N1b_a3。若以 18:00 为第五段终点，后六段按 07 实耗合计 19,934 秒与 08 同类外推 22,533 秒，另计六个平均约 15 秒切换，约 23:34 至次日 00:17 完成。原来相同口径的慢情景约为 00:36。链外未预设获准作业，终态后到 12/17 18:00 没有已核可直接切换的本卡任务 [C05][C06][C07][C08][C13][C22][C23][N01]。

## AutoBot 留出多对象剩余清单 [C01][C02][C03][C04][C09][C10][C11][C12][C21]

以下为责任分工建议和工时，不虚报已接单。T 是真实签发、独立身份、计次和存储接口、部署权限与人员齐备的时点。C01 第 20–27 行给出的相对预算不包含等待服务的时间。若 T 在今晚 20:00，且实现和验收一次顺利，可望在 22:15 至次日 00:15 形成可审稿。现有证据未给出真实服务交付时间，不能承诺今晚有启动单 [C01][C02][C03][C09][C21][N01]。

|项目|交付者与时间预算|证据、负责人动作|
|---|---|---|
|披露方式|科研（9）已有文字，可先独立决定|SIGN_CL1232_DISCLOSURE.md 第 22–26 行。A 为已做合成检查的保守选项。B 仅在可排除互补恢复风险且通过对应检查时保留部分对比，C 仅覆盖。未选不启用；本表不发起额外征询 [C04][C12]|
|计次、存储和启动身份|现场服务方提供可信签发与持久计次，CL253 接入，T 后 45–90 分|C02 第 19–23 行，导入前核包，独立注入同一 run、证据根、PID；一次评估只登记一次，两个首次创建分别 reserve_once 与回执确认，未知停报。C09 第 12–18 行的 Q6 A 仅定计次，已签不重复签 [C01][C02][C09][C10]|
|主入口和用途|CL253 接入，科研（9）核用途与口径，与上一项并列 T 后 60–120 分|当前离线入口直接退出。分组、实际主带、计次服务和证据收集绑定同一次读取。负责人另签用途扩展及冻结的分组处置，旧稿不作许可 [C01][C02][C03][C04][C11][C12]|
|受影响路径和环境|CL253 完成对接证据，科研（9）按最终摘要更新 WALK、EVIDENCE 与环境清单，以上两项后 45–75 分|逐臂逐机核对，列出计算精度和批摆放。环境清单先交审查方读，跨环境先补救，不以统计解释替代 [C01][C02][C03][C21]|
|独立终审及启动许可|独立审查方读最终件，科研（9）对接，另留 30–60 分，不含等签|GATE_SIGN_CL1208_HELDOUT_MULTI_DRAFT.md 第 25–31 行为母稿，待按最终件重出。负责人须签一次正式访问及两份不同对象的创建操作，实名绑定运行、路径与回执；日志占用、额度、首条闭合及第二条预记回读按原序。后续每次打开另签另计 [C01][C02][C03][C09][C10][C11][C21]|

本页不签发、不预约、不变更服务器作业。C18 只核实 142 的实际占用和入口约束，未改变任何正式文件 [C02][C03][C05][C14][C16][C18][C19][N01]。

```claims
C01 | sha | T5\cl1220_multiobj_readiness_and_deployment\GATE_CL1220_READINESS.md | 6bf175153d7e7f836b141e018b8182b31928ad4964c9466538d0609701835a21
C02 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1264_offline\REPORT_CL1264_r3.md | 0b755147c0034282de16c2a37391578b3b810a30e320931f62154b2592376fa1
C03 | sha | T5\cl1208_multiobj_heldout_prelaunch\GATE_SIGN_CL1208_HELDOUT_MULTI_DRAFT.md | 1c09eee93da29f6ffdb4065e6be8971d9cdb009e8f2f0ba3fb7b2910ba7d4f27
C04 | sha | T5\cl1232_heldout_small_cell_review\SIGN_CL1232_DISCLOSURE.md | 3e03ec9b2ae7444e056669ec4d1f6d8c00f07110bd08425ecc1b60caa5bf8b8c
C05 | sha | T5\cl1247_wayformer08_p7_gate\RELEASE_CL1247_WF_WOMD_08_241_GPU1_r2.md | eaaebcf6a19a69cded29eab90a5c97b821ec179d7dfdb14d7fae17a00c466833
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\later_live.sh | 7a500c424b1bfb5cd017103ec37b7fbe7424d9284e044bafd89f8f28caa1019c
C07 | sha | T5\cl1281_241_gpu0_queue\GPU1_CL1281.tsv | 709d6b035c930a11b459bf4ff6b6b7907677998ec349491d4fde0d890c5c0fc5
C08 | sha | T5\cl1203_keyan9_scheduling_and_receipts\GATE_CL1203_RECEIPTS_AND_NINE_GPUS.md | 173e45444bd65a44cd30abd10c151750982ba30daaeb5854bf2dc142465480a5
C09 | sha | T5\cl1235_q6_owner_record\RECORD_CL1235_Q6_COUNTS_A_r2.md | 33f18c3e8654f7b5a54235260231144cc992604612c8b4bc6f69c8de095e49e7
C10 | sha | T5\cl1230_cl253_q6_interfaces\SIGN_CL1230_Q6_COUNTS_r4.md | 849c61725e61a191da18fd304ae5487341f9ad1376c011be3fce4e206b3037b1
C11 | sha | T5\cl1225_owner_q6_and_boundary\DRAFT_CL1225_CL1208_Q6_AND_SCOPE.md | 9e342039cd208910345f6b08f4a67541b65c30adc82da0bace5ef6dab89c12c5
C12 | sha | T5\cl1253_autobot_disclosure_second_opinion\REVIEW_CL1253_DISCLOSURE.md | fc30c4056d9fdfd3a900b2e052885d7a968928dfc25367f1481baee9ca1836ec
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9455_10.4.42.241\stdout.txt | ce3f6b6222503a6d688b6dda9bbd8113834126b50b8a3efe84628c3c9a73254e
C14 | sha | T5\cl1284_mtr06_highest_full\REPORT_CL1284_F_AND_C06.md | 207eb330e34a2fb17f557a2ea3a337d1e058f31b1cfb251e7be58f976ca18c33
C15 | sha | T5\cl1284_mtr06_highest_full\CLAIMS_REPORT_CL1284_F_AND_C06.txt | c37496d11fa514b517c9da78a080979ddb8e20fa94ecacfadfce2ee4b8dcc281
C16 | sha | T5\cl1286_mtr06_highest_certificate\RELEASE_CL1286_C06.md | adb2bcabe01be703c3097a8ff81fe337471e8380c6716865c27965bb87e015fa
C17 | sha | T5\cl1286_mtr06_highest_certificate\CLAIMS_RELEASE_CL1286_C06.txt | 82addb7f65e7caee1bfdecb87afb0cb03052ecbd9ab9d80ea0a2f80f7874ff2a
C18 | sha | T5\cl1285_wf142_code_and_slot\REVIEW_CL1285_WF_7B_r3.md | 4f4311e32503c00fb88be4370660fb0b35be8452ca89bbedd234bd7398d87728
C19 | sha | T5\cl1285_wf142_code_and_slot\CLAIMS_REVIEW_CL1285_WF_7B_r3.txt | 02806ff6ddfa58acf757e988ae31c53d6f6c6e84d3e7a4d73c31263696dc9000
C20 | sha | T5\cl1282_mtr06_same_device\PLAN_CL1282_MTR06_DECISION_r2.md | 06bf7e5d5002c327b9d724ca5ad72d91cbbb5d9b25de7442a3f61a7872e57c97
C21 | sha | T5\cl1280_environment_evidence\DRAFT_CL1280_PAIRED_ENVIRONMENT.md | 5575012d1b603331df92523d9644743f034ccc8beb808eecd4c1b09a67a2bf37
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | db480c5d3c6338a0e32078b985b2fab1f92b46d4e641ad9e6ecc6145916ac967
C23 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9426_10.4.42.241\stdout.txt | a697bfdd858505af8b20344bad075e69089a6aea425ff7239c31c21a063e2a6a
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
