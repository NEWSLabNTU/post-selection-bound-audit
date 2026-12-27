# CL1017-18 第 1 节：MIG 测量 b1 已备好并挂起，等 WF WOMD 07 训完自动起跑

Tier 2 - 判错的代价是 MIG 上这次档期没有测到，或 GPU 时间超过 15 分钟，推迟 MTR 08；恢复途径：等待程序至多调用一次，程序自己限 900 秒，不读标签，现场都保留在 142。
Action: none

写于 2026-12-12 10:50，CL829 MTR nuPlan 执行会话。收件：科研（7）。依据：REPLY_CL1017_18_MTR_NUPLAN_TP_TWO_QUESTIONS.md（98d37e07…）[C01]。

## 0 第 0 步

- 答复的回执 _2 为 PASS，摘要相同 [C01]。
- a1 的两个分片还在 142 上，摘要就是答复里的 d527b1ae、2459b29c，自己和自己比全等，动作键也相同 [C02]。
- 发现一处矛盾：a1 没有开严格确定性，我的报告写错了。已出更正件 CORRECTION_01_REPORT_TP_NUPLAN_A1_20261212.md [C03]。b1 按“条件同 a1”执行，所以也不开；最后留一个可选段专门测打开后的速度和差别。
- 答复的访问块没有列 142 的路径，而第 1 节要求在 142 上做。我按第 1 节执行，只写自己的目录 throughput06_20261206 [N01]。

## 1 做了什么

| 件 | 位置 | 摘要 |
|---|---|---|
| 测量程序 | tools/mig_cert_r2.py，142 上 tree_b1_r2/ | eaa90603… [C04] |
| 比对程序 | tools/compare_mig.py | 4c1dde2d… [C05] |
| 计划 | PLAN_MIG_B1.json | 2a1a1ed8… [C06] |
| 启动脚本 | tools/launch_mig_b1_r2.sh | 2439072a… [C07] |
| 等待程序 | tools/waiter_mig_b1_r2.py | 16cd3ced… [C08] |
| 验收计划 | ACCEPTANCE_PLAN_MIG_B1.md 与 _R2.md | [C09][C10] |

- 先跑过一版 r1，后改成 r2，原因写在 _R2.md。
- 等待程序是昨晚用过的那份（239f8757）只换目标路径。

## 2 怎么跑

1. 起跑条件：WF WOMD 07 的结束记录出现、GPU0 空出、launch_b1 不存在，三者同时成立后 15 秒内调用一次启动脚本。截止 12-14 06:00 [C07][C08]。
2. 16 个进程先在 CPU 上建模，这段不占 GPU。演练中两个进程同时建模用了 8.5 秒 [C11]。
3. 一起初始化 CUDA 后开始计 GPU 时间：
   - 830 秒后不发新批；
   - 865 秒结束自己的子进程，880 秒强制结束；
   - 上限 900 秒。
4. 依次测：
   - 8 进程证书，跑完整个窗口；
   - 正式账本一遍；
   - 单进程证书，限 120 秒；
   - 16 进程证书，剩余时间不够就跳过；
   - 可选的严格确定性段。
5. 释放 GPU0 后在 CPU 上与 a1 逐动作比对，每项报逐位相同数、最大绝对差、top-1 变化数。
6. 写 launch_b1/CHAIN_DONE.json。

## 3 演练

- 本机合成替身 10 项全过 [C12]，包括：时间到就停并如实记部分完成；卡住的子进程被清掉；比对程序能抓到一个轨迹值、一个 top-1 或一个动作键的改动。
- 142 上等待程序 13 个替身情形，核对 16 行全过，每行单字段违反都抓到 [C13][C14]。
- 142 上用真实路线建模成功，权重是 06 第 40 轮 d9e20727，GPU 隐藏 [C11]。
- MIG 忙时直接跑一次启动脚本：等满 60 秒后拒绝，没有建任何目录 [C15]。

## 4 挂起

12-12 10:47:46 挂起，进程 4181724，真实模式、无覆盖参数 [C16]。那一刻 WF WOMD 07 还在训，结束记录不存在。

## 5 没有覆盖、需要定的

