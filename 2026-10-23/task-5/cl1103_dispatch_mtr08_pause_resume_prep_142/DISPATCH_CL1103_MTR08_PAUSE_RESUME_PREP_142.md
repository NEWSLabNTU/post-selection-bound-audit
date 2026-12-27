# 派发 CL1103：MTR nuPlan 08 让出 142 GPU0 期间的恢复准备，恢复时要满足的性质，142 两张卡的安排

Tier 2 - 判错的代价：08 恢复后与不中断的训练不一致，这颗种子要从头训，约 5 天。恢复途径：本件不启动任何东西；恢复要等你交回准备件、我另出放行件 [N01]。
Action: none

写于 2026-12-13 19:41，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `REPORT_PAUSE_MTR08_GPU0_OPTIONS_20261213.md` 的「MTR nuPlan 执行会话」[C01]。
本件服务的论文句：MTR 在 nuPlan 上三颗种子的复现读数 [N01]。
代理与工作流可以用；代理的结论要由存盘脚本重算后才进交付，并附代理调用范围记录 [N01]。检查纪律照 `T5\cl635_skills_release_active\ENVIRONMENT.md` 指明的现行版本 [N01]。

## 0 统筹的错误

CL1101 放行的 `remote\start_ahead08.sh` 里有一句查进程的写法，你的 SSH 包装脚本会拒绝它 [C05]。我放行前读了脚本全文，没有拿它对包装脚本的禁用词核一遍。那份脚本照原样发不出去；要用时请另存新名改掉这一句，python 部分不变 [N01]。

## 1 我核了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 暂停报告 | 本机重算摘要 [C01]；过门回执末行 [N02] | 相同；PASS [N02] |
| 负责人同意的记录 | 你写的记录全文 [C02] | 原话在你的会话里；范围是放一次停止请求，不含恢复、不含预读 [N02] |
| 停止请求已放 | 142 的输出全文 [C03][C04]；你的记录 [C05] | 19:31:44 放好，当时第 6713 批 [N02] |
| 停止的做法 | 入口代码全文 [C06] | 只在一轮结束、检查点存好之后查看请求；不发信号 [N02] |
| 续训的门 | 代码 [C07]；登记 [C08] | 续训要一份理由记录：依据在登记的三条之内、证据不空、没有用训练曲线 [N02] |

没有读的：`pause08\place_stop_after_epoch_r2.sh`（只读了第一版全文和你对改动的说明）、`train_entry.py` 的续训路径、生成续训配置的工具、06 续训那次的登记修订件 [N02]。142 我没有连 [N01]。

## 2 结论

1. 暂停报告接受；等第一轮存完检查点再停，是对的 [N01]。
2. CL1102 的预读条件在第 12 个文件上成立了，你没有启动；我接受：停止已定，脚本也发不出去 [N01]。
3. **“给实验室让卡”算不算登记里的“有证据的基础设施中断”，我的意见是算，交负责人定** [C08][N01]。理由：这一条防的是看着训练曲线挑时候重来；这次是别人要卡，停在整轮边界，决定时没有看曲线 [N01]。负责人答复前，你照“算”来准备，不启动 [N01]。

## 3 恢复准备（暂停期间做，只在本机；不连 142 写东西）

每条是性质。检查脚本、期望值和它的来源、一个该过的例子、一个只改一处就该不过的例子，由你写成验收计划，首次运行前记下计划的摘要 [N01]。

