# 把关记录：CL722 补充 08 的 nuPlan 续传停步与补充 09 的 WOMD 等待状态

Tier 2 - 写错的代价是续传超过护栏拖慢第三颗 Wayformer，或 WOMD 上传为保护 CL739 一直等下去、MTR 的 WOMD 训练推迟约一周，或反过来上传干扰了 CL739 一个按墙钟定的登记决定；恢复途径是续传与上传都逐文件按源端摘要核对、可断点续，CL739 的那项决定在它第 1 阶段结束时已经定下。
Action: none
写于 2026-12-01 11:44，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5）。所审：停步报告 [C02] 与状态报告 r2 [C03]，二者的提交检查回执都以 PASS 结尾。处置写在补充 10。

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 旧中继从 16 MiB/s 起步 | `supp06_relay_pc_r2.py` 第 24、132 行 [C04][C05] | 已核。补充 08 要的是 12 MiB/s 上限 [C06] |
| 旧接收端只认“训练在跑”，并往原文件名写 | `supp06_relay_142.py` 第 39、128 行 [C07][C08] | 已核。补充 08 要求训练结束后照传，并用新文件名接续 [C06][C09] |
| 停步成立 | 以上两行 | 成立。我方的错：补充 08 绑定的脚本与它自己的文字矛盾，我写派发时没有逐行对照被绑定的脚本 |
| 候选控制端 | `relay_pc_08_candidate.py` 全文 230 行，摘要相符 [C10] | 已读。上限 12 MiB/s，按波次分给 4 路；每波后按 Wayformer 步时比较，+10% 降到 0.75 倍，到 1 MiB/s 仍超就停；重试有上限（4 次传输重试、2 次整批重试） |
| 候选接收端 | `relay_receipt_142_candidate.py` 全文 323 行，摘要相符 [C11] | 已读。第三颗在跑时守护，正常结束时放行，其他状态拒绝；每块写新文件；组装后整文件摘要必须等于 243 证书 [C12] |
| 部署脚本 | `stage_relay_receiver_142_candidate.sh` 335 行，摘要相符 [C13] | 已读。只新建一个文件（noclobber），内嵌源码与接收端逐字节相同；没有删除命令 |
| 候选的合成演练 | `relay_candidate_selftest.json` [C14] | 执行方读数，6 项 PASS；是本机合成环境，真实 142 未跑，未核 |
| 产物位置 | 接收端第 15、293 行 [C15][C16] | 0009–0020 组装后落在 `relay_supp08_v1/<批>-a<次>/`，与 0001–0008 的目录不同。CL829 要按完成回执取路径 |
| WOMD 挂载与写读探针 | `241_mount_probe_stdout.txt` [C17] | 执行方读数（服务器原始输出），未核 |
| 上传在等什么 | `womd_owner_mount_241.py` 第 93–135 行 [C18][C19] | 已读。只要本账户有 GPU 计算进程，或有 CL739 / `train_entry.py` 进程，就不传数据、30 秒一查，没有上限（外层 `timeout 36h`） |
| 现在在跑的 CL739 组 | `241_timing_check02_stdout.txt` [C20] | `F1_d04_P_del_del_k00` 与 `F1_d05_G_direct_main_k00` |
| 组名的含义 | CL739 演练记录 [C21] | `F1_d01_*_k04` 是抽次 1 的第 04 档；所以 d04、d05 加 k00 是抽次 4、5 的零档（由命名推断） |
| CL739 哪一阶段受墙钟影响 | 补充说明 05 第 3 节 [C22][C23][C24] | 第 1 阶段是抽次 1 与恒等运行；第 2 阶段是抽次 2 至 B 的零档；B 取 19 还是 9 只看第 1 阶段的实际墙钟。抽次 4、5 的零档属第 2 阶段，所以 B 已定（推断，依据是组名与这三行） |
| CL739 之后各阶段与墙钟的关系 | 补充说明 05 第 3 节其余各行；走查 [C25] | 再没有读墙钟的决定。每组时限约为最大实测的 16.8 倍，空闲类 I/O 的上传够不着 |
| 另两个本账户 GPU 进程 1095933、1095936 | 状态报告第 2 节的等待事件 [C26] | 是什么没有查明。补充 10 要求先只读查明 |

## 2 结论

- nuPlan：停步成立，责任在派发。三份候选我已逐行读过，补充 10 按摘要重新绑定。
- WOMD：执行方的等待保护的是真实的东西。CL739 的 B 由第 1 阶段墙钟决定，代价表的慢估计 163.6 h 离 168 h 线很近 [C27]。但第 1 阶段已过，现在等下去只是拖时间，不再保护任何登记决定。补充 10 改为：CL739 处于第 2 阶段及以后时不挡上传；查不明的本账户进程照旧挡。