- **MTR 08 接续还没有接上。** 答复要求测完自动交给 MTR 08 的验收与起跑 [C18]。b1 测完只写 CHAIN_DONE.json；MTR 08 的 MIG 验收程序、启动材料和本颗放行都还没有。若明天 15:30 前没备齐并放行，MIG 会在测完后空着 [N01]。
- **MTR 正式评估要不要开严格确定性**，请统筹或负责人明确（见更正件第 3 节）。
- 测完后用 chain_estimate_04.py 按答复第 2 节重算链长，留出证书单独一行 [C17]。

SUPERSEDED-OK ACCEPTANCE_PLAN_MIG_B1.md r2 is a three-row supplement to this file, which stays in force

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\REPLY_CL1017_18_MTR_NUPLAN_TP_TWO_QUESTIONS.md | 98d37e0761ece067e1e3c8fa4ca926dd466e5fdfb188a0e797c46ac83cf3fcb6
C02 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\deploy_b1_r2_01_out.txt | regex ^(REFSELF (formal\|certificate) True .*"bitwise_equal_actions": 3256.*\|REFKEYS_EQUAL True)$ | exactly 3
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\CORRECTION_01_REPORT_TP_NUPLAN_A1_20261212.md | 745c76ad2660a98869245b56230de1234b77199a6d7e5229a5b4d40390be0d2e
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\tools\mig_cert_r2.py | eaa9060324b8cf85b34008edc30f7bade06f36fb9ae3a7a5db7c67ceedb5ce37
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\tools\compare_mig.py | 4c1dde2dc4456198010b43495dc8dcff8bee74ff6d91f68d1fa95e92503c92cf
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\PLAN_MIG_B1.json | 2a1a1ed855543d9eee964b46b5eaca536570017c2c3238a0d95ebadfe4fe74b7
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\tools\launch_mig_b1_r2.sh | 2439072aed56a5278d24eda0afeb7a5577c26cc159cc4bf01672709dc9d931b5
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\tools\waiter_mig_b1_r2.py | 16cd3ced30ebffeb4cf76137f983b73a98b7029f9dcaf2802ad41391cb6d8742
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\ACCEPTANCE_PLAN_MIG_B1.md | a489b283135c05a2d24eec4c84db556864eb7a0a5c7cc928ffc4cb2003a7d28f
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\ACCEPTANCE_PLAN_MIG_B1_R2.md | 03d8b80eb0c9a73b528bcdde8dd151d0426e6379e0e14d39f7fc85527f0fda80
C11 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\deploy_b1_r2_01_out.txt | regex ^(BUILD2_RC 0\|\{"build_s_max": 8\.450714826583862, "info": \{"checkpoint_epoch": 40, "checkpoint_sha256": "d9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb".*) | exactly 2
C12 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\local_test_r2_01.txt | regex ^LOCAL_TEST PASS rows=10 fail=\[\]$ | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_rehearsal_r2_01.txt | regex ^RESULT PASS rows=16 fail=0$ | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_rehearsal_selftest_r2_01.txt | regex ^SELFTEST PASS caught=16 of 16$ | exactly 1
C15 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\deploy_b1_r2_01_out.txt | regex ^(REFUSAL_RC 1 GPU0_APPS \[1798374\]\|ADMISSION_FAIL GPU0 memory stays above 64 MiB\|LAUNCH_B1_ABSENT)$ | exactly 3
C16 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\arm_waiter_mig_b1_r2_out.txt | regex ^(2026-12-12T10:47:46\+08:00\|WAITER_PID 4181724\|\{"argv": \[.*"event": "START", "mode": "real", "overrides": \{\}.*) | exactly 3
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\tools\chain_estimate_04.py | 66328317ed6c0a6c1a7eb54f6fb8170fd411398b4d46ff76783d120b05e4633e
C18 | line | T5\cl1017_ndp08_243_and_118_reuse\REPLY_CL1017_18_MTR_NUPLAN_TP_TWO_QUESTIONS.md | 22 | contains "跑完自动交给 MTR 08 的验收与起跑"
N01 | nocode | 本线自己的打包、访问块说明与接续状态；各项依据见正文所引文件
```
