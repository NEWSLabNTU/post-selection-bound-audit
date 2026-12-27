# 派发 CL1017：DenseTNT 噪声在 139 上的准备与零幅重现测试（正幅另放行）[C01]

Tier 1 - 判错的代价是 139 上的噪声跑出来却过不了闸 V，或部署拖到 139 空出之后；恢复途径：本件只部署和跑零幅，不读标签，可重做 [N01]。
Action: run [C02]

写于 2026-12-11 18:44，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211_CORR01.md` 的会话 [C03]（「NDPNet 和 DenseTNT 训练准备（2）」）。本件与 CL1017 补充（118 上的测试）并行，互不依赖 [C04]。

- **依据：** 负责人 18:40 同意 139 接 DenseTNT 06 或 07 的噪声，并要求“快点做准备工作” [C05]。
- **139 何时归你：** MTR WOMD 07 证书算完、验收之后。MTR 线已接到通知，不再往 139 排任务 [C06]。之前只做不占卡的部署。
- **允许用子代理和工作流：** 代理的结论要由保存下来的脚本重新推出，才能写进交付。检查纪律 v4 照旧 [C07]。

## 1 第 1 步：139 只读前提（一次查完，一起报告，满足就接着做）

1. `nvidia-smi`：卡型、显存，以及卡上的进程。MTR 07 证书进程只看不碰 [N01]。
2. 各可写盘的可用字节，尤其 /var/tmp。139 的 Lab Drive 是只读挂载 [C08]。MTR 07 的两份账本在 /var/tmp 原位，不碰 [N01]。
3. 系统架构、驱动与 CUDA 版本。和 133 对照，因为零幅要逐位重现 133 写的账本 [N01]。

## 2 部署（现在就做，不占卡）

- 在 139 上建一个新目录，放进下列内容：
  - DenseTNT 运行环境：照 133 的复制或重建，torch 与 CUDA 版本和 133 一致；
  - 噪声入口 r3 [C09]；
  - DenseTNT 20261006 权重；
  - 首小时那 95 窗的原生输入；
  - 06 主账本中这 95 窗的行，作比对用 [N01]。
- 全量 5,858 窗的原生输入也一并拷过去，正幅要用。拷前先 df；放不下就停下，报所需字节和可用字节 [N01]。

## 3 零幅重现测试（139 GPU 空出后）

- 用入口 r3，只跑零幅三臂（主臂、R0、V0），用 06 权重、首小时同样的 95 窗，逐行逐位比对 06 主账本 [C10]。
- 再报每次前向的毫秒数，以及测试期间每 10 秒的卡上进程采样。139 若没有别人共卡，这组数正好回答 133 上那个 1.48 倍的差 [C11]。
- **不跑正幅。**
  - 逐位全部相同：交付后停下，等正幅放行；
  - 有不同：报行数与最大绝对差，然后停下 [N01]。

## 4 已定事项（写进合同 r3）

N2 不含 O。依据是登记第 55 行：N2 重算的是原生、全部合法删除、全部合法替换 [C12]。O 不在其中，闸 V 也照这个口径比对 [N01]。

## 5 交付（交付后停下）

写在 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\` 下，内容：

- 第 1 步的读数；
- 部署的摘要；
- 零幅比对结果；
- 每次前向的毫秒数与卡上进程采样。

交付末尾附 claims 块，并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。

**禁止：** 跑正幅；读标签；碰 MTR 在 139 的进程与文件；碰他人进程；用 sudo [N01]。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl1016_cl1005_dev_gate_and_ndp08_placement\GATE_CL1016_CL1005_DEV_AND_NDP08.md | c4fb617332fc8c35a346ad41b247185e216ef1f793549e20c6d990629d62dd0e
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 05657435c8ebc7aab1b301273521e0e5c9fb64d4713d2aaacbb65ea13c674061
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211_CORR01.md | 1983555a20a59bf6d2c48382dfeaeeaaaadfca86831aa64133ecb01d7c6d7b46
C04 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_CL993_TASK3_REPLACED.md | 15be8f4b7555bd6b583a03cdd7bf2ccec8864bddf51915c4924338488660d5d4
C05 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1840_CARDS_133_139.md | 7 | contains "那就需要快点做准备工作"
C06 | sha | T5\cl1017_ndp08_243_and_118_reuse\DISPATCH_CL1017_MTR_WOMD08_LEDGERS_133.md | 66902957b09f586005e5550e0bea2c8ce3a90b5280e131c1361bca5dff7bee4b
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 8486 | contains "139 NAS 只读"
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 05657435c8ebc7aab1b301273521e0e5c9fb64d4713d2aaacbb65ea13c674061
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_N0_FIRST_HOUR_20261211.md | 43215c2869b934f38a7d8495f01d4ceff7ae1e7b74f7b6d3478584901a86a3cb
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CAUSE_LEDGER_VS_ENTRY_RATE_20261211.md | f943c249d7041c86455488878751c2d2d1c5fa5b7e5391c76ee62aac86841ede
C12 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 55 | contains "原生、全部合法删除、全部合法替换"
N01 | nocode | coordinator's preparation dispatch for DenseTNT noise on 139; zero amplitude only
```
