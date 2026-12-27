# 更正 01：nuPlan 吞吐实测 a1 没有开严格确定性

Tier 1 - 若不更正，读者会以为 a1 按“highest 加确定性”测过，据此排正式评估的卡时；恢复途径：原报告不改，以本件为准。
Action: none

写于 2026-12-12 10:39，CL829 MTR nuPlan 执行会话。收件：负责人，转审查（6）、科研（7）。

更正对象：`REPORT_TP_NUPLAN_A1_20261212.md`（e1812e36…）第 2 节末段，“差别可能来自……和确定性设置” [C01]。我在对话里也把 a1 写成了“highest，确定性”，同样不对。

## 1 事实

- a1 没有打开严格确定性（`torch.use_deterministic_algorithms`）[C02][C03]。
  - a1 用的几个文件里没有这个调用 [C02]。
  - 正式训练入口只在训练主流程 `run_inner` 里打开它，a1 的建模路线不经过那里 [C03][C04]。
- a1 的 highest 精度没有问题：记录里三处都是 highest [C05]。
- a1 的结果在这张卡上可重复：正式账本 35 遍，分片摘要全部相同 [C06]。这只说明同一进程、同一张卡内可重复，不等于正式评估要求的确定性设置。

## 2 对读数的影响

- 速度读数照旧，但它们是“highest、不开严格确定性”下的速度。开了以后可能更慢，慢多少没测。
- CL722 的 MTR 段也没有开严格确定性，那段代码只对 Wayformer 打开 [C07]。所以它不能解释 a1 与 CL722 的速度差。能解释的只剩精度、卡、真实权重和其他条件。

## 3 需要明确的一处

负责人 12-07 裁定 MTR 正式评估用 highest，引的是 Wayformer 计划第 318–319 行 [C08]，而第 318 行同时写了“评估 highest、确定性” [C09]。MTR 正式评估是否也要开严格确定性，请统筹或负责人明确。MIG 测量 b1 最后有一个可选段，会量出打开后的速度和数值差别。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\REPORT_TP_NUPLAN_A1_20261212.md | 43 | contains "真实权重和确定性设置"
C02 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\check_a1_determinism_01.txt | regex ^NONE_FOUND$ | exactly 1
C03 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 558 | contains "entry_determinism.apply_mode(rt.torch, values['deterministic'], values['benchmark'])"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 515 | contains "def run_inner("
C05 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\accept_tp_a1_out.txt | regex ^T1\.4   PASS .*"formal_precision": "highest".*"matmul_precision": "highest".*"torch_reported": "highest" | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\check_a1_determinism_01.txt | regex ^ +35 "sha256":"d527b1aeb9a6d852e1fdb0e6d02b7ea2e9294e52302de6b4f3cb9e2e3e2a2e71"$ | exactly 1
C07 | line | T5\cl722_mtr_trial_dispatch\phase_c_run.py | 206 | contains "if mode == 'Wayformer':"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\OWNER_RULING_20261207_R3.txt | 3 | contains "依据 Wayformer 计划第 318–319 行"
C09 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 318 | contains "评估 highest、确定性"
```
