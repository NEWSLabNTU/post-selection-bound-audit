# CL1219 | 241 两卡终态、缺件修复与交接回执 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-14 22:07 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 已核　12 月 14 日，台北时间

| 作业 | 结束记录或末行 | 处置 |
|---|---|---|
| AutoBot 多对象 WOMD，CL1178 R4 | 241 GPU0，12:36:52 至 13:08:50，EXIT rc=0 signal=none，console.log 末行 EVIDENCE COMPLETE，子进程失败 0 [C02][C16][C17][C18] | 单次正常结束。没有重复启动。结束凭据不代替结果裁定 [C17][N01] |
| CL1191 GPU0 补量 | pos06/pad_r2_job.log 从 20:30:20 到 21:01:23，W4_END rc 0 [C02][C13] | 原先同名失败尝试不代表这次补量的终态 [C01][C02][C13] |
| MTR 06 零幅 | 首轮 GPU0 20:29:58 rc 0，主队列 order 20:46:53 rc 0。辅助 1b 15:14:36 完成 750–1500，持续记录 HOLD，21:02:54 等满 21600 秒，21:02:55 rc 4 [C02][C03] | 辅助队列在下一步前超时。21:03:10 已释放相应段，无段中断点待续 [C02][C03][C06] |
| 原预计 21:15 的补位 | last_row.log 17:51:41 挂起，21:03:12 LR_GO，21:03:32 LR_STARTED。GPU0 1500–2250 于 21:30:21 ROW_DONE，NONE_LEFT，RUN_241_GPU0_END 和 LR_END 均 rc 0 [C02] | 已接完。133 读到 8/8，未重跑 1b [C06][N01] |
| MTR 08 GPU1 | 启动等待器 20:49:08 rc 0，主机核对 20:49:19 PASS。21:49:22 末行为 S08_WAITS_FOR_ROWS。22:06:23 认领 4500–5250，22:06:25 段核对 rc 0，22:06:30 开始计算 [C03][C04][C05] | 22:06:45 子进程 1334711，父进程 1023504，GPU1 占 6608 MiB。尚无计算结束码，5250–5858 已入同一队列 [C04][C05] |

21:56:55 和 22:00:30 未见我方 GPU 进程，活着的是 mtr08_gpu1_run 与 mtr08_share，wf31_cl1019_a01 窗格已退出。22:06:45 GPU0 仍有其他进程，余 26849 MiB，GPU1 余 23235 MiB。没有终止或改动其他进程 [C02][C03][C05][N01]。

## 已核　为何等段

133 于 21:31:36 满足搬段条件，随即报 FileNotFoundError。部署脚本把 read_move_241.sh 放在 241，漏列在 133。正式 Mover.read 在进入 NasMover.call 前已求值 read_bytes。演练直接取共享读数，跳过了这个读文件动作。证据指向初装漏件，无目录清理证据。后续按完整运行依赖清单逐件对照，包括适配器调用前求值的文件 [C06][C09][C19][C20][C21][C22][C23][N01]。

负责人授权以更正后的原件摘要为准。补前逐项的 10 件清单见 C09 和 C06，9 件一致。22:04:56 独占新建下列原件，补后 10 件均 MATCH [C06][C07][C09][C10][C23]。

```text
/var/tmp/thsxw_mtr08_move_133_20261214/read_move_241.sh
aa449dcb4ea71329757de9650d48a2188bc61fbe526b98d286aeefd775337216
```

原 tmux 自动按原式取两段。22:05:18 发出，22:06:18 241 确认 ROWS_PLACED，22:06:20 发端 M3_END 0，接收和队列读回均同摘要。认领行内时间来自另一主机，未对钟，不用它反推时延。未手工改表、重启、删除、读取真值或改登记 [C04][C05][C07][C08][N01]。

```text
/home/thsxw/mtr_formal_241/cl1138_gpu1/s08/ROWS_S08.json
33cdd24b00e85e5eb70d6e44ce7bf0e3d96f08857dadded87788e7af0e0e071c
```

## 排程判断