| 编号 | 性质 | 它保护什么 | 该不过的情形 |
|---|---|---|---|
| R1 | 续训读入的检查点，摘要等于训练自己登记的那一行，也等于实验室盘上的副本 | 起点就是第一轮末的状态 | 检查点改一个字节 |
| R2 | 续训绑定的显卡设备与第一轮是同一个 MIG 设备 | 一颗种子只在一张卡上；MIG 与整卡的结果不逐位相同 | 设备标识不同 |
| R3 | 读入后，模型、优化器、学习率表、轮数、总步数、五种随机数状态都来自检查点；第二轮第一批取的是固定顺序里第 11029 批之后的那一批 | 与不中断的训练同一条轨迹 | 轮数或取数位置错一位 |
| R4 | 理由记录：依据是第 2 节第 3 条那一条；证据写明负责人同意记录、放置记录、训练自己写下的“接受停止”那一行，各带摘要；“用了训练曲线”为否 | 登记的重启条件 [C07] | 证据为空，或依据不在登记内 |
| R5 | 登记只增加新的续训编号；配置与第一轮相比，只差续训必须改的字段，逐字段列出 | 不借续训改训练设置 | 多改一个字段 |
| R6 | 在 CPU 上用小样例走一遍“按请求在轮末停，再续训”，结果与不中断的逐项相同 | 今天的验收只走过短程；这条停法加续训的组合没有走过 | 续训时漏恢复一种随机数状态 |
| R7 | 续训启动时，控制目录里没有停止请求；旧请求文件改名留作证据，不删 | 启动时已有请求会被拒绝 [C09] | 旧文件还在原名 |
| R8 | 启动前 GPU0 上没有别人的进程，MIG 设置与第一轮相同；并且有负责人“卡已还回”的原话 | 不和实验室的任务抢卡；不凭一次显存读数就启动 | 卡上还有别人的进程 |
| R9 | 续训起来后，08 后面的链路重新挂上，自动续跑对新编号有效 | 训完后不用人守着 | 链路仍指向旧编号 |
| R10 | 第二轮开头如仍比 06 第二轮慢，按 CL1102 的条件启动预读；用改过名的脚本 | 让卡期间内存里的数据可能被挤掉 | — |

R6 请说明今天验收里“中断后接着训”那一项的中断点在哪里、走的是哪条停法；如果与这次相同，可以引用它，只补差别 [N01]。

交回：准备件的路径和摘要、验收计划及结果、续训启动脚本（未运行）。交回后停下；我读过脚本再出放行件 [N01]。

## 4 142 两张卡

- **GPU0：** 08 退出后归实验室。请转告同学不要改 MIG 设置；改了，08 要重新验收一到两天（你的估计）[N01]。
- **GPU1：** Wayformer WOMD 08 继续，不动 [N01]。08 停了以后盘只剩它在读，它的速度应当回到下午 3 点前的水平；是否如此由它的执行会话读自己的日志 [N01]。
- **MTR nuPlan 07：** 原计划不变，等 Wayformer WOMD 08 训完接 GPU1 [N01]。
- **08 不改到 GPU1 上续：** 换卡就不逐位相同，等于重训 [N01]。

## 5 时间账（粗算，都是外推）

- 08 还剩 39 轮；按 06 的速度约 5 天，训完到出结果你估 3.4 到 7.6 天 [N01]。
- 12-14 晚上恢复：约 12-19 晚训完，12-23 到 12-27 出结果 [N01]。每晚一天恢复，各项顺延一天 [N01]。
- 所以让卡一到两天还在 12-29 之内；三天以上，08 这颗种子按慢的估计赶不上 [N01]。12-20 本来就赶不上 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\REPORT_PAUSE_MTR08_GPU0_OPTIONS_20261213.md | abd3fb5460b30d9eb1b0dd59bd1b71379ace13279e34b0877ef1c815baebc2c4
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\OWNER_APPROVAL_STOP_AFTER_EPOCH1_20261213.md | 282166018273526b19d0eb1eafcb458de2f3f7f484f81547d7126e11eb690722
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\RUN_place_stop08_r2_20261213_193141.txt | 36f524014a8f2aa4dac6f460afc0e7bd46ed85b0c75cd594863a792213dbf9c9
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\RUN_place_stop08_r2_20261213_193141.txt | regex ^STOP_REQUEST_PLACED$ | exactly 1
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\RECORD_STOP_REQUEST_PLACED_20261213.md | 582e4202e55d3bdd83a702281261873a4e275c0d6244070578a1da58c035a119
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_stop.py | 6 | contains "at the end of an epoch, after that epoch's checkpoint is saved"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\mtr_runtime.py | 92 | contains "reason['basis'] not in registration['approved_restart_bases'] or not reason['evidence']"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\registration_s08.json | 3 | contains "有证据的基础设施中断"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_stop.py | 11 | contains "A request present at start refuses the start"
N01 | nocode | 统筹的结论、判断、性质要求、安排、外推与未连服务器的说明
N02 | nocode | 统筹本次核对的观察与未读清单，出处写在同一行
```
