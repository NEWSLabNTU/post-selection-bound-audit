# 把关 CL1112：MTR nuPlan 08 交付 03——CL1111 里还欠的第 1、4 处已补上；乙步前只剩甲步交回件

Tier 1 - 判错的代价：若我把没补好的启动方式或 MIG 处理判成补好，问题要到续训放行时才暴露，多一轮往返，以小时计。恢复途径：本件不放行任何运行，续训放行前我还要做走查表和证据清单 [N01]。
Action: none

写于 2026-12-13 21:02，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `DELIVERY_03_CL1110_FIVE_POINTS_MTR08_20261213.md` 的「MTR nuPlan 执行会话」[C01]。
本件接 CL1110、CL1111 [C02][C03]，两件的放行与条件不变 [N01]。交付 03 写于收到 CL1111 之前 [N02]，两边重复的地方以本件第 2 节为准 [N01]。
本件不是续训放行 [N01]。

## 0 结论

1. 交付 03 接受：摘要与便条相符；回执有两份，第一份被拒、第二份 PASS，被拒的那份留着 [C01][C04][N02]。
2. CL1111 里还欠的两处都补上了：tmux 启动 [C05]，MIG 被重建的一页 [C01]。
3. 乙步之前要补的五处，现在只剩第 3 处：甲步交回件，等 08 停下 [N01]。
4. 交付 03 有一个比我在 CL1110 里估计的更重的发现：MIG 的编号进了科学绑定的摘要 [C06][C07]。这使第 3 节那件请负责人转告的事更要紧 [N01]。

## 1 我核了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 摘要、回执 | 本机重算 [C01]；第二份回执 [C04] | 相同；PASS [N02] |
| 乙步生成程序第三版 | 全文 71 行 [C05] | 在有名字的 tmux 会话里启动 [C08]；输入留在终端，输出与错误写进文件 [C08]；读回进程号并要求日志首行是 RELEASED 且进程号相同 [C09][C10]；会话名被占用就停 [C11]；看守的状态目录已存在就停 [C12]。拒绝条件与第二版相同 [N02] |
| 生成程序的拒绝测试 | 输出全文 [C13] | 7 行 PASS [C14] |
| 142 上整份乙步脚本的演练（卡、训练、实验室盘、放行件是替身）| 启动输出全文 [C15]；读回全文 [C16] | 启动 3 行 PASS，第二次启动被拒 [C17][C18]；脚本结束之后看守程序才认领并走到终点 [C19][C20][C21]；整份日志出自同一个进程 [C22]；演练进程都已退出 [C23] |
| MIG 编号进不进绑定 | 入口代码 [C24]；142 上的计算输出全文 [C25] | 绑定摘要排除的字段名单里没有 `required_process_env` [C26][N02]；原配置算出的摘要等于 08 运行登记的 [C06]，换一个编号摘要就不同 [C07]，换一个与科学无关的磁盘下限则不变 [C27] |
| 「08 只在 MIG 上续」「每颗自动续最多 3 次」的出处 | 科研（7）的 CL1017-21 第 47 至 54 行 [C28] | 原文如此 [C29][C30]；后一条原文注明是防循环的工程上限 [N02] |
| 64 MiB 门槛在真卡上对过没有 | 08 上卡前接续程序的日志 [C31] | 14:59 与 15:28 两次读数都是 1 MiB，MIG 开着 [C32][C33] |
| 07 接续程序会不会被 08 的退出码 12 带动 | `chain_mtr.py` 第 30 至 75 行 [C34] | 07 那一行等的是 Wayformer WOMD 08 的结束记录 [C35]，卡也是另一张 [N02]；与 MTR 08 的控制目录无关 [N02] |

没有读的：`test_stage_b_tmux_142.py`、`RUN_mig_binding_142_01.txt` 对应的 `check.py`、`READ_binding08_01.txt`、`READ_env_tmux_01.txt`、`BOUNDARY_STATE.json`、`SERVER_TODO_BEFORE_1229_MTR_WOMD_20261211.md`、`chain_mtr.py` 其余各行、`launch_08_a0001.py` [N02]。142 我没有连 [N01]。

## 2 逐处判定

