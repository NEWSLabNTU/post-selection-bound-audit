"""Plan rows for the changes of CL1192 section 3 and CL1193 section 2 (before the first run on a card)."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'ACCEPTANCE_PLAN_CL1187_SUBSET_02.md'; t = p.read_text(encoding='utf-8'); x = '\n不读标签；不删文件；'; assert t.count(x) == 1
t = t.replace(x, '''| P-10 | 网盘和本机盘都放不下时，那一片留在内存里，写 HOLDING；哪边先行就存到哪边 | `run_shard.py` 的 hold | 盘腾出来就落盘；网盘回来就存上，退 0 | 回读不等时网盘那份不算完成，退 6 | CL1192 第 3 节 |
| P-11 | 接卡看剩余显存，4,000 MiB 就起，卡上有别人也起；每张卡各自判断、各自写结束行；显存不足等着再试，第 11 次停 | `subset_job.sh` 的替身测试 | 正好 4,000；别人在卡上 | 3,999；查询失败；第 11 次 | CL1193 第 2 节第 3、4 条；每个进程实测 620 到 690 MiB |

两窗换成 8d3dcbce25f90722（没有加噪抽取）和 a4a6b297b2657406（r4 会停的窗）。
''' + x)
p.write_bytes(t.encode()); print('ok')
