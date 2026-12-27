# 派发 CL1096：MTR nuPlan 08 的 MIG 验收停在 ref_c 是验收程序自己的错，修好后重跑验收；开训另出放行件

Tier 1 - 判错的代价：验收再白跑一次（约 45 至 90 分钟卡时），或一个本该拦住的不一致被放过。恢复途径：验收可重做；开训不在本件，要等我对新字节的放行件 [N01]。
Action: run [C02]

写于 2026-12-13 14:49，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：写出 `records\refc_fail_01.txt` 的「MTR nuPlan 执行会话」[C03]。发出本件即同意第 3 节的重跑 [N01]。
本件服务的论文句：MTR 在 nuPlan 上三颗种子的复现读数；08 是第三颗，卡现在空着 [N01]。
检查纪律照 `DISCIPLINE_CURRENT`（见技能发布目录的 ENVIRONMENT.md）[N01]。

## 1 我的判断：工程问题，没有触到科学约束

- 失败的是恢复臂的进程本身：入口拒绝恢复，理由是绑定摘要与 A 不同 [C04]。入口这样拒绝是对的 [N01]。
- 原因在验收程序给 C 造配置的那一行：它把副本路径改成了 C 自己的目录 [C05]，而入口的绑定摘要把副本路径算在内 [N01]。你在 PC 上用入口自己的函数重算，去掉这一处改动后摘要与 A 相同，诊断成立 [C06][C07]。诊断脚本我读了全文 [C08]；入口那两个函数我没有读 [N01]。
- 这一行在演练里从没有跑过：演练模式下造配置的函数直接返回空 [C09][C10]。这是放行前走查漏掉的，记在统筹这边 [N01]。
- 验收的五条性质没有一条被判为不成立：S1、S2、A/B 两轮逐位相同都过了 [C11][C12][C13]；恢复后缀相同和原核两臂还没有跑到 [C14]。
- 所以这次不算“验收不过”。放行件 CL1017-20 写的“不过就停，不改判据重跑”管的是性质不成立的情形 [C15]。判据一个字不改 [N01]。

## 2 不能动的

1. 修正件第 2 节的五条性质和它们的判定方式；`compare_acceptance.py`、S1 与 S2 的工具、入口的字节 [N01]。
2. 08 正式训练的配置和启动器，摘要照 CL1017-20 [C16]。
3. 142 上已有的东西不删、不覆盖。失败的 C 根、今天的验收状态目录、链的状态目录都留着 [N01]。
4. 不碰别人的进程，不碰 GPU1 [N01]。

## 3 现在可以做的（不用再问）

**修。** 只改验收程序给 C 造配置的地方，让 C 的绑定摘要与 A 相同；存成新文件名，旧文件不动 [N01]。

**先不占卡地验三件，再上卡：**

| 性质 | 它保护什么 | 检查必须在什么情形下判不过 |
|---|---|---|
| 修好的造配置函数走的是真实分支，造出的 C 配置的绑定摘要等于 A 的 | 恢复臂不再被入口拒绝；演练没走过的那段代码先走一遍 | 把副本路径那一处改动放回去，必须判不同 |
| ref_c 之后各步在真实模式下用到的路径、文件名、配置都存在且能解析 | 不在原核臂或计时臂再因同类原因停一次 | 任挑一个路径改错，必须报出 |
| 重跑不写进今天已有的任何目录 | 第 2 节第 3 条 | 目标目录已存在时必须停 |

验收计划照常：每行写检查脚本与摘要、取值出处、一个必过例和一个单处改错的必不过例，计划的摘要在第一次运行前记下 [N01]。

**重跑验收。** 我的建议是整套从头在新根目录里跑：多花约 22 分钟卡时，不用碰失败留下的东西，五条性质出自同一次运行 [N01]。你若判断从 C 接着跑更快也行，条件是：C 仍从今天 A 的第一轮检查点恢复，交付里逐项写明哪几项沿用 14:08 那次的结果、包的摘要除验收程序外没有变 [N01]。二选一由你定，不用问 [N01]。

