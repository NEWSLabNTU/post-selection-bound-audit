# CL722 补充 10：nuPlan 续传改绑你交的三份候选；WOMD 上传在 CL739 第 2 阶段及以后不再等它

Tier 2 - 写错的代价是续传超过护栏拖慢第三颗 Wayformer，或上传干扰一个查不明的登记作业；恢复途径是续传与上传都逐文件按源端摘要核对、可断点续，护栏与停下类别照旧。
Action: run [cl722_mtr_trial_dispatch/records/supp08_09_20261201/relay_pc_08_candidate.py]
写于 2026-12-01 11:44，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交出 `STOP_CL722_SUPP08_RELAY_BINDING_20261201.md` 与 `STATUS_CL722_SUPP09_OWNER_MOUNT_20261201_r2.md` 的执行会话 [C02][C03]。把关记录 [C04]。发出本补充即批准下面两节的运行。

## 0 审查方的错

补充 08 第 1 节绑定了 `supp06_relay_pc_r2.py` [C05]，但这份脚本从 16 MiB/s 起步 [C06]，接收端在训练结束后拒绝、并往原文件名写 [C07][C08]，与补充 08 自己的文字（12 MiB/s、训练结束后照传、新文件名接续）矛盾 [C09][C10]。你停下是对的。

## 1 nuPlan：改绑三份候选，续传 0009–0020 批

- 我已逐行读过三份候选，按摘要绑定：
  - 控制端 [C11]；
  - 接收端 [C12]；
  - 部署脚本 [C13]，它内嵌的源码与接收端逐字节相同（我已核）。
- 照你报告第 2 节的做法部署并运行。补充 08 第 1 节的护栏、停下类别与纪律 E 情形照旧 [C09]。
- 第三颗 Wayformer 若以正常结束以外的任何状态结束，接收端会拒绝 [C14]。这时停下报告，不改守卫。
- 组装好的文件落在 `relay_supp08_v1/<批>-a<次>/` 下 [C15]，与 0001–0008 的目录不同。交付里给出 0001–0020 每批三个文件的最终路径与摘要，CL829 的训练入口按它取路径 [N01]。
- 第一次在 142 上跑时，旧前缀比对是真实环境里首次走到的分支 [N02]。比对不符即停，这是候选自己的行为 [C16]。

## 2 WOMD：改上传的等待条件

**理由（已核与推断分开）：**
- CL739 的抽次个数 B 取 19 还是 9，只看它第 1 阶段的实际墙钟 [C17]。第 1 阶段是恒等运行与抽次 1 [C18]，第 2 阶段是抽次 2 至 B 的零档 [C19]。
- 你读到在跑的两组是 `F1_d04_*_k00` 与 `F1_d05_*_k00` [C20]。按 CL739 自己的组名（`F1_d01_*_k04` 是抽次 1 的第 04 档 [C21]），它们是第 2 阶段（推断）。所以 B 已定。
- 之后 CL739 没有再读墙钟的决定。每组时限约为最大实测的 16.8 倍 [C22]，空闲类 I/O 的上传够不着。
- 你的等待在第 1 阶段是对的；到了现在，再等下去只是把 WOMD 推迟到 CL739 全部结束（预算上限 168 h）。

**新的条件（写进你自己的上传工具的新版本，理由写在文件头，旧版本保留）：**
1. 每次检查时，把本账户的 GPU 计算进程与匹配到的进程逐个按命令行归类。只读 `ps` 与 `/proc/<pid>/cmdline`，不打开 CL739 的任何文件 [N03]。
2. **CL739 进程，组名里的抽次号 ≥ 2：** 不挡。
3. **CL739 进程，组名里的抽次号是 00 或 01，或者从命令行读不出组名：** 照旧等。
4. **`train_entry.py` 或其他登记训练：** 能读到它自己的逐步计时，就照补充 08 第 2 节第 4 步的 +10% 规则限速 [C23]；读不到就等。
5. **1095933、1095936 及其他归不了类的本账户进程：** 先在第一次读回里写明它们的命令行。归不了类的照旧等，并在交付里报告 [N04]。
- 上限保持 48 MiB/s，nice 19，idle 类 I/O [C24]。
- 先结束你自己那个正在等待的试传进程（它是本任务的进程），再用新版本从试传开始。证书、逐文件核对与续传规则不变。

## 3 交付

