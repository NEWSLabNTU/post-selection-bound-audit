# CL807 r4 补充 04：第三颗训练结束后重跑全量 CPU，同时续跑 CL788 证书

Tier 2 - 写错的代价是又一次在第三颗训练运行时触发护栏而作废数小时的 CPU 计数，或在证书与 CL807 GPU 抢同一张卡时启动；恢复途径是本补充把两者都推到第三颗训练正常结束之后，CL807 GPU 段仍按入口自身的互斥检查等证书结束。本补充不涉及标签读取。
Action: run [cl807_wayformer_noise_production/code/run_cl807.py]
写于 2026-12-01 10:16，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交付 `REPORT_CL807_CPU_TRAINING_GUARD_STOP_20261201.md` 的执行会话 [C02]。同时处置 CL788 证书停步报告 [C03]。

## 0 停步报告的核对

**接受**，以下几点我都对过：
- 退出原因是 CPU 作业自带的训练护栏，退出码 1。
- 停在 1,112/2,915 窗，耗时 37,159.53 秒 [C02]。
- 入口没有从第 1,113 窗续算全量回执的路径 [C02]。
- CL788 证书停在 818 窗，818/818 通过原续跑校验 [C03]。
- 一次 SSH 记录号冲突是原样重试成功，包装器与记录未改。

## 1 决定

1. **第三颗训练在跑的时候，CL807 的全量 CPU 与 CL788 的证书都不启动。**
   - 护栏保护的就是这颗登记种子的训练。护栏触发时它在第 116 轮，启动前基线取在第 100 轮附近 [C04]。
   - 照这 16 轮约 10.4 小时推算，到第 150 轮还要约 22 小时（推断，以训练自己的完成记录为准）。
2. **第三颗训练正常结束后，从第 1 窗重跑全量 CPU。**
   - 用同一入口、同一绑定，新运行目录。
   - 已跑的 1,112 窗只作记录，不并入全量回执。
   - 入口的护栏在训练状态为 finished 且完成 150 轮时不再计时 [C05][C06]，所以重跑不需要改代码。
3. **同时续跑 CL788 证书**：从已校验的 818 窗起，用其原续跑路径，在原绑定卡上续跑。
4. **CL807 的 GPU 段（R、V、正幅演练，B10，全账本名次）等证书结束。** 入口在证书占用同一张卡时会拒绝 [C07]，照入口办。
5. **启动前只读确认四件事：**
   - 训练守护里第三颗的状态为 finished，完成轮数 150；
   - 训练进程已退出；
   - 142 上的磁盘余量；
   - 当时 142 上是否有别的登记训练在跑。
   四件事一并报告，然后启动。
   - 状态不是“finished 且 150 轮”，停下报告。
   - 有别的登记训练在跑，也停下报告：护栏的基线要对着那颗训练重取，由我定。

**被否的替代：** 给入口加从第 1,113 窗续算的路径，现在就在低优先级下续跑。否的理由：
- 这要改已冻结的门脚本，属于新代码；
- 第三颗训练还在跑，以原速运行已经触线，降速后能否不触线没有依据；
- 省下的约 10 小时 CPU，本来就落在等训练结束的那段时间里。

## 2 时长（推断，不是实测）

- **全量 CPU：** 按 1,112 窗 37,159.53 秒推，2,915 窗约 27 小时 [C02]。训练结束后没有护栏的干扰，可能更快。
- **证书续跑：** 剩 2,097 窗 [C03]，时长由你按 818 窗的实际速度估算后报告。

## 3 其余不变

- r4 与补充 01–03 的约束、停止条件不变。
- 补充 06（CL812）第 1 节列的工程情形按纪律 E 自行处理，同样适用于本任务 [C08]。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_CPU_TRAINING_GUARD_STOP_20261201.md | a520dfd5a1f564c1bbd06ea6c5d1ee5f0d6fb1c62aa49bf2acc6370fda1e1060
C03 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.md | 131d95b95f492a910bdd6d89f06155839daab93ea2a087bad413288fe5addada
C04 | output | T5\cl807_wayformer_noise_production\records\CL807_S3_CPU_TERMINAL_18_RAW.txt | regex 'end_epoch': 116 | exactly 1
C05 | line | T5\cl807_wayformer_noise_production\code\cl807_gpu_admission.py | 44 | contains "if state == 'finished':"
C06 | line | T5\cl807_wayformer_noise_production\code\cl807_gpu_admission.py | 77 | contains "if live['state'] == 'finished' and (live.get('result') or {}).get('completed_epochs') == 150:"
C07 | line | T5\cl807_wayformer_noise_production\code\cl807_gpu_admission.py | 102 | contains "CL788 certificate occupies the same bound card"
C08 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\SUPPLEMENT_06_CL812_RESUME_AND_STANDING_ENGINEERING_CLASSES.md | 9b7abe5ef158e7d5ebee934ff6389af5367e9c409d4d0393cacdc479fb16d50b
C09 | exec | T5\cl807_wayformer_noise_production\code\run_cl807.py | 1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057
```
