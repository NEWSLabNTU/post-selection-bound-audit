# 07 K7 查因包：本机验收表

跑之前先记本文件摘要，再跑 `tests/run_acceptance.sh`。每行给出要守的性质、应当通过的例子、只改一处且应当被拒的例子。全部在本机，输入、权重和误差都是编的，不能当作 07 的结果。

| 号 | 要守的性质 | 不守会怎样 | 应当通过 | 应当被拒或判不成立 |
|---|---|---|---|---|
| P1 | 只在卡、文件、目录、余量、磁盘都相符时才发令，否则什么都不建 | 占错卡或挤掉别人 | `good` | `host` `exists` `tampered` `nofile` `short` `unread` `disk`，均为退出 3、`NOT_ISSUED`、目标目录不存在 |
| P2 | 前一步不为 0，后面不跑，结束行写非 0 | 失败被读成成功 | `good` 结束行为 `ALL_END 0` | `mainfails` `controlfails` 结束行为 `ALL_END 1` |
| P3 | 读的是那份已存账本 | 拿错比较对象 | `plain main` | `header main` 报 `stored header digest` |
| P4 | 模型身份和运行标志与存档相同 | 换了模型或条件 | `plain main` | `identity main`、`flags main` 报 `model or flags differ` |
| P5 | 余量不够不装模型 | 显存溢出、影响同卡的人 | `plain main` 余量恰为 14336 | `memory main` 余量 14335，报 `insufficient or unknown`；`wait control` 先等再跑 |
| P6 | 每层用的查询次序是看到的，不是假定的 | 折线变化算错查询 | `plain` 每遍 840 次全对、无重复 | `order main` 第 4 层输入倒序，报 `query order` |
| P7 | 替换函数在该用时用、不该用时不用 | 双精度或对照名不副实 | `plain`：原单精度 0 次，双精度只有 float64，对照只有 float32 | `nohook control` 报 `attention functions used` |
| P8 | F1 能抓住复现不了存档 | 换了权重也判查明 | `plain report` 五条全过 | `weights report` F1 不过，判“未查明” |
| P9 | F3、F4 能抓住双精度下仍有差 | 差不是舍入也判查明 | 同上 | `leak report` F3、F4 不过，判“未查明” |
| P10 | 对照能抓住“差只来自原算子的实现” | 把实现差说成精度 | `plain report` 写 `gap follows the precision` | `kernel report` 五条仍全过，但对照写 `implementation not separated` |
| P11 | 每步只跑一次 | 新旧结果混在一起 | 首次 | `plain main` 第二次报 `File exists` |
| P12 | 打印的内容不带窗名 | 明细外流 | 全部输出 | 在输出里找编造的窗名，出现即失败 |

本机替身盖不住的：真卡上的显存和用时、原注意力算子和最近邻算子、真权重。这些只有现场那一次才见得到。
