# CL1269 | 243 进程与既有启动记录说明 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 13:54 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 进程能确认到哪一步 [C15][C16][C24][C28]

#9395 的 243 主机时钟为 12 月 15 日 13:13:31（UTC+8）。GPU 进程为 3065842（N1，3,426 MiB）、3178867（N2 首片，1,644 MiB）以及 **3174537（498 MiB，身份未确定）** [C15][C24][C28]。当时父子查询只对 2288322 的子进程执行，显存列表没有 3174537 的命令、用户或父 PID。两窗检查在 13:12:10 返回 0，同秒首片的开头记录只列 3065842，不能仅凭 PID 的大小认定 3174537 是两窗子进程或其他人的任务 [C15][C24][C28]。

#9398 于主机时间 13:45:02 只读核该 PID，已无 /proc/3174537。未取得历史启动命令或归属凭据，结论停在“另一个当时可见的显存占用，归属未知”。未发信号、改队列、重开实验或追加协调 [C01][C15][C16][N01]。

## CONDITIONS_MET 的时间来源 [C13][C14][C15][C27]

在 parallel_runner.py:42–46，repeat_state 从 config_N2_06.json 的 repeat_log 读取 CL1167 重复前向的 job.log，找最后一次 JOB_START 后的 JOB_END，成功则返回 go 和原末行。第 96–103 行把这段文字作为条件凭据记到本次日志。因此行首的 12 月 15 日 13:12:10 是本次 N2 接纳前置的时刻，行内 12 月 14 日 15:37:52 是 CL1167 的成功记录。N1 开始时也引用了同一凭据。两者都不能作为本次 N2 结束时刻 [C13][C14][C15][C27]。

## 两项历史脚本的范围 [C17][C18][C19][C20][C21][C22][C23]

两者均未作为启动程序列入 CL1265 的逐件批准清单。原派发允许所列路径的现场核查和回报进度。以下是据请求正文和记录查到的实际用途，补列不追认为两份起跑批准 [C01][C19][C20][C21][C22][C23][C24][C29][N01]。

| PC 原件 | 既有 SSH 请求 | 核对结果 |
|---|---|---|
| prearm.sh | #9385、#9387 | 核 YIELD、N2 作业日志及 START_OK 尚不存在，调用原 runner 的 check 分支，读旧等待器末行、显存与 N1 计时。check 在创建工作目录和作业锁前返回。请求摘要与原件一致 [C14][C17][C20][C21] |
| progress.sh | #9382、#9389 | 读 GPU、列指定 tmux 窗格、日志末行、分片数及计时。若存在 START_OK，按其指定路径对两窗检查回执计算摘要并显示列明字段。请求摘要与原件一致 [C18][C19][C22] |

两份均未包含结束进程、改配置、起新分片或改变判断阈值的指令。部署与接管另见 stage.sh、原批准、71 项部署表和启动报告。241、139 其他任务与本说明无关 [C17][C18][C23][C24][C25][C29][N01]。

```claims
C01 | sha | T5\cl1266_mtr_womd_highest_139\OWNER_CL1266.txt | 7c4f3522bfa1eba777b3232ee32f17154027180339f14bda6a9b7708afdca55c
C02 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C03 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C04 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\DELIVERY_CL1167_243_NDPNET_REPEAT_20261214.md | b0b9fbea7a857725a33ae3c85f8b802857f0b9b9eb1d169386e774c3054737c7
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | 4760b0710e22c323082309edce3f982721dd90a1f6ec3e58d9900def66fc6b33
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\MEASUREMENTS_133.tsv | 3651bc0fd5d4cb68a82e56c65db9ea802faada087b5efb52d486145732f8659b
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\REPORT_CL1201_NUMERICAL_133_139_r2.md | f296a321cf6a0f6b4b3743f8fb416260146bc83772ff2ec4f4b82e7043456b93
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9392_10.4.42.243\stdout.txt | d0b65ec9ebcab18e0ad8dee477ba9b7b0b9c4dc909313ce9da687e3303903271
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C12 | sha | T5\cl1265_ndpnet06_243_zero_parallel\GATE_CL1265A_243_START_AND_HOLD.md | 4d44ecfdba8db06ba19c24a824892e0d2280757f3e16e2ae99cdaf41f85d843e
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\config_N2_06.json | 90931def7626e7acc7b8e16e4da51a538d27f113c6f231b22058b61ee76edc74
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\parallel_runner.py | 4e1e7d238b96765765ec0dca13055a2462582df2b319325594626d12faac97a4
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9395_10.4.42.243\stdout.txt | 4f649d7094602d0755ae25539a0f22140b450e8868d97674cca0f73b747a6eb2
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9398_10.4.42.243\stdout.txt | 38f71868b0f42118266f1cddb1f75521fdab5777d55ccf4829d46dcf851e32e3
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\prearm.sh | 2eb72fee3cc420685c9275ffab90bb34f0579f577dd9259b1b9a7c773e3be7a7
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\progress.sh | b380579238ada7b1d01436c924cc86af34246fde8607dee6159fbfca14f517e8
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9382_10.4.42.243\meta.json | b057aaaf2cd71b8b468dd88c54428fb80916acd6a77df023debf38b431416330
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9385_10.4.42.243\meta.json | 27df64016effdb3bac8748f6d8ffefb688f4a0d02d0d2fe096edbb93fcaa4adf
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9387_10.4.42.243\meta.json | ea24b6e72cbda5da6dc2b48e9427588d1e40efb6d84bf26fafc8822a76f351f2
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9389_10.4.42.243\meta.json | b6156a336a746ad83f250b42c7559960dd3d6fc2dc04397ef94fe03c9c90c68a
C23 | sha | T5\cl1265_ndpnet06_243_zero_parallel\APPROVAL_CL1265_NDPNET06_243_CONCURRENT_ZERO_r2.md | 14b63c77c58da0ee8242f391f980c686930e91eadde839b73bdd2e0704fba051
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\REPORT_CL1265_START_243_r2.md | d01af6200cfccbe75306aa4f8f7a3a1fb357fd42cef2b66c1e514c871ba3df16
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\stage.sh | 486aa13a8253cb85f75c96989ac072e5ce67ca5cb57e94969cb8da12f2261543
C26 | sha | T5\cl1249_ndpnet08_host_placement\RECORD_CL1249A_OWNER_AND_243_ZERO.md | abb461c9d1e767ca77fcd8d6675992f46931243249bbb5a89d204a101ee3ec2c
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9377_10.4.42.243\stdout.txt | a638a0b0ad86f60e67b4ad9cb9b971b09df018d2d6a632418d22b97cbcd71c7e
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9395_10.4.42.243\request.txt | 944a865715a1112fcd81a0f6efda658aff6199e61beb26cd77d0ec60f1c36b2a
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\deployed.tsv | cb3c407518040255edfc5526ab4bb2bb03116cf4cb33e44c0ee8d9d462c0ad91
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