## 3 我的错

补充 08 第 1 节的绑定没有对照被绑定脚本的第 24、132 行，以及接收端第 39、128 行。“批准要点名我读过的脚本”这条规则早已有，TALLY +1。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl722_mtr_trial_dispatch\STOP_CL722_SUPP08_RELAY_BINDING_20261201.md | e78bd2c2a15da4d7535ffa9dd8bdce00b1400edf68cf907b9445a16a12f4b4b9
C03 | sha | T5\cl722_mtr_trial_dispatch\STATUS_CL722_SUPP09_OWNER_MOUNT_20261201_r2.md | 0c2ab2e087f2d2cf5043f9dae2e62295e7b3f4b7c7de460807b49cacced2427e
C04 | line | T5\cl722_mtr_trial_dispatch\supp06_relay_pc_r2.py | 24 | contains "LIMIT = 16 * 2**20"
C05 | line | T5\cl722_mtr_trial_dispatch\supp06_relay_pc_r2.py | 132 | contains "cap = LIMIT"
C06 | line | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_08_CL722_RELAY_RESUME_AND_WOMD_TO_LABDRIVE.md | 10 | contains "上限照你上次降到的 12 MiB/s。训练结束后不再受这条线约束"
C07 | line | T5\cl722_mtr_trial_dispatch\supp06_relay_142.py | 39 | contains "return active_wayformer(), w, snapshot(w)"
C08 | line | T5\cl722_mtr_trial_dispatch\supp06_relay_142.py | 128 | contains "os.pwrite(fd, data, start + count)"
C09 | line | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_08_CL722_RELAY_RESUME_AND_WOMD_TO_LABDRIVE.md | 13 | contains "用新文件名接续"
C10 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_pc_08_candidate.py | 0644af5e59cd6e6f0228b92c7e6050b7066bebbef50478263feef8a45e8c279b
C11 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_receipt_142_candidate.py | bf8d668c03e65fa0c691bc60917b7e4c87d6273eabf7e38cde2fe0030686da6d
C12 | line | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_receipt_142_candidate.py | 280 | contains "raise ValueError('Whole-file SHA-256 mismatch: ' + name)"
C13 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\stage_relay_receiver_142_candidate.sh | 5fb42fa70a3f8d2692fa96f14cb2590b97ece33b4a566876ed2a34524c9feeb6
C14 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_candidate_selftest.json | 64df850a16b73b1256bfe2bb95acef4655972956ec0d7e92ae319f0d0aaa6ea7
C15 | line | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_receipt_142_candidate.py | 15 | contains "ROOT = OLD / 'relay_supp08_v1'"
C16 | line | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_receipt_142_candidate.py | 293 | contains "folder = ROOT / f'{batch}-a{attempt}'"
C17 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\241_mount_probe_stdout.txt | b3279d7f00408d65758a5b8c0e93c4746221c7cd7dbfce4d75e1d4a6ffd45911
C18 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\womd_owner_mount_241.py | e37132da305ebf93c53896e1fe4e6688e8bf258b1c0d2d42b81b4d546da364de
C19 | line | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\womd_owner_mount_241.py | 123 | contains "re.search(r'/cl131/planted_signal_cl739/"
C20 | output | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\241_timing_check02_stdout.txt | regex groups/F1_d0[45]_(P_del_del\|G_direct_main)_k00/ | exactly 2
C21 | line | T5\cl739_v1_3_and_stage0_dispatch\REHEARSAL_SUMMARY_CL739.md | 7 | contains "F1_d01_P_del_del_k04"
C22 | line | T5\cl734_cl733_final_check_gate_and_design_r6\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_4.md | 39 | contains "恒等排列运行（两项策略）；第一族抽次 1 的全部档与形式"
C23 | line | T5\cl734_cl733_final_check_gate_and_design_r6\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_4.md | 40 | contains "第一族抽次 2 至 B 的零档"
C24 | line | T5\cl734_cl733_final_check_gate_and_design_r6\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_4.md | 43 | contains "外推值超过 168 小时，则 B = 9"
C25 | line | T5\cl784_cl739_prelaunch_r2\WALK_ADDENDUM07_DELTA_20261130_r3.md | 15 | contains "时限约为最大实测的 16.8 倍"
C26 | line | T5\cl722_mtr_trial_dispatch\STATUS_CL722_SUPP09_OWNER_MOUNT_20261201_r2.md | 14 | contains "CL739 PIDs 3780434 and 3806238 remained active"
C27 | output | T5\cl730_cl729_review_gate_and_design_r4\cost_sets_cl730_run1.txt | regex TOTAL_UPPER_19 g_sets=40 p_sets=30 hours_syn=58\.9 hours_slow=163\.6 | exactly 1
```
