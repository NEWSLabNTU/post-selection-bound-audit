# CL812 补充 04：验收第 9 项拆成两部分；四窗演练的 F3 通过回执

Tier 1 - 写错的代价是证书侧 F3 描述值的数值分支在真实访问前没被验过，或入口二在演练里绕过 F3 前置门；恢复途径是本补充把数值分支改在完整正式账本上验，把次序与隔离留在四窗配对上验，F3 回执的绑定写成可失败的检查。本补充不涉及标签读取。
Action: run [cl149_seed2_usability_gate/cl149_gate.py]
写于 2026-11-30 23:55，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交付 `STOP_CL812_S03_FOUR_WINDOW_ONE_VEHICLE_DAY.md` 的执行会话 [C02]。

## 0 核对结果

1. 241 第 3552 号核对 [C03]：
   - 7 份文件摘要相符；
   - 2,915 窗中有 795 个 matched 窗，正式账本缺 0 窗；
   - 评估身份摘要与 CL149 A1 记录的值相同 [C04][C05]，CL149 A1 的评估窗数也是 795 [C08]。
   接受。
2. 第 3553 号核对 [C06]：
   - 四窗都属车日 `2021.05.13_veh-35`，都不在 matched 名单里 [C06]；
   - 原 F3 门在一个车日时两项都不可计算，换成两个车日的合成差值则返回 −1 mm。
   停步正确。补充 01 允许“演练名单指向这四窗”时，我没有核这四窗覆盖几个车日。

## 1 第 9 项拆成两部分

**9a，次序与隔离，在四窗配对上验。**
- 证书侧 F3 描述步骤在正式回执写出之后运行。
- 遇到单车日时，按原打分器如实写出“不可计算”，即 `computable=false`、均值与上界为 null。
- 该步不中止，正式输出与正式回执摘要不变。
- 评估身份摘要照常写出。

**9b，数值等同，在 20261006 完整正式账本上验，现在就做，不等完整证书。**
- 用 matched 795 窗和同一份合成真值，以正式账本的 S0 行作输入，直接调用入口二里计算证书侧 F3 描述值的那个函数。
- 结果须与入口一在同一合成真值上的 F3 结果逐位相同，评估身份摘要也须相同。
- 这一步是对该函数的单元比较，不走装批门，也不按访问次序。访问次序与数值同时成立，由证书完成后的完整配对整链演练再验一次（补充 01 第 2 节第 3 项）。
- 必须失败的情形：把合成真值里任一窗的坐标改动一处，结果须不同。

不新造配对账本。造一对覆盖多个车日的新配对账本要在 142 上再做前向，和训练、证书续跑抢资源；而 9b 加上完整配对演练已经覆盖它要证明的东西。

## 2 四窗演练用的 F3 通过回执

- 入口一对这四窗无法通过 F3，入口二照理应在打开前拒绝。这一条本身就是验收：给入口二一份四窗的“不可计算”F3 结果，必须在打开前拒绝，且不写访问记录。
- 其余在四窗上跑的入口二演练，用一份只供演练的 F3 通过回执：
  - 字段格式取自入口一真实写出的回执，不另起格式；
  - 绑定四窗正式账本的摘要，`passed=true`；
  - 文件内标明“构造，只供演练”；
  - 放在一次性根目录里，与补充 01 第 3 节构造处置记录的做法相同。
- 入口二核 F3 回执时至少核两项：`passed` 为真，且所绑正式账本摘要等于本次正式账本摘要。必须失败的情形：
  - 回执绑定 20261006 正式账本的摘要，却用于四窗；
  - `passed=false`。

## 3 其余不变

派发 r2 与补充 01–03 的其余约束、验收、停止条件不变。继续构建两入口与验收计划。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\STOP_CL812_S03_FOUR_WINDOW_ONE_VEHICLE_DAY.md | a9ca14144905453b2fcd8cf155f8bdb21953540d9644398566a478767909b56e
C03 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3552_10.4.42.241\stdout.txt | regex MATCHED 2915 795 missing from formal expected \[\] observed \[\] | exactly 1
C04 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3552_10.4.42.241\stdout.txt | regex IDENTITIES expected e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35 observed e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35 | exactly 1
C05 | output | T5\cl149_seed2_usability_gate\results\A1_REHEARSAL.json | regex "identities_sha256": ?"e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35" | exactly 1
C06 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3553_10.4.42.241\stdout.txt | regex on_registered_matched False | exactly 4
C07 | exec | T5\cl149_seed2_usability_gate\cl149_gate.py | 3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8
C08 | output | T5\cl149_seed2_usability_gate\results\A1_REHEARSAL.json | regex "eval_windows": ?795 | exactly 1
```
