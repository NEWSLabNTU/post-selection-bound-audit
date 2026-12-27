# 验收计划：MTR nuPlan 08 停在第一轮末之后的续训（CL1103 的 R1–R10）

第二版，取代 ACCEPTANCE_PLAN_RESUME08_20261213.md（a2fdeef5…）；改动：理由记录多一份证据（裁定 CL1104），文件名随之换新。2026-12-13 晚写。演练的地方还没定，所以"整体演练"各行都是**没有跑**。

先说明一处不合要求：CL1103 要求先记计划的摘要再首次运行。R6 的小样例（五次）和 R4、R5 的配置检查（两次）是在写这份计划之前跑的；它们的脚本摘要在各自首次运行前记过（`records\PRE_RUN_SHA_*`）。整体演练、142 上的各步还没有跑，从这份计划的摘要算起。

| 编号 | 用什么查 | 期望值，出处 | 该过的例子 | 只改一处、该不过的例子 | 在哪里跑 | 现状 |
|---|---|---|---|---|---|---|
| R1 | `auto_resume_142.py` 的 archived（原样使用，594409ad）；142 上用 `--check` | 三处摘要相同：训练自己登记的那一行、本机检查点、实验室盘副本 | stop_then_resume | R1_checkpoint_byte；R1_lab_copy_byte | 整体演练；142 甲步 | 没有跑 |
| R2 | `resume_after_stop_142.py` 的 card_idle；启动脚本自己的准入检查；`check_resume_config_r2.py` | 第一轮启动脚本写的 MIG 标识 MIG-1f985427-… | stop_then_resume | R2_other_mig_device；R5_mig_device | 整体演练；本机；142 乙步 | 配置部分过；其余没有跑 |
| R3 | `test_stop_resume_cpu_r4.py`；续训后用 `read_resume08.sh` 读第一行 | 续训后第一批是第 2 轮第 0 批，取固定顺序的头 64 个，总步数 2758（11029 除以 4 进位） | C 与 A 相同 | C_shift；C_wrong_epoch | 本机；142 甲步；启动后 | 本机过；其余没有跑 |
| R4 | `check_resume_config_r2.py`；程序自己的 diagnose | 依据取登记文件第一条；七份证据各带摘要，含裁定 CL1104 | unchanged | R4 五种；R4_approval_record_changed；R4_no_accepted_line | 本机；整体演练；142 甲步 | 配置部分过；其余没有跑 |
| R5 | `check_resume_config_r2.py`，逐字段列出 | 只差 8 个配置字段、2 个 MTR 字段、1 个入口文件 | unchanged | R5 七种 | 本机；142 甲步 | 本机过 |
| R6 | `test_stop_resume_cpu_r4.py` | 停下再续与不中断的逐项相同 | C 与 A 相同 | 四种随机数状态各漏一种 | 本机（补过一处条件的 Lightning 2.1.4）；142 甲步（真的 2.6.6） | 本机过；142 没有跑 |
| R7 | diagnose；142 甲步的改名与核对 | 原名处没有文件，新名处摘要 0b8b2357… | stop_then_resume | R7_request_at_old_place | 整体演练；142 甲步 | 没有跑 |
| R8 | card_idle；放行文件里的负责人原话；142 乙步 | GPU0 上没有任何进程；两句原话都在，各带记录的摘要 | stop_then_resume；card_still_in_use（先等，空了才走） | R8_no_owner_words；别人的进程在卡上时不启动 | 整体演练；142 乙步 | 没有跑 |
| R9 | 同一个程序续训后继续看着 a0002；`RESUME_VERIFIED` | 后续遇到 CUDA 启动超时，从最后归档的检查点续成 a0003 | later_timeout_resumed | next_attempt_exists（已有新编号就停下报告） | 整体演练；启动后 | 没有跑 |
| R10 | `start_ahead08_r3.sh`；`read_ratio08.sh` 的读法改到 a0002 | CL1102 的两个条件；不成立就不启动 | — | — | 第二轮开头 | 脚本备好，没有跑 |

另加一行：killed_not_stopped。训练是被杀掉而不是按请求停下时，这个程序不能当成计划内的停来续。没有跑。

今天真卡验收里"中断后接着训"那一项：ref_c 从 ref_a 的第一轮检查点续，ref_a 是没有停过的两轮训练，没有走"按请求停"；续训只跑了一轮。它已经证明真卡上续训后的第一轮与不中断的相同，包括取数用的随机数。没有覆盖的是两处：按请求停本身，和续训后的第二轮以后。R6 的小样例补这两处：A 连续跑三轮，B 按请求停在第一轮末，C 续训再跑两轮。