**上卡前：** `nvidia-smi` 确认 GPU0 上没有进程；程序在 142 的 tmux 里跑，不挂在 SSH 上 [N01]。

**自己工具再出错：** 照既有规则修了重跑，留各版本；验收的任何一条性质判为不成立，或原因说不清，停下报我 [N01]。

## 4 开训：要我的新放行件，现在就准备

- 原来那条 08 链已经以验收失败结束 [C17]，不会再动。启动器还没有被调用过，请在交付里用状态目录的列表证明 [N01]。
- 请在验收重跑的同时准备新的链（新文件名、新状态目录）：等修好的验收给出 PASS 才往下走，其余条件与原链相同（配置与启动器摘要相符、至多调用启动器一次、实验室盘可写、卡空）[N01]。
- 交给我：新链与新验收程序的路径和摘要、与原文件的逐行差异、不占卡的演练结果。我收到就把关，过了出放行件；负责人对“把关后验收通过即自动开训”已预先签过字，训练配置和启动器没变，我判断不用再签，会在答复里告诉负责人 [N01]。
- 验收先跑完而放行件还没到：卡等着，不开训 [N01]。

## 5 GPU0 在修好之前

不给别的任务。修和验收合计估计一到两个半小时（估计，依据是今天各臂的实测时长 [C18] 和你写程序的时间），这段时间里没有别的主线任务能在 142 的 MIG 上接上 [N01]。

## 6 交付

1. 一行状态：修好并开始重跑时；验收出结果时（PASS 或停在哪一步的原文）[N01]。
2. 新链的交付（第 4 节），越早越好，不等验收跑完 [N01]。
3. 开训后的首步记录和第一轮速度照 CL1017-20 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1096_dispatch_mtr08_mig_accept_refc_fix
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
WRITE  | 142 | /tmp3/thsxw_mtr_formal/*
WRITE  | 142 | /home/thsxw/labdrive_home/mtr_formal/nuplan/*
```

```claims
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\accept_mig08.py | 90b6d0cfceb3a78173757897a39ff49be1c17bab227928625c082412020a731f
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\refc_fail_01.txt | 61016f4c55add4816eeeb3b08c38fa70709bbe798e14bab8b3dc5d48cec51348
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\refc_fail_01.txt | 17 | contains "binding_config_sha256 differs from this run"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\accept_mig08.py | 186 | contains "m['replica'] = dict(m['replica'], path=NAS + '/ref_c')"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\diagnose_refc_02.txt | 4 | contains "equals ref_a: True"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\diagnose_refc_02.txt | 5 | contains "DIAGNOSIS CONFIRMED"
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\diagnose_refc_binding_r2.py | 1d5ded31e816b2f3d709967f395e6b134a78b3890765fbc563f50a4dcc7845c9
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\accept_mig08.py | 157 | contains "if self.mode == 'rehearsal':"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\accept_mig08.py | 158 | contains "return []"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | 36 | contains ""name": "s1", "ok": true"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | 46 | contains ""name": "identical_e1", "ok": true"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | 47 | contains ""name": "identical_e2", "ok": true"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | 52 | contains ""stopped_at": "ref_c""
C15 | line | T5\cl1017_ndp08_243_and_118_reuse\RELEASE_CL1017_20_MTR0708_TRAINING.md | 23 | contains "不过就停，不改判据重跑"
C16 | sha | T5\cl1017_ndp08_243_and_118_reuse\RELEASE_CL1017_20_MTR0708_TRAINING.md | e1e65425563191422ebbb74e9b18704f74666a16b22f9e47abac8047c7040d5c
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | 18 | contains ""outcome": "ACCEPTANCE_FAIL""
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | 35 | contains ""seconds": 452.3"
N01 | nocode | 统筹的判断、约束、授权范围、建议与未读说明
```
