# CL1265 | CL1265A　243 的 06 零幅 N2 首报 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 13:18 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**已核。** 243 的 06 零幅 N2 已和原 N1 并行。工程接续已发生，登记 V 要求的逐动作逐位一致在开头两窗已有反例。按 CL1249A 停止科学判读，保留原批准计算及回执。不调容差，不启正幅，不转给其他种子，不据此解释模型或论文结果 [C01][C02][C08][C11][C12][C14][C24][C25][C27][N01]。

## 接续

- 我重计部署表，71 个不同目标的预期与目标核回摘要相符，包括 68 项原文件和 3 项新增文件。对照第 9386、9388、9395 号记录，实际请求与放置程序、启动程序、取据程序分别同摘要，输出与各自元记录一致 [C03][C04][C06][C09][C10][C17][C18][C22][C23][C26][C27][C28][C29][C30]。
- 电脑记录的放置与启动请求始于 13:14:13、13:14:40。第 9388 号回执中，主机记录 13:11:18，电脑记录 13:14:40 至 13:14:41，两钟相差约 3 分 23 秒。下文采用 243 钟面 [C04][C06][C28][C29][N01]。
- 交接时余 16,091 MiB，原等待器 2855142 经核仍在睡眠，随后退出。06 N1 原进程 3065842 仍在，N2 于 13:12:10 起第 00 片，进程 3178867。配置摘要与 C16 相同。到 13:13:32 的回执，第 00 片记了 6 窗。这不能估算并行提速，也不能当作整片完成 [C05][C06][C07][C08][C16][C19][C20][C21][C24][C27][N01]。

## 科学判读边界

登记第 19 行的 R 检查 N1 对 S0 的容差和首选。第 20 行 V 要求 N2 依原批次、同动作逐位一致。程序启动检查和 V 处理的是不同问题。原程序允许当前读数继续，启动检查退出 0 [C11][C12][C13][C14][C19][C27]。

原始第 9392、9395 号记录内的两窗对象逐字段一致，合计 653 / 653 行。身份、键和值的失败清单为空，七项原有反例均按预期触发。首选变更 0 行。逐坐标最大绝对差前 30 帧为 0.009536121524433838 mm，全 60 帧为 0.013350880635698559 mm，分数最大绝对差 0.0000018477439880371094。数值来自原始回执，坐标由米乘 1000 [C08][C12][C24][C27][N01]。

C12 第 63 行的 bitwise_equal 用全 60 帧、分数和首选的算术相等联合计数。该数为 0，不能表述为逐字节比较结果，也不能写成前 30 帧每一行都有差异。已观测的非零差足以排除全体精确一致。不能据此归因于并行、推断其余分片或移用于 K6 的阈值。首次主读准备独立推进 [C08][C11][C12][C14][C24][C27][N01]。

审批前的本机初稿有路线说明和句级标注缺项，保留原拒绝记录。执行使用通过的 CL1265 r2，执行方计划和首报均取 r2 [C01][C02][C09][C10][C24][C25][N01]。

```claims
C01 | sha | T5\cl1265_ndpnet06_243_zero_parallel\APPROVAL_CL1265_NDPNET06_243_CONCURRENT_ZERO_r2.md | 14b63c77c58da0ee8242f391f980c686930e91eadde839b73bdd2e0704fba051
C02 | sha | T5\cl1265_ndpnet06_243_zero_parallel\CLAIMS_APPROVAL_CL1265_NDPNET06_243_CONCURRENT_ZERO_r2.txt | b7d8d699f5efe80404c914f6cb66571ffe417b44a4e1c268b6d57f30e0dbe440
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\deployed.tsv | cb3c407518040255edfc5526ab4bb2bb03116cf4cb33e44c0ee8d9d462c0ad91
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9386_10.4.42.243\stdout.txt | 6bd749eb45bd1043faa054d906ffe569fb635720946c8cdde17c1ad730b1f820
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9387_10.4.42.243\stdout.txt | 63e69a9e12fbbfa3d26bad1eeda41c1ef7627fe9d6e656148776e447397586be
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9388_10.4.42.243\stdout.txt | 025a1cbe41d47d72505155d80145d194a977718063b22e17b40cf88d324ea6ff
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9389_10.4.42.243\stdout.txt | d0ef8515290afd84d0236bae7ea5942b095ff9220d86c275361615d8037b745c
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9392_10.4.42.243\stdout.txt | d0b65ec9ebcab18e0ad8dee477ba9b7b0b9c4dc909313ce9da687e3303903271
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\PLAN_243_PARALLEL06_r2.md | 16f8131c5457f392db73e8183b818735f357773be72d94869fb8bd29a9d9611a
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\CLAIMS_PLAN_243_PARALLEL06_r2.txt | 633200f382c8d22550e82acb0b25907c000b3fd6c130d017782f8220a3db35c7
C11 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C13 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\APPROVAL_CL1199_NDPNET_07_N1_118_AND_06_N2_243_BY_SHA.md | 76376b921e11dd163f0321f88a66b793a8fbac9c0c29cc2c14aba7fc0dba5a2c
C14 | sha | T5\cl1249_ndpnet08_host_placement\RECORD_CL1249A_OWNER_AND_243_ZERO.md | abb461c9d1e767ca77fcd8d6675992f46931243249bbb5a89d204a101ee3ec2c
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 7bdb5287434469b8328818766450bcdf871784c5f1b3f7d460e6341d64558c70
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\config_N2_06.json | 90931def7626e7acc7b8e16e4da51a538d27f113c6f231b22058b61ee76edc74
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\arm.sh | 2c6e45252fdd53d2a6ed027ae4a82fda5977e29839f18ef682d13b7ef5f65241
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\stage.sh | 486aa13a8253cb85f75c96989ac072e5ce67ca5cb57e94969cb8da12f2261543
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\takeover.sh | 6b047008b4bc0b2c66c17b9b640f4f3700a63cf1ea16c62f0b041981903b5cc1
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\guard.py | ddec0659860237bc4dbd524757d50971f58f615d4be2f503989db99c92d58a18
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\parallel_runner.py | 4e1e7d238b96765765ec0dca13055a2462582df2b319325594626d12faac97a4
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\pre.tsv | 24d9fd705ef54e0ef6c8c588c4d7e0c960b9355bc685483a5140c3084eb3dddd
C23 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9381_10.4.42.243\stdout.txt | 2d0880eb07aa5407adc77348bd883363bda987bc24eef9c1853fd32686535d31
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\REPORT_CL1265_START_243_r2.md | d01af6200cfccbe75306aa4f8f7a3a1fb357fd42cef2b66c1e514c871ba3df16
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\CLAIMS_REPORT_CL1265_START_243_r2.txt | 818c5a204f7a2b61340daa2a2184ff0c3d019facacb1c9ab7ecbf9fd23ea675f
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\readstart.sh | 70b7889113dfee910f39b3955384963c68f280c0fb2f25aa9973244f7d722516
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9395_10.4.42.243\stdout.txt | 4f649d7094602d0755ae25539a0f22140b450e8868d97674cca0f73b747a6eb2
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9386_10.4.42.243\meta.json | 6e948affc93698a8465c0092d1b856971c88ad6407979f8f0e4ae67864685e96
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9388_10.4.42.243\meta.json | 149634a84f65c9233450e6dffb772a653fb156e4a6769d968ffe479b335565b0
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9395_10.4.42.243\meta.json | 9f32c42fe9ad01e69ee577966a51531ae72c1fa1855ceee75fa0d6a570ad31cb
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
