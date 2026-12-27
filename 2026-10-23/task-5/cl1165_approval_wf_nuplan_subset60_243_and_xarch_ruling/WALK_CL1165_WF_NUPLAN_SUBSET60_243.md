# 走查表 CL1165：Wayformer nuPlan 在 243 上的 31 窗子集前向（wait60.py 的 subset 入口）

Tier 2 - 判错的代价：一次尝试作废，要换版本重新送批，243 的卡白等；恢复途径：全程只用开发集输入、不读标签，可重做 [N01]。
Action: none

写于 2026-12-14 01:54，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

我逐行读了 wait60.py、start60.py、compare60.py、put41.py 四个文件的全文 [C01][C02][C03][C04]。只走 subset 这一条路；full 与 finish 不在本表，也不批准 [N01]。这条路上没有不退还的东西：不读标签，不写别人的目录，结果可重做 [C05]。

| 步 | 在哪个进程、哪一行 | 读什么 | 给下一步留下什么 | 会在这里失败的情形 | 失败的后果 | 演练过没有 |
|---|---|---|---|---|---|---|
| 1 | PC，wait60.py 106–125 | 三个脚本、传输工具、参照表、子集表、243 快照表的摘要；连接工具摘要；PC 盘余量 | 无 | 任一摘要不符、盘不够 [C06] | 什么都没发生，可重来 | 离线演练 [C07] |
| 2 | PC，wait60.py 131 | 无 | 本机登记文件，独占新建 [C08] | 已有登记 | 拒绝；同一入口只有一次 | 离线演练 [C07] |
| 3 | PC 经连接工具到 243，wait60.py 134 与 put41.py 33 | 两个脚本与快照表 | 243 工作根下三个文件，独占新建并回读摘要 [C09][C10] | 243 上已有同名文件；连接中断 | 登记已占，这次尝试作废，报我 | 没有在服务器上走过 [N01] |
| 4 | 243 上经连接工具起的进程，start60.py 42–57 | 自身参数、解释器、比较脚本摘要、卡与进程表 | 卡不够或 NDPNet 08 还在：只打印等待后退出，什么都不建 [C11][C12] | 卡查询的输出不是一行（多卡）、进程表读不到 [C13] | 远端非零退出，PC 一侧停，登记已占 | 判定函数离线演练过；真实查询没有走过 [C07][N01] |
| 5 | 同上，start60.py 58–83 | 31 窗的参照压缩包、243 快照的 2,992 个文件、三颗权重 | 无；三颗各在不见卡的子进程里装一次模型 [C14][C15] | 任一摘要不符、模型装不上 | 远端非零退出，比较目录还没建，登记已占 | 没有在服务器上走过 [N01] |
| 6 | 同上，start60.py 84–111 与 21–26 | 两次卡读数，间隔 15 秒 | 两次都够才建比较目录 [C16] | 第二次不够 | 打印等待，退出，没建目录，PC 两分钟后再问 | 离线演练 [C07] |
| 7 | 243 上的子进程，compare60.py 217–258；A、B 两遍各三颗，每个都是新进程 | 开发集缓存窗、参照、权重 | 每遍每颗一个统计文件和 31 个数组文件，独占新建；统计同时打印到连接记录 [C17][C18] | 卡上出错、盘满、数组格式不符、两遍之间等卡超过 12 小时 [C19] | 比较目录已在，不能原地重来；报我 | 数值与统计的函数离线演练过；真实前向没有走过 [C07][N01] |
| 8 | PC，wait60.py 143–152 | 远端输出 | 屏幕上一行子集结论 | 12 小时内没等到卡 [C20] | 超时退出，登记已占 | 离线演练 [C07] |

**等待：** PC 一侧每 120 秒连一次 243，最长 12 小时 [C20]。远端在两遍之间另有一个 12 小时的上限 [C19]。等待开始时没有东西已被用掉 [N01]。

**共用的东西：** 243 那张卡与 `/mnt/disk1`。起跑门是空闲显存不少于峰值加余量、盘余量不少于 80 GiB，两次读数 [C11][C16]。门是采样；过门之后别人占满卡，子进程报错退出，后果同第 7 步 [N01]。

**长驻进程：** PC 上的 wait60.py 要活到结束；它不是后台服务 [C01]。PC 断网或休眠时，远端那个经连接起的进程随连接结束，后果同第 7 步；这一点我从脚本推断，没有实测 [N01]。

**没有走过的行都在哪：** 第 3、4、5、7 步在服务器上都是第一次。它们后面没有不退还的东西，所以不挡批准；代价是可能白用一次尝试 [N01]。批准件里用三项只读预读把第 3、4 步的已知失败挡在登记之前 [N01]。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py | 0282b22ba2c60c184f46d3e81ff506406ca1a6c94b709faf68c44dad796b5997
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 558101e867e65f92e11eeb4e6673cb976d9242a8433a69460e4bcf90eb621053
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | ab312f8b4cce1edc860b9bf7eb3fb4b3c1a48c9e4f2776bc992cb5d25acea55d
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\put41.py | 62b941a5ef58d2009ca2fc8c83a8785ab15a9eb02a7be1ef61efd816a8eb491e
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | 85 | contains "'labels','label','scores','truth','sealed','heldout','holdout'"
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py | 116 | contains "require(all(sha(Q/k)==h for k,h in pins.items())"
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\testX60.txt | 902edea94e009e943367b9080c1e0ce14b593ae1404ad7485104e62bd13cab81
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py | 131 | contains "lock(opt.scope).open('x')"
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py | 134 | contains "send('approved60'"
C10 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\put41.py | 33 | contains "with p.open('xb') as f:f.write(b)"
C11 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 20 | contains "s['free']>=PEAK+MARGIN and s['space']>=DISK"
C12 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 56 | contains "print('CL1160 WAIT',flush=True)"
C13 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 30 | contains "uuid,free=raw.split(', ')"
C14 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 79 | contains "c.recheck(R)"
C15 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 83 | contains "CUDA_VISIBLE_DEVICES=''"
C16 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 25 | contains "if not (enough(first) and enough(second)):return 'WAIT'"
C17 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | 257 | contains "save(d/(phase+'_'+seed+'.json'),canon(out))"
C18 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | 258 | contains "print(seed,phase,json.dumps(out),flush=True)"
C19 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 100 | contains "until=time.monotonic()+12*3600"
C20 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py | 9 | contains "TIMEOUT=12*3600"
N01 | nocode | 统筹的判断、范围、推断与未核事项
```
