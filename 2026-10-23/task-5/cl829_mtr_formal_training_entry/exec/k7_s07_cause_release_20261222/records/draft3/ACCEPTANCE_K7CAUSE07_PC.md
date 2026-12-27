# 07 K7 查因包：本机验收表

跑之前先记本文件和被测文件的摘要，再跑 `tests/run_acceptance.sh`，由 `tests/judge_acceptance.py` 对表。全部在本机，输入、权重和误差都是编的，不能当作 07 的结果。

| 号 | 要守的性质 | 不守会怎样 | 应当通过 | 只改一处、应当被拒或判不成立 |
|---|---|---|---|---|
| P1 | 主机、用户、卡、文件、存档、余量、磁盘都相符才发令，否则什么都不建 | 占错卡、挤掉别人 | `good` | `host` `tampered` `nofile` `nodrive` `short` `unread` `disk`：退出 3、`NOT_ISSUED`、目标目录不存在 |
| P2 | 发令内容没传完就什么都不执行 | 留下残缺目录 | `good` | `cut`：语法错退出，目标目录不存在 |
| P3 | 前一步不为 0，后面不跑，结束行写非 0 | 失败被读成成功 | `good` 结束行 `ALL_END 0` | `mainfails` `controlfails` 结束行 `ALL_END 1` |
| P4 | 再发同一脚本，只补没完成的步骤；正在跑、已完成、目录内容不同都不动 | 重复跑或新旧混在一起 | `resume_main` `resume_control` | `alive` `finished` `foreign`：退出 3，文件数不变 |
| P5 | 比的是那份已存账本 | 拿错比较对象 | `plain main` | `header main` 报 `stored header digest` |
| P6 | 模型身份和运行标志与存档相同 | 换了模型或条件 | `plain main` | `identity main` `flags main` 报 `model or flags differ`，并写出是哪一项 |
| P7 | 余量不够不装模型；只有缺显存和读卡超时才等 | 显存溢出、影响同卡的人 | `plain main` 余量恰为 14336；`wait` `clock` 等到后照常跑 | `memory main` 三次都是 14335，报 `no admission`；`unread main` 不等，一次就停 |
| P8 | 每层用的查询次序是看到的，不是假定的 | 折线变化算错查询 | `plain` 每遍逐层全对、无重复 | `order main` 有一层输入倒序，报 `query order` |
| P9 | 替换函数该用时用、不该用时不用 | 双精度或对照名不副实 | `plain`：原单精度 0 次，双精度只有 float64，对照只有 float32 | `nohook control` 报 `attention functions used` |
| P10 | F1 能抓住复现不了存档 | 换了权重也判查明 | `plain report` 五条全过 | `weights report` 只有 F1 不过，判“未查明”，对照判“不可读” |
| P11 | F3、F4 能抓住双精度下仍有差 | 差不是舍入也判查明 | 同上 | `leak report` F3、F4 不过；`residual report` 只留 0.05 毫米也判 F3 不过；对照都判“不可读” |
| P12 | 对照的话与实际复现的窗数一致，不影响五条 | 把实现差说成精度 | `plain report` 11/11，写 `supports precision` | `partial report` 1/11，写 `not ruled out`；`kernel report` 0/11，写 `not separated`；两例五条仍全过 |
| P13 | 已完成的一步不再跑；没完成的可换号再来，只读完成记录点名的文件 | 新旧混用，或工程中断后白跑 | `oom`：对照第一次显存溢出、第二次成；汇总第一次读不到分片、第二次成，结果与 `plain` 相同 | `again main` 报 `step already finished` |
| P14 | 标准输出不带窗名、分片名 | 明细外流 | 全部输出 | `lostinput` `lostshard` `badshard`：原文只进 `.err`，输出里没有 |

本机替身盖不住的：真卡的显存和用时、原注意力算子和最近邻算子、真权重，以及真实的 nvidia-smi、flock、ssh。