GPU0 下一项为 AutoBot 多对象 nuPlan 留出。WOMD 已结束，仍须收齐结果审查、分组补充、Q6 留存决定、最终复审与负责人签字，未挂。CL1200 排除 GPU0 接 08。GPU1 已有原队列接 08 两段。候选 Wayformer WOMD P7 须等 P6、生成及另批。当前批准范围中未找到可在两卡等待期另插的任务，开新任务或变更卡号和范围须另裁定 [C11][C12][C14][C15][C17][C24][N01]。

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8997_10.4.42.241\stdout.txt | 978e95c0a3f7c14e17722f5ebdca110c8dc21a3b7ae9532d1f1d090d504afa6c
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8998_10.4.42.241\stdout.txt | f674e0fabc88f314473bf17c387803fe1607844f548c726ce3e9dc2a237477f3
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9000_10.4.42.241\stdout.txt | 556bd468035444d9bd522c27e488577137da76cf4c3991e2e75282053718a293
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9004_10.4.42.241\stdout.txt | a9670b9b04f7a01ad20cbd0529417cea5f0b0089a10231f5eb7750d36bf6a229
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9005_10.4.42.241\stdout.txt | 23aeef7d11bc062611b9ec6986206c0bbf28fb501a831590adf2de1417043981
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\CL1219_133_pre.txt | 31063547235e978e977681e6991ea5e5468129fa4feaa40fcdf702547ca9b766
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\CL1219_133_supply.txt | fbe22f9f74cc51319856e4ceaf342e2a8758003abbccf26270d71b783ad276fa
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\CL1219_133_end.txt | 8e3b2ff719ec60d7efd99484f4658ffe2e93fad61a0664bf743d03e1135b3c75
C09 | sha | T5\cl1219_241_runtime\PLAN_CL1219_RESTORE_r4.md | a44dc551f6e626089263e8d64b030c222dc445cd6725bdd5e3024f407da10622
C10 | sha | T5\cl1219_241_runtime\CLAIMS_PLAN_CL1219_RESTORE_r4.txt | fc526cbc27803efd6ff0471f0000254f0fcfc3cea0260365b25f7ad754c7bcfe
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\REPORT_CL1191_01_SERVER_WAITERS_ROWS_DONE_GPU0_PLAN_20261214.md | d7d0f26c0303c315b7d4f22892834354aebd945edbe4b085b6af639aeb3330e7
C12 | sha | T5\cl1200_ruling_mtr_womd_241_gpu0_no_s08_rows\RULING_CL1200_MTR_WOMD_241_GPU0_NO_S08_ROWS.md | ceff9d0ca72e628f96662855334314660de8820055fb549d2bc36c0b29ba8575
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\REPORT_CL1191_02_PAD_20261214_r2.md | c16bc256ee2f1592dbe78734e46c1a2267ba7072000abf3545868e7f2b775bd0
C14 | sha | T5\cl1208_multiobj_heldout_prelaunch\GATE_SIGN_CL1208_HELDOUT_MULTI_DRAFT.md | 1c09eee93da29f6ffdb4065e6be8971d9cdb009e8f2f0ba3fb7b2910ba7d4f27
C15 | sha | T5\cl1204_wf_womd_s08_p6_p7_supplement\SUPPLEMENT_CL1204_WF_WOMD_S08_AFTER_P6_r3.md | 6ee2f8cbedefbd99b5f84b8d5cb30d6179574a1328069813d1bc4b716354bcb5
C16 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\EXIT | ea320390106466de7c33ddac8d4f26a45c8983820546a55933189a90898782d2
C17 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\DELIVERY_CL1178_MULTIOBJ_WOMD_FORMAL_RUN.md | 43266ac6611c17c1b4ca6de12a27fdc54f1ee0e8b94a1fdd1f43dd00aee619c8
C18 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\W1_01.txt | 4702d636cd1a19fc135b40f05627f4325c75c1301c8185f05cf193a7337c41fa
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_133.py | 4a524a88263795c92aa7d7dcedac5c6abdb872a6f0420f0b5fc05dc0244e40bb
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_s08.py | b3eafad5e5536c3d34f29ffc8edcb6db736a746a7d94f2c82748b5d2c0bf9051
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\c_place_133.sh | 8525cea7db9a6a072f2ec738112a840caf9d4e33abb88e3663ff0e0abf8a131a
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\c_place_241.sh | 03b285315ae5a5e53af136cac6676ac3c386826368cf63314607b33b220183a6
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\read_move_241.sh | aa449dcb4ea71329757de9650d48a2188bc61fbe526b98d286aeefd775337216
C24 | sha | T5\cl1213_autobot_complexity_dev_plan\REVISED_CL1213_AUTOBOT_COMPLEXITY_STEP3_r3.md | 29a25b304dbb56cc8773477ef49fae35cf2c2fc44a823d44a8cdd44dd7993ba5
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
