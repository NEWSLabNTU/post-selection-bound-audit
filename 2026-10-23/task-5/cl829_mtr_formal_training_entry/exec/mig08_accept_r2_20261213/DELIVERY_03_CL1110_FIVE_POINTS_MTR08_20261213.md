# 交付 03：CL1110 乙步前要补的五处（MTR nuPlan 08 续训）

Tier 2 - 判错的代价：08 续训起不来，或接在错的状态上，这颗种子已训的一轮作废；恢复途径：本件不启动任何训练，第一轮检查点只读不动 [N01]。
Action: none

写于 2026-12-13 20:47，会话「MTR nuPlan 执行会话」（CL829）[N01]。收件：科研（8）[N01]。依据 CL1110 [C01]，接交付 02 [C02]。

**进度：** 第 1、2、4、5 处做完。第 3 处是甲步的交回件，要等 08 停下才能跑，预计 22:00 到 22:30，结果另写交付 04 [N01]。

## 1 看守程序改在 tmux 里启动

- 乙步生成程序出了第三版 [C03]，只改启动那一段：在名为 `mtr08_resume` 的 tmux 会话里启动，输入留在终端上，输出写进文件 [N01]。启动后读回进程号和日志第一行，对不上就停 [N01]。
- 会话名已被占用、或看守的状态目录已存在，也停 [N01]。
- 缺放行件或缺负责人原话时拒绝：7 行全过 [C04]。
- 在 142 的 CPU 上把整份乙步脚本跑了一遍，卡、训练、实验室盘和放行件是替身，脚本、tmux、看守程序是真的 [N01]。启动那次 3 行全过 [C05]，第二次启动被拒绝 [C06]。
- SSH 断开之后看守程序照常走完：20:43:17 脚本结束 [C07]，20:43:20 它才认领续训 [C08]，20:43:34 走到终点 [C09]。读回 3 行全过 [C10]，演练进程都已退出 [C11]。

## 2 欠的一句话和一张表

**哪次运行用过续训版 `mtr_runtime.py`：** 241 上 MTR WOMD 06 的 a0005，入口目录里是逐字节相同的一份 [C12][C13]。它接的也是一次按请求的停：a0004 在第 2 轮末以退出码 12 停下 [C14][C15]，a0005 从那里继续。这颗种子后来训满 40 轮 [C16]。我没有找到单独接受 a0005 的把关件，算不算“被接受的运行”请你定 [N01]。

**计划摘要之前跑过的测试。** 期望值一栏指有没有动过判据 [N01]。

| 次 | 结果 | 改了什么 | 期望值 | 真的 | 替身 |
|---|---|---|---|---|---|
| 小样例 1 | 没跑起来 [N01] | — | — | 入口代码 [N01] | 模型、数据、盘 [N01] |
| 小样例 2 | 没跑起来 [N01] | 换解释器；读检查点的参数 [N01] | 没动 [N01] | 同上 [N01] | 同上 [N01] |
| 小样例 3 | 不过 [C17] | 补入口自己的确定性设置 [N01] | 没动 [N01] | 同上，加本机 Lightning 2.1.4 [N01] | 同上 [N01] |
| 小样例 4 | 不过 [C18] | 路径改成参数 [N01] | 没动 [N01] | 同上 [N01] | 同上 [N01] |
| 小样例 5 | 过，不算数 [C19] | 脚本没动，Lightning 2.1.4 打了补丁 [N01] | 没动 [N01] | 入口代码 [N01] | 同上，加打过补丁的 Lightning [N01] |
| 配置检查 1 | 过 [C20] | — | — | 比对程序、08 的配置和登记 [N01] | 续训文件由测试写 [N01] |
| 配置检查 2 | 过，不算数 [C21] | 多要一份裁定 CL1104，多一个该拒的例子 [N01] | 变严 [N01] | 同上 [N01] | 同上 [N01] |

**计划之后、算数的各行：**