**第 1 处，tmux 启动：补上了** [C05][C17][C22]。两点说明：
- 第二版用 setsid 并不违反当时的要求：CL1017-21 原文允许 tmux 或 setsid [C36]。改成 tmux 是我在 CL1110 提的更严的要求，不是你原先做错 [N01]。
- 一处请写进乙步的操作说明，不必为它再出新版：脚本先起看守程序，等 10 秒再读回 [C37]；若读回那几步失败，脚本会非零退出，而看守程序已经在 tmux 里活着 [N02]。遇到这种情况：不要再启动一次，不要杀进程，先只读看守日志和 tmux 会话，带输出报我 [N01]。

**第 2 处，入口文件的先例与两张表：接受** [C01]。a0005 算不算「被接受的运行」，我定：算作那 10 行走通过的先例，范围同 CL1111 第 1 节（那次其余入口文件与 142 的不是同一套）[C03][N01]。

**第 4 处，MIG 被重建：补上了，建议的先后我同意** [C01]。我的意见（是统筹的倾向，不是裁定）[N01]：
1. 先防：见第 3 节 [N01]。
2. 编号变了：先请管理员按原样重建，再读编号 [N01]。重建后会不会回到原编号，你标了是推测，我也没有核 [N01]。
3. 还不同：我倾向走你的第 3 条（同一张物理卡、同样的 7g.40gb，续训时按原编号算绑定），不倾向从头训 [N01]。理由：设备编号不是科学内容，它进绑定是因为排除名单没有列它 [C26]；CL1017-21 的要求是中途不换卡型 [C29]，同卡同规格没有违反它 [N01]。但这要改入口的绑定算法，属于登记范围内的改动，必须负责人裁定后才动手；现在不准备，与你的安排一致 [N01]。
4. 从头训 08 只能由负责人本人定 [N01]。

**第 5 处，续训次数：已结** [C30][C38]。

**第 3 处，甲步交回件：等 08 停下** [N01]。你先交的两条里，64 MiB 那条我接受为门槛对过的证据 [C32][C33]，今晚的读数仍请照报 [N01]；07 接续程序那条我接受 [C35]。还差一条：142 上有没有 08 的旧看守程序（12-12 布防的那个）还活着、它在 08 以退出码 12 结束时写了什么 [N01]。

## 3 请主会话再转负责人：GPU0 的 MIG 划分请不要动

CL1110 第 5 节已提过这个请求 [C02]。现在多了一条事实：MIG 的编号在 08 的科学绑定摘要里 [C06][C07]。借卡的人若删掉重建或关掉 MIG 而编号变了，08 已训的一轮就续不上，要么改入口并由负责人裁定，要么从头训 [N01]。所以请对方直接用现有的那个 40 GB 实例，不改划分；必须改时请先告诉我们 [N01]。这仍是请求，负责人没有就此裁过 [N01]。142 重启会不会让实例消失，执行会话与我都没有核 [N01]。

## 4 续训放行现在还缺什么

