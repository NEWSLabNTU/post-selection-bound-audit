# 走查表 CL1161：118 上零幅作业之后自动接 A、B、D 的真实运行，按真实次序逐步走 [C01]

Tier 2 - 判错的代价：等待程序在不该起的时候占两张卡，或挤掉零幅作业的收尾；恢复途径：三项都不读标签、可重做，本表自己不批准任何运行，批准写在同目录的批准件里 [N01]。
Action: none

写于 2026-12-14 01:29，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

路径简写：`D` = `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd` [N01]。我逐行读了：挂起脚本、等待程序、作业脚本、入口 r4、A 的比对、B 与 D 的核对、速度、汇总、两个空跑、审计包装 [C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13]。没读：`expected.json` 的内容、本机测试工具、部署与试跑脚本 [N01]。

| 步 | 什么在跑、哪个进程 | 输入 | 留给下一步的状态 | 这里会怎样失败 | 失败的后果 | 谁演练过 |
|---|---|---|---|---|---|---|
| 0 | 挂起脚本，经 118 工具一次调用 [C02] | 写入目录里 19 个文件的摘要，写死在脚本里 | tmux 会话 `cl1147_abd`，里面是等待程序，输出进 `job.log` [C14] | 摘要不符即退出；会话已在或本批挂过即拒绝 [C15][C16] | 没有挂上，什么都没动 | **没有跑过**；摘要核对这一段在第四次试跑里跑过 [C17] |
| 1 | 等待程序，循环每 60 秒读一次 [C03] | 零幅作业目录里的结束标记与分片目录 | 无 | 让卡文件在、零幅作业收尾却没有标记、进程没了却没有标记、到 12:00 [C18][C19] | 不起跑，原因写进 `NOT_STARTED`；卡空着 | 本机替身 [C20]；118 上检查模式跑过一次，答“现在不会起” [C21] |
| 2 | 同上：等零幅作业的进程走完，至多 30 次读数 | 本账号下命令行含零幅作业目录的进程 | 无 | 30 次后还在 | 不起跑 | 本机替身 [C20] |
| 3 | 同上：根分区可用空间不少于 32,000,000,000 字节 [C22] | `df` | 无 | 不够或读不出 | 不起跑 | 本机替身，含少 1 字节与读不出 [C20] |
| 4 | 同上：两段 CPU 空跑，隐藏卡，包在审计里 [C11][C12][C13] | 18 个作业文件、80 个只读输入的期望摘要；三颗权重 | 临时文件在写入目录内 | 任一项不符 [C23] | 不起跑 | 118 上第四次试跑整段跑过，通过 [C17] |
| 5 | 同上：写 `STARTED`，两条道各起一个后台子进程 [C24] | 无 | 本批不能再挂第二次 [C25] | 无 | 无 | 本机替身 [C20] |
| 6 | 每条道：等目标卡上没有任何计算进程，至多 30 次读数 [C26] | `nvidia-smi`，读不出算忙 | 无 | 卡一直忙 | 这条道不起，另一条照跑 | 本机替身 [C20] |
| 7 | GPU1 道：真权重先跑 2 个窗（包在审计里），再做三臂核对 [C04] | 06 权重，入口 r4 | `runs/a_smoke` | 入口在卡上走不通；审计发现越界读写 | A、B 都不跑，记 FAILED 与 NOT_RUN [C27] | **入口 r4 的 NDPNet 部分没有在卡上用真权重跑过**；CPU 上跑过 [C17] |
| 8 | GPU1 道：06、07、08 各两遍，每遍一个新进程，时限 3,600 秒；每颗两遍后比对 [C04][C06] | 三颗权重，5,858 窗 | `runs/a_*`、`checks/a_*.json` | 某遍非零退出；键或身份不符 | A 记 FAILED，B 不跑；D 不受影响 | 本机替身 [C20] |
| 9 | GPU1 道：B 分五份，时限各 7,200 秒，完后三臂核对 [C04][C07] | 06 权重，95 窗 | `runs/b_*` | 某份非零退出 | B 记 FAILED | 本机替身 [C20] |
| 10 | GPU0 道：DenseTNT 真权重先跑 2 个窗，再同卡 1、2、3 个进程各跑 95 窗，逐进程对 12-11 的行 [C04][C08][C09] | DenseTNT 06 权重 | `runs/d_*`、采样文件 | 某进程非零退出；几个进程没有同时在跑 | D 记 FAILED | 本机替身 [C20] |
| 11 | 等待程序：两条道都结束后汇总，写 `SUMMARY.txt`，不接别的 [C28] | `results/`、各核对文件；只读目录里起跑后改动过的文件 [C10] | 两张卡空出 | 汇总非零 | 汇总写 NOT_ALL_DONE | 本机替身 [C20] |

**等待：** 第 1 步到 12:00 为止 [C19]；第 2、6 步各 30 分钟。等待开始时什么都没有花掉 [N01]。