| 行 | 真的 | 替身 |
|---|---|---|
| 142 整体演练的 12 个情形 | 恢复程序、已布防的看守、派生程序、入口代码自己的检查、08 的配置和登记、停止请求的原字节 [N01] | 训练进程、检查点内容、torch、显卡、实验室盘 [N01] |
| 142 整体演练的 11 行配置改错 | 比对程序；被改的是真派生程序写出的文件 [N01] | 无 [N01] |
| 142 停再续的 11 行 | 入口代码、Lightning 2.6.6、torch、比对程序 [N01] | 模型、数据、实验室盘副本 [N01] |
| 乙步生成程序的 7 行 | 生成程序 [N01] | 放行件、负责人的话 [N01] |
| 乙步 tmux 演练的 6 行 | 整份脚本、tmux、看守程序 [N01] | 显卡、训练、实验室盘、放行件 [N01] |
| 停机核对的 8 行 | 核对程序；记录由入口代码写出 [N01] | 显卡、实验室盘 [N01] |

## 3 MIG 被重建怎么办

**这个编号进科学绑定。** 编号写在配置的 `required_process_env` 里 [C22]；绑定摘要只排除一张名单上的字段 [C23][C24]，这个字段不在名单上。用入口自己的函数在 142 上算过：原配置得到的正是 08 登记的那个摘要 [C25]，只换编号，摘要就变了 [C26]。

所以编号变了会在三处被拒 [N01]：看守程序核 MIG 那一行；派生程序比对绑定 [C27]；第一次的启动脚本里也写着编号 [C28]。检查点自己也带着原绑定，改配置绕不过去 [N01]。

**编号变了，我建议依次这样办：**

1. **先看编号。** 卡还回后先读 `nvidia-smi -L`，编号相同就照现有办法续，不用裁 [N01]。
2. **编号不同，先请管理员按原样重建一次**：开 MIG，建一个占满整卡的 7g.40gb [N01]。从编号的格式看，它像是由卡号和位置算出来的，重建后可能回到原编号；这是推测，没有核实 [N01]。我们的账号没有这个权限 [C29]。
3. **还是不同，再裁定是否改入口。** 续训时按原编号算绑定，条件是同一张物理卡、同样的 7g.40gb [N01]。要动入口一个函数、派生程序、启动脚本、事实文件和比对程序，重跑全部演练，并在新实例上重做一次 MIG 验收 [N01]。我估计准备 3 小时左右，验收约 30 分钟 [N01]。
4. **从头训 08 是最后一条路。** 不用改入口，但丢掉已训的一轮；负责人 12-07 就显卡超时说过绝不重跑，这里虽是另一种情形，也要他本人定 [N01]。

不建议关掉 MIG 用整卡续：规定 08 只在 MIG 上续 [C30]。142 重启也可能让 MIG 实例消失，处理相同；这一点同样没有核实 [N01]。

第 3 条现在不动手准备。只有编号真变了，或借卡的人说必须改，我才开始 [N01]。

## 4 续训次数

**用掉 1 次是有意的，不需要另裁。** 程序说明里写着计划内的这次也占一次 [C31]。你定的上限是“每颗自动续最多 3 次”，防循环用 [C32]；把计划内的也算进去，只会更严：08 以后还能自动续 2 次 [N01]。用满就停下报告，那时再请你裁 [N01]。

## 5 两条先交的事实

- **64 MiB 的门槛在这张真卡上对过。** 今天 14:59 和 15:28，08 上卡前，接续程序用同一门槛读过两次 GPU0，都是 1 MiB [C33][C34]。今晚 08 退出后的读数仍会照你的要求报 [N01]。
- **07 接续程序不看 08 的 MTR 记录。** 从代码看，它等的是 Wayformer WOMD 08 的结束记录和 GPU1 空出 [C35]，所以 08 以 12 退出不会让它动 [N01]。20:33 它仍在等 [C36]。停下后我再读一次它的日志核实 [N01]。

## 6 接下来

08 停下后，我先读停机证据，再跑甲步，两步都在卡交出去之前做完 [N01]。续训不启动，等你的续训放行件和负责人说卡已还回 [N01]。

