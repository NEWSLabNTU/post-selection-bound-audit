# CL1012 开发集访问草稿补记（仅拟稿）[C02]
Tier 1 - 只改登记口径，错误可以在批准与实际访问前纠正。
Action: none

继承已核的 CL1010 草稿（G4：三颗各 2,915 窗、均无不可评分窗）[C01]。候选发布仍按 CL1012 的固定先后与分别放行，不追加任何正式记录。每次正式启动应绑定运行清单、profile、授权件和 PC 日志快照的摘要。经单独批准后，PC 原件只读复制为传输件，按批准的文件传输流程放至任务自有目录。包装先核传输件 SHA 与 PC 已绑定 SHA、一字节不差复制到本次调用目录，再从这一副本验证授权中的每个预留字节段。[C02][C03][C04]

- **首次打开时刻**：转换每颗检测 `WF31_ACTUAL_SCORE_OPEN`，它在成功打开该颗 WINDOWS.jsonl 后、读取打分字节前发出；拟合每个模式检测 `WF31_ACTUAL_FIT_TABLE_OPEN`，它在打开装配表首个数组后、读取数组字节前发出。时间取本次包装 `stdout.ts.log` 对应行的时间戳；不拿模式开始或预检开始冒充实际打开。[C03][C04]
- **闭合记录**：采包装 `EXIT.json` 的起点、终点、原返回码及首条报错。若见预检或模式开始、但未见实际打开标记且不能排除异常丢失，记“打开状态不能确认”，保留整份日志，不作零访问承诺。已完成／已打开后失败／未尝试逐颗或逐模式分列。[C01][C03]
- **补跑**：不自动重跑，不复用旧预留。需要新批准、新预留以及原 `own_base` 摘要；只运行所获批的 additive 或 loso_mean，写到新的 fits 目录，比较结果绑定原 own。[C02][C04]

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1010_r2.md | 10a0b4926cf751c88dfd96c1e88c41c72b8557be5464610ec2bf32eca109daaf
C02 | sha | T5\cl1012_wf31_round1_prelaunch\DISPATCH_CL1012_WF31_PRERELEASE_FIXES.md | 4a501d94ea03cdfe2097aa4dad06d657701cfb3df7aea15e9a5ca3008e79727e
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 0fcf0067102e911b9d6f97ed9413cf2106ac9ccb87198616f459345d4af7f020
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | d2798784bc6d3e3ea8eab9e85f2c305824b1ab10ce35df042877b195f780cf66
```
