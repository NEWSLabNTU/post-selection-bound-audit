# 派发 CL1017：MTR WOMD 08 的正式账本与证书账本放在 139（07 证书验收之后）[C01]

Tier 2 - 判错的代价是 08 两份账本用错检查点、输入或批次，要整份重算（单进程证书估 27–62 小时）；恢复途径：开跑前逐项核摘要，失败停下、不自动重跑 [N01]。
Action: launch [C02]

写于 2026-12-11 18:58，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\RULING_20261211_S08_STOPS_SUPP01_CL1013.md` 的会话 [C03]（「MTR WOMD（241）」）。

**本件取代同目录的 `DISPATCH_CL1017_MTR_WOMD08_LEDGERS_133.md`（若已收到，以本件为准，133 版作废）。** 卡位改回的原因：负责人 18:55 同意 DenseTNT 噪声降为可选、卡位改回 [C15]，139 不再给 DenseTNT；MTR 08 回到 139 用和 07 完全相同的环境，不用移植 [N01]。

- **发出即放行这两份账本。** 负责人 18:40 已同意 MTR WOMD 08 的账本和证书 [C04]；18:55 同意改放 139 [C15]。
- **133 GPU0：** 06 证书算完后不再接 MTR 08，改给 DenseTNT 08 主账本，由 DenseTNT 线另行安排 [N01]。
- **输入、写入、去向与花费：** 08 终态检查点；139 上 07 运行目录里与种子无关的全量输入，只读复用；写 139 上的新目录；产出给后续 08 打分。花费是 139 的 5090 约一到两天 [N01]。
- **允许用子代理和工作流：** 代理的结论要由保存下来的脚本重新推出，才能写进交付 [N01]。
- **检查纪律 v4：** `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md`，从 `---` 读到末尾 [C06]。

## 0 第 0 步

本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节，否则停下。下列理由中，有文件或原始输出与之矛盾的，指出来并停下 [N01]：

- 07 在 139 的生产脚本把输入摘要写成固定常数，与种子无关 [C07]；
- 07 在 139 的运行目录就是这份输入所在处 [C16]。

## 1 开跑条件（全部满足才开跑）

1. **07 证书完成：** 07 证书在 139 上算完，回读 READBACK_PASS [C13]。
2. **08 训完：** MTR WOMD 08 在 241 GPU1 训完第 40 轮，有退出记录；终态检查点照 CL1013 第 3 节存了两份 [C09]。
3. **检查点到 139：** 检查点拷到 139，连同张量摘要回执，摘要与 241 上的一致 [N01]。
4. **139 磁盘：** /var/tmp 的可用字节够放 08 两份账本，按 07 两份的实际大小算；不够就停下报告 [N01]。

## 2 做法

- **生产脚本：** 照 07 在 139 的生产脚本 [C10] 与启动脚本 [C11] 各复制一份。只改这些：
  - 种子 20261008；
  - 运行身份；
  - 检查点路径与摘要；
  - 训练记录：轮数、步数、来源回执；
  - 运行配置的文件与摘要；
  - PYTHONHASHSEED；
  - 输出写到 139 上 /var/tmp 的新目录，输入用 07 目录里的 full_inputs（只读）。
- **不改的部分：**
  - 输入两份摘要照 07 [C07]；
  - 正式账本批次 128、证书批次 1 [C12]；
  - 先正式、再证书，各自回读 [C13]。
  交付里列出 07 与 08 两份脚本的逐行差异 [N01]。
- **卡位：** 显存门槛照 07 启动脚本 [C14]。
- **启动方式：** 脱离会话启动一次。看到第一条 LEDGER_PROGRESS 后放开等待，之后约每 60 分钟只读一次，直到出现 LEDGER_DONE 或退出记录 [N01]。

## 3 失败处置

不自动重跑，不拼接半份账本；停下报告日志尾、退出码、已存窗数。CUDA 启动超时与首批爆显存，照 SUPP01 的已有处置办 [C03]。

## 4 交付（交付后停下）

写在 `T5\cl829_mtr_formal_training_entry\exec\` 下的新目录，内容：

- 开跑条件的读数；
- 检查点摘要；
- 脚本差异与 08 脚本的摘要；
- 开跑时刻与首段进度；
- 结束时两次 READBACK_PASS 的原文。

交付末尾附 claims 块，并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。

## 5 禁止

- 读任何标签或真值；
- 碰 133 上 06 证书的运行与文件；
- 改动或删除 139 上 07 的账本与输入文件（输入只读复用）；
- 碰他人进程；
- 用 sudo [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl1013_coord_answers_mtr08_wfwomd
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl1016_cl1005_dev_gate_and_ndp08_placement\GATE_CL1016_CL1005_DEV_AND_NDP08.md | c4fb617332fc8c35a346ad41b247185e216ef1f793549e20c6d990629d62dd0e
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\run_womd_s07_139_20261210.sh | dd8ca7293206c6c05af1376528203fc2586ac702ef87e1c8eaf6c44e20e6ed13
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\RULING_20261211_S08_STOPS_SUPP01_CL1013.md | 06cf9fce97d636e629ffac7eb4e753bac4a4e35a94fdd5583cbfade78a942891
C04 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1840_CARDS_133_139.md | 3 | contains "回复原文：同意"
C05 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1840_CARDS_133_139.md | 5 | contains "139 接 DenseTNT 06 或 07 的噪声"
C06 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C07 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\womd_production_s07_139_20261210.py | 29 | contains "a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390"
C09 | sha | T5\cl1013_coord_answers_mtr08_wfwomd\DECISIONS_CL1013_MTR08_OOM_WFWOMD_P5_ARCHIVE.md | 987d038076778103b131ded569fa2c363c844c4aa0d7c41e140564f9b683a6db
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\womd_production_s07_139_20261210.py | 102ff3e833be49e947eeb1ad59d338b9908711fb19ed6dcb8d4ff0dd8ff8f9d0
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\run_womd_s07_139_20261210.sh | dd8ca7293206c6c05af1376528203fc2586ac702ef87e1c8eaf6c44e20e6ed13
C12 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\womd_production_s07_139_20261210.py | 50 | contains "size = 128 if packing == "formal" else 1"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\run_womd_s07_139_20261210.sh | 12 | contains "for step in formal certificate; do"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\run_womd_s07_139_20261210.sh | 10 | contains "test "$m" -ge 12288"
C15 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 5 | contains "都同意，尽快安排"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\run_womd_s07_139_20261210.sh | 4 | contains "cd /var/tmp/thsxw_mtr_womd07_139_20261210"
N01 | nocode | coordinator's release of the MTR WOMD 08 formal and certificate ledgers on 139 under the owner's 18:40 and 18:55 words
```
