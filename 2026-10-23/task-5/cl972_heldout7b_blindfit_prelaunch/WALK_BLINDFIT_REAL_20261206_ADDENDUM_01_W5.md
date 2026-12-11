# WALK 增补 01：W5 机器检查改为显存门槛（替换 WALK 第 2 节 W5 行，原 WALK 不改）

Tier 2 - 写错的代价是真实运行在同卡显存不足时于真值阶段之后失败，记一次 FAILED，按 11-21 00:49 裁定重启并计数；恢复途径：签署前按本件与 W1 读数改正余量。
Kind: supplement
Action: none
写于 2026-12-06 01:39，会话「留出线7b」。本件替换 `WALK_BLINDFIT_REAL_20261206.md` [C01] 第 2 节的 W5 一行，其余各行不变。依据：负责人 01:17 对改为显存门槛的回复是“同意，等GPU完全空闲几乎不可能。” [C02][C03]；统筹的裁定记录要我出这份增补 [C04]。[N01]

## 1 新的 W5 行

| 步 | 在哪个进程 | 输入 | 留给下一步的状态 | 这里会失败的情形 | 失败的代价与处置 | 演练对应 |
|---|---|---|---|---|---|---|
| W5 机器检查 | 执行方，241，每个系统启动前各做一次 | GPU 0 的剩余显存；进程表；W1 测得的 worker 峰值与余量 | 记录：剩余显存、门槛、同卡计算进程（进程号、用户、显存）、有无 MPS 服务进程 | 剩余显存低于门槛，或本机有 MPS 服务进程 | 等，不启动，什么也没花 [C05] | W1 的采样（派发 CL977 与其补充 01） |

门槛 = W1 实测 worker 峰值 + 余量，写法出自统筹的提议原文 [C05]；GPU 固定为 0，因为冻结的绑定工具把卡写死为 0 [C06]。[N02]

## 2 余量怎么推导（数值等 W1 读数）

- 我的方法：余量取两项中较大的一项。第一项是同卡其他进程在 W1 期间任意 3 小时窗口内的最大显存上涨量；3 小时是因为发布延迟为 10,800 秒，worker 至少占卡到第一个发布槽 [C07]。第二项是 worker 峰值的 10%（我的取值）[N03]，用来盖住 worker 自身两次运行之间的差别：现在只有一次采样，量不到这项差别。[N02]
- 若 W1 显示 worker 睡到发布槽期间仍占着拟合时的显存，门槛按整段算；若睡眠期间降下来，门槛仍按峰值算，因为峰值在启动后不久就出现。[N02]
- 推导连同终审第 4 问的意见交统筹核定 [C04]。[N02]

## 3 剩下的风险

启动之后同卡进程显存上涨导致显存不足：结果是一次 FAILED，按 00:49 裁定重启并计数，不结束登记的读取 [C08]。[N02]

SUPERSEDED-OK WALK_BLINDFIT_REAL_20261206.md 本件就是它的增补，绑定原 WALK 是为了指明被替换的那一行
```claims
C01 | sha | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206.md | 200112f106447da9cd97dbf7010fd5d0c13fbc1ff752a3fea62bbc1eb87b31f6
C02 | ruling | T5\cl974_keyan3_rulings_blindfit_w5_w12\OWNER_MESSAGE_2026-12-06_0117.txt | 3 | contains "同意，等GPU完全空闲几乎不可能。"
C03 | sha | T5\cl974_keyan3_rulings_blindfit_w5_w12\OWNER_MESSAGE_2026-12-06_0117.txt | 1939183a3182c57b8dc0c147046d52b71ca5a16267e6646491d36677a3cbf1d6
C04 | sha | T5\cl974_keyan3_rulings_blindfit_w5_w12\RULINGS_2026-12-06_0117_blindfit_w5_w12.md | b242783ae59bcade4a590e39a94a0f0231048130fca3698673f0e665ff9496b5
C05 | line | T5\cl974_keyan3_rulings_blindfit_w5_w12\OWNER_MESSAGE_2026-12-06_0117.txt | 2 | contains "绑定卡的剩余显存不少于 W1 替身演练实测峰值加余量，无 MPS，记下同卡的其他进程"
C06 | line | T5\cl449_heldout_blind_fit_entry\code\tests\make_binding.py | 86 | contains "'device': 'cuda:0'"
C07 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 70 | contains "`publish_delay_s` 10,800"
C08 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 18 | contains "允许重启，不设次数上限，附五个条件"
N01 | nocode | 增补的范围与依据
N02 | nocode | 新行、余量推导方法与风险，是我的决定；数值等 W1 读数
N03 | nonvalue | 10% | 余量第二项的比例是我的取值，不出自原件
```