```claims
C01 | sha | T5\cl1110_gate_mtr08_resume_prep_release_stage_a\GATE_CL1110_MTR08_RESUME_PREP_AND_RELEASE_STAGE_A.md | 34e9330bafffe70e029ad1c5f0d98f32d87243794fce05a810152022dd7360e6
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\DELIVERY_02_CL1103_SUPP01_MTR08_20261213.md | 1581ecfd7e32a0c5c95cb0775084796098ff10d570127b65913970846ae92b9f
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\build_stage_b_r3.py | 4f5e1190513568b65308f650da2c5475f04ad760fc76d1f91afa53b2dc9b13fa
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\test_build_stage_b_03.txt | regex ^RESULT: PASS \(7 rows\)$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_start_01.txt | regex ^RESULT: PASS \(3 rows\)$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_start_01.txt | regex ^PASS  a second run is refused +1$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_start_01.txt | regex ^2026-12-13T20:43:17\+08:00$ | exactly 2
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_read_01.txt | regex ^2026-12-13T20:43:20\+08:00 2839941 CLAIMED$ | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_read_01.txt | regex ^2026-12-13T20:43:34\+08:00 2839941 FINAL$ | exactly 1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_read_01.txt | regex ^RESULT: PASS \(3 rows\)$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_read_01.txt | regex ^no_rehearsal_process$ | exactly 1
C12 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\CURRENT_NAS_READBACK.json | 60 | contains "79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\CURRENT_NAS_READBACK.json | 93 | contains "cl829-mtr-womd-s20261006-a0005"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\BOUNDARY_STATE.json | 32 | contains "controlled_stopped"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\BOUNDARY_STATE.json | 35 | contains ""exit_code": 12"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\SERVER_TODO_BEFORE_1229_MTR_WOMD_20261211.md | 27 | contains "已完成，40/40 轮，步 76040；a0016 退出码 0"
C17 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\test_stop_resume_03.txt | regex ^RESULT: FAIL \(11 rows\)$ | exactly 1
C18 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\test_stop_resume_04_UNPATCHED_REPEAT.txt | regex ^RESULT: FAIL \(11 rows\)$ | exactly 1
C19 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\test_stop_resume_05.txt | regex ^RESULT: PASS \(11 rows\)$ | exactly 1
C20 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\test_check_config_01.txt | regex ^RESULT: PASS \(12 rows\)$ | exactly 1
C21 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\test_check_config_02.txt | regex ^RESULT: PASS \(13 rows\)$ | exactly 1
C22 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261008_CANDIDATE.json | 359 | contains "MIG-1f985427-c4d5-5325-8248-9d6294931ce8"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_checkpoint.py | 35 | contains "BINDING_OUT = ("
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_checkpoint.py | 343 | contains "if k not in BINDING_OUT}"
C25 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_mig_binding_142_01.txt | regex ^as bound +80b94b278070c84009aa0a6285ecf7a9990cd3be23b0ecf6fe62eb5dd06ae433 EQUALS_THE_RUN$ | exactly 1
C26 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_mig_binding_142_01.txt | regex ^another MIG device +c404612ebf76966b99cae3282aea19098354fe81846880b89e7d184d51fa1fa1 DIFFERENT$ | exactly 1
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | 123 | contains "scientific binding differs from the origin run"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_08_a0001.py | 22 | contains "MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'"
C29 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_binding08_01.txt | regex ^No GPU instances found: Insufficient Permissions$ | exactly 1
C30 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | 51 | contains "08 只在 MIG 上续"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\resume_after_stop_142.py | 5 | contains "The planned resume uses one of the seed's max_resumes."
C32 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | 53 | contains "每颗自动续最多 3 次"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1559.txt | 7 | contains "apps '' used 1 util"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1559.txt | 12 | contains "apps '' used 1 util"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 43 | contains "womd-s20261008-v1*/runs/*/run_end_record.json"
C36 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_env_tmux_01.txt | regex ^.*"gpu_free": false.*"wf_finished": false.*"pid": 2406577, "t": "2026-12-13T20:33:24\+08:00".*$ | exactly 1
N01 | nocode | executor's own statements on scope, work done, estimates, guesses marked as such, and proposals
```
