# 补充 CL1069：142 MIG 上 b1 没跑成时不让卡空等 2 小时（不换链程序）[C01]

Tier 2 - 判错的代价是 MIG 验收在 b1 仍占卡时被放行往下走，或 MIG 白等 2 小时以上；恢复途径：链自己在验收前连续两次查 GPU0 无进程，标记文件写错可改名作废，链程序与放行文件都不动 [C02][N01]。
Action: none

写于 2026-12-13 11:06，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\DELIVERY_CL1017_19_A_MTR0708_CHAINS_20261212.md` 的会话（「MTR nuPlan 执行会话」）[C03]。
发出本件即为批准第 2 节的写入；本件不放行任何新程序 [N01]。
本件取代同目录不带 _r2 的草稿：那一稿过门被拒（两条声明的写法有误），没有发出 [N01]。

## 0 一句话

链程序不换、不停。Wayformer WOMD 07 结束后你读 142；b1 若没跑成或跑死了，你写一个说明真实情况的标记文件，链立刻往下做 MIG 验收，不再等 2 小时 [C04][N01]。你连不上 142 时，链照原来的 2 小时规则自己走，不会更差 [C05][N01]。

## 1 依据（我读过的代码）

- 2 小时是链程序里的常数，进程已在跑，不换进程改不了 [C05]。
- 放行件 CL1017-20 第 26 行同意过这 2 小时，理由是 08 不在关键路径上 [C06]。本件只在你在场时缩短它，该行其余不变 [N01]。
- 链判断 b1 完成只看一个文件在不在：`/tmp3/thsxw_mtr_formal/throughput06_20261206/launch_b1/CHAIN_DONE.json` [C04][C07]。
- b1 的结果不进 MIG 验收程序，也不进 08 的启动器：两个文件里都没有 b1 的路径 [C08][C09]。
- b1 等待器的结束记录不是「CALLED 且 launch_rc 为 0」时，链才开始数 2 小时 [C10]。
- b1 启动成功但它的 chain.sh 中途死掉、没写出 CHAIN_DONE.json 时，链会一直等，没有上限 [C11]。这一条是我读代码看到的，放行件没有写 [N01]。
- b1 正常跑时，墙钟上限是 2,520 秒加比较步 900 秒，合 57 分钟；「15 分钟」只是占卡时间 [C12][C13]。

## 2 批准你做的事

只在 Wayformer WOMD 07 的 150/150 结束记录已经出现之后适用 [N01]。

| 情形 | 你读到的状态 | 做法 |
|---|---|---|
| A | b1 等待器写了 FINAL，但不是「CALLED 且 launch_rc 为 0」 [C10] | 记下原因，写标记文件 [N01] |
| B | b1 等待器进程已不在，日志里没有 FINAL，也没有 called 标记 [C14] | 记下原因，写标记文件 [N01] |
| C | b1 启动成功，CHAIN_DONE.json 没有出现，launch_b1/chain.sh 与 mig_cert_r3 / compare_mig_r3 进程都不在 [C11] | 记下原因，写标记文件 [N01] |
| D | b1 在跑，或已写出 CHAIN_DONE.json [C07] | 什么都不做 [N01] |

写标记文件的要求（性质，脚本你自己写，首次运行前记摘要）[N01]：

1. 写之前同一次连接里读到：GPU0 上没有计算进程；没有 mig_cert、entry_tp、compare_mig 进程 [N01]。任一项不满足就不写，回报 [N01]。
2. 目标只有一个：上面那个 CHAIN_DONE.json [C07]。目录 `launch_b1` 不存在就建 [C15]。文件已存在就不写、不覆盖 [N01]。
3. 内容写真实情况：`started` 按实际填 true 或 false，另加 `manual: true`、原因、时间、本件编号 CL1069 [N01]。不要写成像 b1 跑完的样子 [N01]。
4. 先写到同目录的临时名，再改名 [N01]。
5. 写完再读一次链日志，看到 08 的链进入 ACCEPT_START 或说明它在等什么 [C16]。

不许做的 [N01]：建 STOP 文件；向任何进程发信号；改链程序、放行文件、`state_08`、`state_07` 下任何东西；重跑 b1。b1 这一次就放弃，等 08 训完再说要不要补 [N01]。

必须失败的情形，写进你的验收计划 [N01]：GPU0 上还有进程时脚本拒写；CHAIN_DONE.json 已存在时脚本拒写；结束记录未到 150/150 时脚本拒写。演练在本机或 142 的自有演练目录做，不碰真实路径 [N01]。

## 3 什么时候读

- 07 结束后 10 分钟内读一次（主聊天给的估计是 13:38 前后）[N01]。
- b1 启动后 60 分钟再读一次；那时 CHAIN_DONE.json 还没有，就按情形 C 核进程 [C12][C13]。
- 用你已有的只读脚本：`read_chains.sh` 与 `read_mig_b1_r3.sh` [C17][C18]。

## 4 回报

一段话即可：07 结束时间、b1 的结局与原因、有没有写标记及时间、ACCEPT_START 时间 [N01]。MIG 验收有一项不过，立刻回报，不改判据、不重跑（放行件原话）[C19]。

## 5 检查纪律

`T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C20]。你自己草稿在过门时只因标注被拒，属工程问题：补标注、重过门、留下被拒回执并列出改动行；MISMATCH 仍然停 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl1069_supp_mtr08_chain_b1_no_idle_wait
READ   | pc  | T5\cl635_skills_release_active
READ   | 142 | /tmp3/thsxw_mtr_formal
READ   | 142 | /tmp3/thsxw_wf/womd_v1/train
WRITE  | 142 | /tmp3/thsxw_mtr_formal/throughput06_20261206/launch_b1
```

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\RELEASE_CL1017_20_MTR0708_TRAINING.md | e1e65425563191422ebbb74e9b18704f74666a16b22f9e47abac8047c7040d5c
C02 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 174 | contains "streak[0] = streak[0] + 1 if wf and b1 and free and nas else 0"
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\DELIVERY_CL1017_19_A_MTR0708_CHAINS_20261212.md | 53c234cce10ed2be9aa240b7d24a27f6e81830597633defff7c0fd8b07ec058b
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 102 | contains "if os.path.isfile(self.c['b1_done']):"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 46 | contains "B1_GRACE, FIRST_STEP = 15.0, 1800.0, 7200.0, 3600.0"
C06 | line | T5\cl1017_ndp08_243_and_118_reuse\RELEASE_CL1017_20_MTR0708_TRAINING.md | 26 | contains "b1 若没跑成，链等 2 小时留作修复，再往下走：同意"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 37 | contains "launch_b1/CHAIN_DONE.json"
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\accept_mig08.py | regex launch_b1 | exactly 0
C09 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_08_a0001.py | regex launch_b1 | exactly 0
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 109 | contains "fin[-1].get('outcome') == 'CALLED' and fin[-1].get('launch_rc') == 0"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 112 | contains "return False, 'b1 not finished'"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\tools\launch_mig_b1_r3.sh | 98 | contains "timeout -k 15s 2520s"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\tools\launch_mig_b1_r3.sh | 108 | contains "timeout -k 15s 900s"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\tools\waiter_mig_b1_r3.py | 129 | contains "marker = os.path.join(a.state_dir, 'called')"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\tools\launch_mig_b1_r3.sh | 81 | contains "mkdir -m 700"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 185 | contains "self.log('ACCEPT_START')"
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\remote\read_chains.sh | 2973d465141a29c8e76df109a688ba6e636b93e39b5e5858be7c0f2cd4427059
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\remote\read_mig_b1_r3.sh | ea19a7a704747694d9d1b4228a39918f216912e5a434788980b9d3908f8389c2
C19 | line | T5\cl1017_ndp08_243_and_118_reuse\RELEASE_CL1017_20_MTR0708_TRAINING.md | 23 | contains "不过就停，不改判据重跑"
C20 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、估计与说明
```