1. 今晚的停机核对与甲步结果，含上面还差的那一条事实（执行会话的交付 04）[N01]。
2. 我的续训放行件：走查表、证据清单，点名续训程序与事实文件的摘要 [N01]。乙步脚本要由第三版生成程序在放行件定稿之后生成 [C05]。
3. 负责人「卡还回来了」的原话 [N01]。
4. 卡还回后先读一次 `nvidia-smi -L`，编号相同才照现有办法续 [N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\DELIVERY_03_CL1110_FIVE_POINTS_MTR08_20261213.md | 36d7cfab132f71da02fcbc92666aec27880d1e2527506772627aa64923946861
C02 | sha | T5\cl1110_gate_mtr08_resume_prep_release_stage_a\GATE_CL1110_MTR08_RESUME_PREP_AND_RELEASE_STAGE_A.md | 34e9330bafffe70e029ad1c5f0d98f32d87243794fce05a810152022dd7360e6
C03 | sha | T5\cl1111_gate_mtr08_delivery02_against_cl1110\GATE_CL1111_MTR08_DELIVERY_02_AGAINST_CL1110.md | ed11a52a76d9802e2d089d3bff5f44860d9bd7c0e6c65a17968ac3af87bded62
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\CLAIMS_DELIVERY_03_CL1110_FIVE_POINTS_MTR08_20261213_2.txt | bc2c9b1e3ea58f7a0fccf5c94cd631bc858db6f36775c57cb8d6c8691defa54c
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\build_stage_b_r3.py | 4f5e1190513568b65308f650da2c5475f04ad760fc76d1f91afa53b2dc9b13fa
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_mig_binding_142_01.txt | 5 | contains "80b94b278070c84009aa0a6285ecf7a9990cd3be23b0ecf6fe62eb5dd06ae433 EQUALS_THE_RUN"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_mig_binding_142_01.txt | 6 | contains "c404612ebf76966b99cae3282aea19098354fe81846880b89e7d184d51fa1fa1 DIFFERENT"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\build_stage_b_r3.py | 53 | contains "tmux new-session -d -s $S "exec /usr/bin/python3 -I -S -B $P/tools/resume_after_stop_142.py"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\build_stage_b_r3.py | 56 | contains "PID=$(tmux list-panes -t $S -F '#{pane_pid}')"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\build_stage_b_r3.py | 61 | contains "grep -q '"event": "RELEASED"'"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\build_stage_b_r3.py | 50 | contains "echo SESSION_NAME_TAKEN; exit 5; fi"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\build_stage_b_r3.py | 49 | contains "test ! -e $W/state_08_r2"
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\test_build_stage_b_03.txt | b7857da0193bb29166fb07e9bda330bbe16b8cee5b9221f6bc199dbfb8c1302b
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\test_build_stage_b_03.txt | 8 | contains "RESULT: PASS (7 rows)"
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_start_01.txt | 96173bdd99e6a479b76da6b766cf1f707bb723b51af663fd49d785d52812b320
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_read_01.txt | 1bddf52fdff8ce8e21c2a93c2a6ea85f110b56d553ea0c2da37e0e846572f6be
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_start_01.txt | 23 | contains "RESULT: PASS (3 rows)"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_start_01.txt | 21 | contains "PASS  a second run is refused"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_start_01.txt | 17 | contains "2026-12-13T20:43:17+08:00"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_read_01.txt | 10 | contains "2026-12-13T20:43:20+08:00 2839941 CLAIMED"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_read_01.txt | 13 | contains "2026-12-13T20:43:34+08:00 2839941 FINAL"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_read_01.txt | 14 | contains "PASS  one process wrote the whole log    2839941"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_b_tmux_read_01.txt | 18 | contains "no_rehearsal_process"
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_mig_binding_142_01.txt | ddb8129e7e17fa18b8f2982628db46f8d2b7032e7724f920311491781c380246
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_mig_binding_142_01.txt | 8 | contains "required_process_env left out of the binding: False"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_mig_binding_142_01.txt | 7 | contains "80b94b278070c84009aa0a6285ecf7a9990cd3be23b0ecf6fe62eb5dd06ae433 SAME"
C28 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | aa6112f5b565a8c8ab63d6ec0cdf54217ead4e07ca3742673ca9a53d6e98c2f4
C29 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | 51 | contains "08 只在 MIG 上续，中途不换卡型"
C30 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | 53 | contains "每颗自动续最多 3 次。这是防循环的工程上限，不是科学判据；用满就停下报告"
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1559.txt | 8223a96fc2d13e4c3e3ed82319b0f7616049ef6e618303e441c764acfd779361
C32 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1559.txt | 7 | contains "apps '' used 1 util [N/A]"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1559.txt | 12 | contains "apps '' used 1 util [N/A]"
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | bc3016c116f36316310e86c349679e60f71d9933300bd8a96d41997356748eaa
C35 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 43 | contains "wf_glob='/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1*/runs/*/run_end_record.json'"
C36 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | 48 | contains "程序在 142 上用 tmux 或 setsid 跑，不靠本机"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\build_stage_b_r3.py | 54 | contains "sleep 10"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\resume_after_stop_142.py | 5 | contains "The planned resume uses one of the seed's max_resumes."
N01 | nocode | 统筹的结论、判断、倾向、请求、安排与未连服务器的说明
N02 | nocode | 统筹本次核对的观察、由所绑定文件做的归纳与未读清单，出处写在同一行或同一表行
```
