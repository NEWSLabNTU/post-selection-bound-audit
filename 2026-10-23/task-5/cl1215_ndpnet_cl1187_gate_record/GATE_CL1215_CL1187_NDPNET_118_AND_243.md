# CL1215｜CL1187 两个 NDPNet 起跑包的门禁结论 [C01][C03][C04]
Tier 1 - A stale status could cause a duplicate launch. Keep existing approval and receipts.
Action: none

科研（9） · 2026-12-14 21:47 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**已核，两个包均通过。** CL1199 已按指定字节批准，相邻回执 PASS。此次复核两个交付摘要、两个 02 入口和科研（9）已有逐项核验记录，结果相符。沿用原批准，不重复签批或再挂任务。下列时刻均为原服务器回执，不能说明此刻的阶段 [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][N01]。

## 118　20261007 零幅 N1

已核。批准 arm118_ndp07_02.sh，未批 03。GPU0 一个进程，GPU1 两个。服务器 tmux 中 ndp_n1zero118 于 12 月 14 日 20:19:55 写 JOB_START，PID 696391，下一秒等待 n2_over。DenseTNT 正幅要卡后不再开新片。两卡各做完两片即报逐片耗时，调整进程数前等协调裁定 [C01][C03][C05][C07][C08]。

## 243　20261006 零幅 N2

已核。批准 arm243_n2_06_02.sh。服务器切换程序 12 月 14 日 20:15:59 已启动，PID 2855142，回执 WAIT_N1，原时点 8/48。等 N1 满足前置再接 N2。若 N1 消失却缺结束行，原切换程序可能误读旧记录。N2 结束须确认仍需续做的 N1 会话，按 CL1199 已批恢复办法处理，不能重复启动 [C01][C04][C06][C07][C09][C10][N01]。

## 两包共用边界

开头两窗不通过即停报，118 记 40，243 记 60。首选改变随合计报，超过 1e−3 m 立报。r8 工程收件不代表全窗数值门通过，不能替代 R 或 V 的登记判据。本件不授权新作业、访问标签、修改登记、删文件或重新查服务器 [C01][C03][C04][C07][N01]。

```claims
C01 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\APPROVAL_CL1199_NDPNET_07_N1_118_AND_06_N2_243_BY_SHA.md | 76376b921e11dd163f0321f88a66b793a8fbac9c0c29cc2c14aba7fc0dba5a2c
C02 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\CLAIMS_APPROVAL_CL1199_NDPNET_07_N1_118_AND_06_N2_243_BY_SHA.txt | 3332b485c436d727aaaa2e78b9355c1b83659d845e2b4545d9ba0f63fe96ee16
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\DELIVERY_CL1187_118_NDP07_N1_PACKAGE_20261214.md | 2c2018e1faca24c8e4f8bbfda4c103c3cf741e1e95a06f5c4b96113032d48b31
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\DELIVERY_CL1187_243_N2_06_PACKAGE_20261214.md | 40cafa0a0a2020952246c2366873d124a3f0a18a5733fbb99b86e2f7dc3fb7dd
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\arm118_ndp07_02.sh | 456de18e135cdb987393f6c2a07f06d062b9ee4364232161b26f4ea1192d2f97
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\scripts\arm243_n2_06_02.sh | 0fdc66053b629f3103ae1e2c8a11852fdc01f2c91c856c49af29d52f8693657c
C07 | sha | T5\cl1203_keyan9_scheduling_and_receipts\check_cl1199_r2.txt | 2b192cba2047964bd1d5de69f92fcf7da60d323cd4601059129fff4b447be5e6
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\CL1203_verify118_01.txt | b3e81ecec80c736940801bf08432960b682e395bfb474d0ffe754cc484c449d9
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8982_10.4.42.243\stdout.txt | 236e0906c256c9f3dd952bb17999a4d5ab3852cf80d1223c11ea02a0b916f39f
C10 | sha | T5\cl1203_keyan9_scheduling_and_receipts\GATE_CL1203_RECEIPTS_AND_NINE_GPUS.md | 173e45444bd65a44cd30abd10c151750982ba30daaeb5854bf2dc142465480a5
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
