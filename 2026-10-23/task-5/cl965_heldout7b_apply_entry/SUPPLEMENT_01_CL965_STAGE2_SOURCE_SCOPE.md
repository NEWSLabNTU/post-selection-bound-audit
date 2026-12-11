# 补充 01（CL965 第二阶段）：补两份源文件的读取授权

Tier 1 - 只补只读授权，写错的代价是执行方再停一轮；恢复途径是按本件所列路径重核。本件不放行任何真值读取、留出访问或删除。[N01]
Action: run
写于 2026-12-05 23:42，会话「留出线7b」。收件方：交付了 `T5\cl965_heldout7b_apply_entry\exec2\STOP_CL965_STAGE2_SOURCE_SCOPE.md` 的执行会话 [C01]。本件补充第二阶段派发 [C02]，其余各节不变。[N01]

## 1 停下是对的

两份源文件确实不在第二阶段派发的访问块里 [C01]。缺的原因在我：派发第 1 节第 5 项只写了“若不在任务目录内就找出来”，没有把找到的位置列进访问块 [C02]。照停是对的，这一轮不算执行方的偏差。[N01]

## 2 补的授权（只读）

1. `cl78_window_counts_v2.py`：在任务目录内，`T5\cl86_training_gate_prep\sevena\cl78_window_counts_v2.py`。Stage 2 修订冻结件第 58 行指的就是这一份 [C03]。我在本机算得的摘要见 [C04]；你读之前先自己算一遍，不同就停下。[N02]
2. `eligibility_v1_0_1.py`：CL82 报告把 `NL` 定义为 `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23` [C05]，所以文件在 `NL\task_A\code\eligibility_v1_0_1.py` [C06]。只读打开这一个文件，不列、不读同目录或上层目录的其他东西。读之前先算摘要，必须等于登记的 0de57301… [C07]。[N02]
   - 本机找不到这个路径，或者摘要不符：可以在 243 的 `/mnt/disk1/thsxw/unitraj_av2_v1` 下只读找同名文件，摘要相符才用。找到时报出路径；还是没有，就停下。SSH 照旧经包装器 [C08]。[N02]
3. 两份都只读，不复制进别的目录；需要导入时，从原路径导入，或者先把它的字节复制到 `exec2\`，并核对复制后的摘要。[N02]

续做第二阶段派发的 A 至 C 部分，交付要求不变。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同第二阶段派发
```access
READ   | pc  | T5\cl86_training_gate_prep\sevena\cl78_window_counts_v2.py
READ   | pc  | D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\code\eligibility_v1_0_1.py
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | pc  | T5\cl965_heldout7b_apply_entry\exec2\*
```
```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\exec2\STOP_CL965_STAGE2_SOURCE_SCOPE.md | fa51b621d9ecbfac6b40e380fcfe079893ec84b57aae611d6e2272f97bac28e8
C02 | sha | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE2.md | a28897d620932a81e977498049227e0a4349db6e8029443fbe0b6ce161235161
C03 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 58 | contains "T5\cl86_training_gate_prep\sevena\cl78_window_counts_v2.py"
C04 | sha | T5\cl86_training_gate_prep\sevena\cl78_window_counts_v2.py | c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9
C05 | line | T5\cl82_dev_v1_evidence\CL82_REPORT.md | 6 | contains "`NL` = `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23`"
C06 | line | T5\cl82_dev_v1_evidence\CL82_REPORT.md | 65 | contains "NL\task_A\code\eligibility_v1_0_1.py"
C07 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 341 | contains "0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945"
C08 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 本会话的安排与对停止记录的判断
N02 | nocode | 补的读取授权与执行步骤
```