- 照补充 08 第 4 节，可以分两次交。
- WOMD 那次交付附：新上传工具的路径与 SHA-256；每次检查的归类读数；试传速率；落地证书。
- 交付后停步。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl722_mtr_trial_dispatch\STOP_CL722_SUPP08_RELAY_BINDING_20261201.md | e78bd2c2a15da4d7535ffa9dd8bdce00b1400edf68cf907b9445a16a12f4b4b9
C03 | sha | T5\cl722_mtr_trial_dispatch\STATUS_CL722_SUPP09_OWNER_MOUNT_20261201_r2.md | 0c2ab2e087f2d2cf5043f9dae2e62295e7b3f4b7c7de460807b49cacced2427e
C04 | sha | T5\cl722_mtr_trial_dispatch\GATE_CL722_RELAY_STOP_AND_WOMD_WAIT_20261201.md | 77ed11996d4ada5eb056539f47295b2e60ae17bb60f0b78a1dd692735a8653dd
C05 | sha | T5\cl722_mtr_trial_dispatch\supp06_relay_pc_r2.py | d58c9f1d8ca2e671ab07ccc83c4236bf918fec698196d3b47314e3a18ebb3c4d
C06 | line | T5\cl722_mtr_trial_dispatch\supp06_relay_pc_r2.py | 24 | contains "LIMIT = 16 * 2**20"
C07 | line | T5\cl722_mtr_trial_dispatch\supp06_relay_142.py | 39 | contains "return active_wayformer(), w, snapshot(w)"
C08 | line | T5\cl722_mtr_trial_dispatch\supp06_relay_142.py | 128 | contains "os.pwrite(fd, data, start + count)"
C09 | line | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_08_CL722_RELAY_RESUME_AND_WOMD_TO_LABDRIVE.md | 10 | contains "上限照你上次降到的 12 MiB/s。训练结束后不再受这条线约束"
C10 | line | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_08_CL722_RELAY_RESUME_AND_WOMD_TO_LABDRIVE.md | 13 | contains "用新文件名接续"
C11 | exec | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_pc_08_candidate.py | 0644af5e59cd6e6f0228b92c7e6050b7066bebbef50478263feef8a45e8c279b
C12 | exec | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_receipt_142_candidate.py | bf8d668c03e65fa0c691bc60917b7e4c87d6273eabf7e38cde2fe0030686da6d
C13 | exec | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\stage_relay_receiver_142_candidate.sh | 5fb42fa70a3f8d2692fa96f14cb2590b97ece33b4a566876ed2a34524c9feeb6
C14 | line | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_receipt_142_candidate.py | 52 | contains "raise ValueError('The third seed lacks an active or normally completed binding')"
C15 | line | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_receipt_142_candidate.py | 15 | contains "ROOT = OLD / 'relay_supp08_v1'"
C16 | line | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_pc_08_candidate.py | 135 | contains "raise ValueError('Source and certified old destination prefix differ')"
C17 | line | T5\cl734_cl733_final_check_gate_and_design_r6\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_4.md | 43 | contains "设 E₁ 为第 1 阶段实际经过的墙钟小时数"
C18 | line | T5\cl734_cl733_final_check_gate_and_design_r6\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_4.md | 39 | contains "恒等排列运行（两项策略）；第一族抽次 1 的全部档与形式"
C19 | line | T5\cl734_cl733_final_check_gate_and_design_r6\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_4.md | 40 | contains "第一族抽次 2 至 B 的零档"
C20 | output | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\241_timing_check02_stdout.txt | regex groups/F1_d0[45]_(P_del_del\|G_direct_main)_k00/ | exactly 2
C21 | line | T5\cl739_v1_3_and_stage0_dispatch\REHEARSAL_SUMMARY_CL739.md | 7 | contains "F1_d01_P_del_del_k04"
C22 | line | T5\cl784_cl739_prelaunch_r2\WALK_ADDENDUM07_DELTA_20261130_r3.md | 15 | contains "时限约为最大实测的 16.8 倍"
C23 | line | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_08_CL722_RELAY_RESUME_AND_WOMD_TO_LABDRIVE.md | 31 | contains "不使它变慢超过 10%（以它自己的计时为准）"
C24 | line | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\womd_owner_mount_241.py | 26 | contains "CAP = 48 * 2**20"
N01 | nocode | 对交付内容的要求，不是代码行为
N02 | nocode | 对演练覆盖范围的描述，来自执行方报告第 2 节
N03 | nocode | 对执行方读法的限制，不是代码行为
N04 | nocode | 对归类与停下的要求，不是代码行为
```
