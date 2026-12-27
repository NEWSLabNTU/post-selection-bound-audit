# 补充 CL1017-06：恢复 118 GPU1 上的 DenseTNT 零幅重现测量，加两项读数 [C01]

Tier 1 - 判错的代价是 118 GPU1 白跑约半小时，或测出的数不足以判断闸 V 能否改判据；恢复途径：不读标签、不跑正幅、可重做，不碰任何训练进程 [N01]。
Action: run [C02]

写于 2026-12-11 21:10，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md` 的会话 [C03]（「NDPNet 和 DenseTNT 训练准备（2）」）。

## 1 为什么恢复

- 负责人 21:09 同意做一次测量 [C04]。
- 要回答的问题：118 的 4090 能否承担 DenseTNT 的噪声 [N01]。
  - 闸 V 要求零幅 N2 与该颗主账本逐动作逐位一致 [C05]。
  - 06 主账本在 133 上写。首小时在 133 上重跑 95 窗，三臂与它逐位相同，失败 0 [C06][C07]。
  - 换到 4090 多半不再逐位相同。所以这次要量出差多少，以及差别会不会翻转选择。负责人再据此定：闸 V 能否改成带容差的判据，或者整颗种子都放在 118 上做。

## 2 做什么

照补充 1 第 2 节原样做 [C08]，即首小时那一套 [C09]：

- 入口 r1；
- DenseTNT 20261006 权重；
- 同样的 95 窗、零幅三臂；
- 在 118 GPU1 上跑；
- 与 06 主账本逐行比对。比对放在哪台机器做，由你定 [N01]。

比补充 1 多交两项 [N01]：

- **选择翻转：** 跨卡比对里，每臂选出的首选模式（或该臂的胜者）与 06 主账本不同的行数。
- **118 自洽：** 同一次 118 运行里，V0 对主臂、R0 对主臂各有多少行逐位相同。这一项回答“整颗种子放 118”能不能过闸 V。

其余照补充 1 第 2 节：

- 三臂逐位相同行数与失败行数；
- 不同时的最大绝对差；
- 每秒前向数；
- 118 两块盘的可用字节。
- 两个负控照首小时的做法，须按要求失败 [C07]。

## 3 不许做的

- 不读标签，不跑正幅，结果不进任何读数 [N01]。
- 不碰 118 GPU0 上 DenseTNT 08 训练的进程。开跑前和跑完各读一次它最新一轮的用时，交付里列出来 [N01]。
- 不碰别人的进程，不用 sudo [N01]。
- 不碰 133 上 MTR 06 证书的进程与文件；133 上只读本线的账本与首小时目录 [N01]。
- 不改闸 V，也不改合同 r3；本件只测量 [N01]。

## 4 工程问题

以下自行处理，事后记录 [N01]：

- 在 118 上部署入口与 95 窗输入，事先 df，写在新目录；
- 118 盘不够时改写到 lab drive 挂载上的新目录；
- 从 133 取比对所需的行。

本件的停止情形是：出现标签读取的可能、要碰训练进程、或要改判据，这三种都停下问我 [N01]。

## 5 交付

- 写在 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\` 下，交付后停下 [N01]。
- 交付末尾附 claims 块，并通过 commit_gate [N01]。
  - 声明写法或转义出错、所说事实未变：改写法，重过闸，列出改动，不停；
  - 事实与出处不符：停下。
- 检查纪律 v4 照旧 [C10]。
- 08 主账本的等待与开跑照补充 02 第 3 节，不受本件影响 [N01]。

SUPERSEDED-OK n0_ledger.py 有意沿用首小时在 133 上跑的入口 r1，好让 118 与 133 的结果逐项可比 [N01]

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl428_womd_addendum04_freeze
```

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 48bb061721f9fbb64682c31c5dacf3189bcc115c5ac9ac3c8eb582fdf6215fed
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\tools\remote118.py | bd1d9ca289de9a6aa561f1dffe71c3b47a7bcaa3a4c3d41ee3636f896587d2e1
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md | 83706b49a598ae9491482860d35b6d33190b733ece6a96a900ab97854322a429
C04 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_2109_DENSE_118_MEASURE.md | 5 | contains "可以做一次测量，看看能不能抓住这个机会。"
C05 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N2 零幅全账本逐动作逐位一致"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 14 | contains ""bitwise_equal": 58756"
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | regex "failing": 0 | exactly 3
C08 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_CL993_TASK3_REPLACED.md | 15be8f4b7555bd6b583a03cdd7bf2ccec8864bddf51915c4924338488660d5d4
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | dac5ce251557084fccfc90524eb5e4955852ea41f84622fe2303c285f1bc9a59
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹恢复一项不读标签的跨卡测量，并列出交付内容与边界
```