**每遍之前的守门：** 让卡文件、空间线、卡上无进程，三样每遍都查 [C29][C30]。每遍有时限，`timeout` 结束的是它自己起的那个进程 [C31]。等待程序与作业脚本不给别的进程发信号 [C32]。

**共用资源：**
- 根分区是共用的。零幅作业结束时估计剩 37.1 GB，线是 32 GB，本批估写 1.8 GB [C01]。别人写满时：每遍之前查线，不够就停这条道；正在写的那一遍最多再写它自己的那一份 [C30]。
- 两张卡：别人的进程在卡上时这条道不起，也不动别人的进程 [C26]。
- A、B 与 D 同时跑，共用 CPU 和盘，D 的速度可能偏低，执行方已写明 [C01]。

**重启规则：** `STARTED` 一旦写下，等待程序与挂起脚本都拒绝再起 [C25][C16]。某项失败后要重跑，需要新的写入目录或新的批准 [N01]。

**残余：**
1. 分片计数用的文件名模式没有在已完成的分片上实测过；模式不对时等待程序等到 12:00 也不起，卡空着。批准件里要一次只读读数来关掉 [C33]。
2. 第 7 步是入口 r4 的 NDPNet 部分第一次上卡；走不通时 GPU1 这条道空着，D 照跑 [C27]。
3. 审计看不见编译库内部打开的文件 [C13]。
4. 第一次试跑在 118 的 `/tmp` 留下一个 10,496 字节的文件，不删 [C01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\DELIVERY_CL1147_118_ABD_20261214.md | b3e16641aa2a43c422685fb9fd04c844ae8221ed8054be9f68003ff25bf34138
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\scripts\arm118_abd_04.sh | 45d9dc524bbb0edab52c8ede4fdc343bdf654d4fb341672e89d4b6efad45906a
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\waiter.sh | aeaa614db3d5ff7bfa5b6398aa24b80308c220acd9cd31b3d3890f8c5a80e02b
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\job.sh | 63d71f329db4ae66221fe048e2ff4c747c036d533ccb178310744e0d0cc0f1bb
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\compare_repeat.py | 13adcdef775c748138f2319d6925a5848891b7bd8b749934b4ec06a87b5fd864
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\check_zero_arms_r2.py | 749aa52bdd8fab6af9c05d32cbfb3bcb5cea644e4c334a35e3ba4f860174acb1
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\check_n1zero.py | fb3fd819611187fc0ecf43cd77216016a7e8e7fcc58ba55ebbaba6a7b65d7c3f
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\speed_d.py | 1054346bcaabf4e3b93d93358a26f10daa8661d513da249751ca9b9fe7fac522
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\summary.py | cfe259241a7887b6b3c17415b8008ac4b6a4c4e27e1686aa189040c6b1a66f83
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\dryrun_abd.py | e5687402c1969de35d7eea5a1e312ae531c88c3680e4cf9eba5bdadea4145a18
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\dryrun_dense.py | 3e31bfd7f83ceff11b448d77fed4f06e2655edc30d483fa37efc735d7a2b19a4
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\run_audited.py | 883ff241e19f2c32423ed2c84f35ab8ce16e5a03183afd61f0018587a50fc8b4
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\scripts\arm118_abd_04.sh | 31 | contains "tmux new-session -d -s cl1147_abd"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\scripts\arm118_abd_04.sh | 28 | contains "REFUSED: session cl1147_abd exists"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\scripts\arm118_abd_04.sh | 29 | contains "REFUSED: this batch was armed before"
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_trial_04.txt | aee749eb78f2958580f130a2b58c8dc1966bdcb270ecce0a7a9148535e61aa30
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\waiter.sh | 42 | contains "no process of the zero job for 5 readings and no DONE"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\waiter.sh | 43 | contains "wait cap reached"
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\TEST_SCRIPTS_06.txt | 6aec5c4e27fd927f82dd6ddb4886ecf0ec8210dee948f891fea722e5fee338f3
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_trial_04.txt | 19 | contains "WOULD_NOT_START"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\waiter.sh | 52 | contains "below $LINE"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\waiter.sh | 57 | contains "dry run exit $rc"
C24 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\waiter.sh | 58 | contains "date -Is >"
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\waiter.sh | 35 | contains "this batch was started before"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\waiter.sh | 63 | contains "LANE_NOT_STARTED $1 card busy"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\job.sh | 110 | contains "item B NOT_RUN"
C28 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\waiter.sh | 71 | contains "code/summary.py"
C29 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\job.sh | 36 | contains "YIELD_BEFORE $1"
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\job.sh | 37 | contains "LOW_SPACE $1 $f"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\job.sh | 46 | contains "timeout --signal=TERM"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\waiter.sh | 10 | contains "Sends no signal to any process"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\waiter.sh | 22 | contains "grep -c '_s[0-9][0-9]$'"
N01 | nocode | 统筹的判定、阅读范围、未核事项与对代码行为的归纳；代码行为的依据在同行或上文的 C 标签里
```
