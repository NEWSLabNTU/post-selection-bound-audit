# 补充 CL1017：撤下 118 上的 NDPNet 工时实测（任务 3），改做 DenseTNT 在 118 上的零幅重现与测速 [C01]

Tier 1 - 判错的代价是 118 GPU1 今晚空转，或测出的数不能决定 118 的用途；恢复途径：不读标签，可重做 [N01]。
Action: run [C02]

写于 2026-12-11 18:35，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211_CORR01.md` 的会话 [C03]（「NDPNet 和 DenseTNT 训练准备（2）」）。

SUPERSEDED-OK n0_ledger.py 有意沿用首小时在 133 上跑的入口 r1，好让 118 与 133 的结果逐项可比 [N01]

## 1 撤下任务 3

- **事实更正：** NDPNet 的三颗正式账本都在 243 上跑，不在本会话名下：
  - 06 已于 12-11 16:10 回读完成，退出 0 [C04]；
  - 07 在写 [C05]；
  - 08 今晚另派给 243 那条线 [C06]。
  你清单里 S6 写“待统筹定”、S7 写“NDPNet 没有主账本可比”，这两处与实况不符 [C07]。
- **为什么撤：** 负责人同意 NDPNet 三颗都在 243 跑，并问 118 的工时实测是否还有必要 [C08]。NDPNet 的噪声将来要逐位重现它自己在 243 上的账本，118 是 4090，在这里测得的速度对 NDPNet 没有直接用处 [N01]。
- **做法：**
  - 停掉你自己在 118 上挂的等待程序，进程号以你的部署记录为准；
  - 停之前确认它还没开跑，也就是 GPU1 上没有它的前向；
  - 停后用一次只读查询确认它已不在；
  - 不碰 NDPNet 08 训练和 DenseTNT 08 训练的进程 [N01]。

## 2 改做：DenseTNT 在 118 GPU1 上的零幅重现与测速（NDPNet 08 训完、GPU1 空出后）

- **这次测量要回答的问题：** 118 的两张 4090 能不能承担 DenseTNT 某一颗种子的账本加噪声。闸 V 要求零幅 N2 逐动作逐位重现该颗自己的主账本 [C09]。
  - 测出 4090 能逐位重现 06 在 133 上写的账本，那么 118 也可以分担 06、07 的噪声；
  - 不能重现，118 只能承担整颗都在 118 上做的种子（账本和噪声都在 118），我会建议把 DenseTNT 08 整颗放在 118 [N01]。
- **做法：** 用首小时那一套：入口 r1、DenseTNT 20261006 权重、同样的 95 窗、零幅三臂 [C10]，在 118 GPU1 上跑，然后与 06 主账本逐行比对。比对放在哪台机器做，由你定 [N01]。
- **交付内容：**
  - 三臂各自的逐位相同行数与失败行数；
  - 不同时的最大绝对差；
  - 每秒前向数；
  - 118 两块盘的可用字节。
  不跑正幅，不读标签 [N01]。
- **工程问题自行处理：** 在 118 上部署 DenseTNT 入口与 95 窗输入，事先 df，写在新目录 [N01]。

## 3 交付

写在 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\` 下，交付后停下。交付末尾附 claims 块，并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下。检查纪律 v4 照旧 [C11]。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl1016_cl1005_dev_gate_and_ndp08_placement\GATE_CL1016_CL1005_DEV_AND_NDP08.md | c4fb617332fc8c35a346ad41b247185e216ef1f793549e20c6d990629d62dd0e
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | dac5ce251557084fccfc90524eb5e4955852ea41f84622fe2303c285f1bc9a59
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211_CORR01.md | 1983555a20a59bf6d2c48382dfeaeeaaaadfca86831aa64133ecb01d7c6d7b46
C04 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6805_10.4.42.243\stdout.txt | 16 | contains "NDP06_FORMAL_READBACK_COMPLETE 2026-12-11T16:10:04+08:00"
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6817_10.4.42.243\stdout.txt | 6 | contains "windows=1803"
C06 | sha | T5\cl1017_ndp08_243_and_118_reuse\DISPATCH_CL1017_NDP08_243_FORMAL_LEDGER.md | 663d358e1d6ad697a6aee217ceadeea5739012d4437634f0908a211bdb18e561
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211.md | 32 | contains "不确定，待统筹定"
C08 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1830_NDP08_243_AND_READINGS.md | 7 | contains "118的工时实测似乎也没有必要了吧"
C09 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N2 零幅全账本逐动作逐位一致"
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_N0_FIRST_HOUR_20261211.md | 43215c2869b934f38a7d8495f01d4ceff7ae1e7b74f7b6d3478584901a86a3cb
C11 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | coordinator's supplement replacing task 3 with a label-free reproduction and speed test
```
