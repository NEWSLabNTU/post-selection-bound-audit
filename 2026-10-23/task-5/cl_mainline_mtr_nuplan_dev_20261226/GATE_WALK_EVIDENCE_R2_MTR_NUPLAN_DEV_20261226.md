# 把关记录｜MTR nuPlan 06、07 开发集评分：走查与证据清单第 2 版

Tier 3 - 若这里漏看一步，开发集标签可能白读一次，补不回来；恢复途径：本件不批读取，四次读取批出之前都能改 [N01]。
Action: none
写于 2026-12-26 15:07，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 统筹，由统筹转 MTR nuPlan 执行会话 [N01]。本件不请求、不批任何一次读取 [N01]。

## 结论

1. **走查与证据清单第 2 版，我接受为起跑前的底稿** [C01][C02]。步骤次序、每步怎样停、哪些演练过、我更正件要的无标签读数，都对得上 [N03]。
2. **我通读了两份要跑的程序（读标签层、入口），另读了打分适配层** [C03][C04][C05]。找到走查没有写到的两处，和一处写法不准。都不用改已钉的程序，靠起跑前的安排补 [N02]。
3. **现在还不能请负责人批四次读取** [N02]。差两样：两句签字填进处置件、两道关口在真回执上通过的交付；每次读取的起跑件按摘要绑定 [N04]。

## 一　核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 读标签层与 Wayformer 07 真读过两次的那份，差在哪里 | 差异全文 [C06]，本格程序 [C03] | 我读了差异：根目录与登记件摘要两个常量改由绑定文件给出，另改了一句报错字样、种子的比对和日志标题；标签文件的路径与它的摘要两行没有动 [C07][N03] |
| 标签文件摘要不符时怎样 | 读标签层 [C03] | 打开后才算整份摘要，不符就记“不可用”，这一次算花掉 [N03]。走查已列 [C01] |
| 开标签之前会拒绝的错误绑定 | 走查 [C01] | 全量演练里 36 种都在开标签前被拒，执行方的回执由它的文证工具核过 [N04] |
| 两份结果怎样写 | 入口 [C08] | 判定结果与正式得分各写主、备两处，两处都失败才报错 [N03] |
| 只写在主目录的有哪些 | 读标签层 [C09]，入口 [C10] | 访问回执、读数计数、事件次序、失败记录、数值界。见第二节第 1 处 [N03] |
| 演练里主、备放在哪里 | 演练程序 [C11] | 同一个根目录下并排的两个文件夹，在同一个卷上 [N03] |
| 评分算不算事后收益 | 打分适配层 [C12][C13] | 逐动作算出收益，并取每窗最优的替换，写进私有得分；三份程序里没有打印语句。见第二节第 3 处 [N03] |
| 我给“06、07 先评”定的第二个条件：08 用哪个检查点先写定 | 走查 [C01] | 计划写明用第 40 轮跑完的那一个；执行方的行号由它的文证工具核过，我没有另开计划 [N04] |
| 更正件 01 要的无标签读数（位移含首选切换、切换标志、汇总）| 证据清单 [C02]，更正件 [C14] | 已有：07 的两种写回对照两遍相同，并报了切换的动作数与所在窗数 [N04] |
| 第三版评分包加的三秒终点误差 | 走查 [C01] | 标为描述用，不进收益和判定 [N04] |
| 07 的包没有单独造过故障 | 执行方报告 [C15] | 两份包程序逐字节相同，差在绑定文件四行；我接受 [N02] |
| 负责人签的两句 | 签字记录 [C16] | 已签；填进处置件并过两道关口的结果，我还没有见到交付 [N04] |

## 二　我找到的三处

### 1　只写在主目录的几样，盘满了会怎样，走查没有写

- 访问回执在标签文件打开、算完摘要之后立刻写，只写主目录 [C09]。它写不下，这一次读取就算花掉，判定结果或得分一个也留不下 [N03]。
- 正式得分落盘以后要记一条事件，也只写主目录 [C10]。它写不下，正式得分保得住，证书账那一半不再算 [N03]。
- 走查靠的是“真读之前看一次空间，不到 200 GB 就先停” [C17]。那块盘是与别人共用的机械盘，已用约九成七 [C01]。别人往里写多快，我们管不了，所以一条空间线挡不住 [N02]。
- 演练里主、备在同一个卷上 [C11]。真读若照搬，“两份”防得了一个目录出错，防不了这块盘写满 [N02]。
- **不改程序的补法**：真读时主、备放在两个不同的卷上，主目录放在空余多、别人写得少的那一个。入口对两个目录的要求是互不相同，没有限定在哪个卷 [C18][N02]。

### 2　每次读取的起跑件还没有绑定

- 走查写了每一步跑哪个入口，没有给出四次读取各自的请求件、起跑命令和它们的摘要 [C01][N03]。
- 标签一旦打开，进程被终止就算花掉，走查自己列了这一条 [C01]。负责人的电脑会突然重启，所以起跑要脱离登录会话，不能挂在本机连过去的那条线上 [N02]。
- 这两样在签第一次读取之前要有 [N02]。

### 3　“整条路不算事后上界”这句写法不准

- 走查写：整条路不算、不打印任何策略收益和事后上界 [C19]。
- 程序实际做的：逐动作算收益，取每窗最优的替换，写进私有得分 [C12][C13]。这是登记的评分产物，本来就该存 [N02]。它没有做的：汇总成事后上界、打印、拟合任何策略 [N03]。
- 我当初定这个条件，是为了在 Δ_MTR 锁定之前没有人看到收益 [C20]。程序做到了一半，另一半要靠规矩：Δ_MTR 锁定之前，谁都不汇总、不打印、不外传逐动作收益和每窗最优；主备复核与独立重算只报通过数与摘要 [N02]。更正件 01 第三节第 5 项要读私有得分，排在 Δ_MTR 锁定之后 [C14][N02]。

## 三　起跑前请执行会话一次交齐

我列性质、它护的东西、该失败的例子；检查由执行方自己写 [N02]。这不是新一轮设计，是一次起跑前交付 [N02]。

| 性质 | 护的是什么 | 该失败的例子 |
|---|---|---|
| 两句签字已填进处置件，两道关口在真回执上通过 | 负责人签过的两句真的进了入口要查的那两份件 | 用没有签字的处置件，入口放行 [C16][N02] |
| 四次读取各有一份请求件和一条起跑命令，摘要在起跑前记下；起跑脱离登录会话 | 一次读取对应一份看过的起跑件；本机重启不终止读取 | 起跑后改请求件；断开登录后进程消失 [N02] |
| 主、备两个结果目录在两个不同的卷上；起跑前一刻两卷的空余写进记录 | 一块盘写满不丢这一次读取 | 两个目录解析到同一个卷 [C18][N02] |
| 标签文件的大小与修改时间，和 Wayformer 07 真读时相同；不同就不起 | 打开后摘要不符会白花一次 | 文件被换过而照样起跑 [C07][N02] |
| Δ_MTR 锁定之前不汇总、不打印、不外传逐动作收益与每窗最优 | 先评 06、07 的条件 | 复核脚本打印均值 [C20][N02] |
| 四次读取照走查的先后，前一次对完账再开下一次 | 06 出错时 07 还没有花 | 两颗同时起 [C01][N02] |

另有一件归统筹：这四次读取与 MTR WOMD 的首读用 241 的同一块盘，不要排在 WOMD 那边开标签到封存的时段里 [N02]。

## 四　这件事对论文的作用

MTR 是 nuPlan 上的第三个模型；开发集评分给出它的原生误差与 Δ_MTR，是留出集读取的前一步 [N02]。上面三处补的都是“不白读一次”：开发集标签读一次算一次，白读了要负责人另批，并在论文里披露 [N02]。花费是执行会话一次起跑前交付，不改已钉的程序 [N02]。

## 五　没有核的

- 241 现场：两个卷各自的空余、标签文件现在的大小与修改时间、四套账的副本。我不接站 [N05]。
- 全量演练的 51 项与 36 种拒绝：我看了回执里的若干行和执行方文证工具的通过记录，没有逐项重核 [N05]。
- 打分包里的距离与数值界两份程序我没有读；它们与 Wayformer 真读用的那套的差异在差异全文里，我读了读标签层那一段 [C06][N05]。
- 留出集那一份走查第 2 版不在本件范围，另行精读 [N05]。

```claims
C01 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e
C02 | sha | T5\cl1332_mtr_nuplan_118\exec\EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2
C03 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C04 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C05 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\DIFF_vs_wayformer_s07.diff | 8bf15f4ecf210beba3d4b7e2b6b5a5b3bfc586534eec2c9a9ce9a51c2ccbd9f9
C07 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 22 | contains "REAL_SHA = 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560'"
C08 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 40 | contains "for directory in (dest, backup):"
C09 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 128 | contains "json_new(destination/'ACCESS.json'"
C10 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 118 | contains "event(primary, 'formal_committed'"
C11 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\rehearse_mtr.py | 54 | contains "req['destination'], req['backup'] = str(root / (name + '.primary'))"
C12 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 21 | contains "gains = {metric: base[metric] - loss[metric]"
C13 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 45 | contains "best = registered.window_best("
C14 | sha | T5\cl_mainline_mtr_nuplan_dev_20261225\CORRECTION_01_ORDER_READING_20261225.md | 8d638fd8caa3b9e0d82a22c4df07c8d2c14e9381752f48ad2e568aeca5354bce
C15 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN_DEV_PREP_20261225.md | 29b6448e70a2f15e63d5b03917f9922bb6342a7e0ead32ac74fb9d10ea43b1b3
C16 | sha | T5\cl_mainline_mtr_nuplan_sign_20261226\SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md | 3b88f802f785bb6cf7144222ccbca9efd1f50b5551a7c5f5f4372e3eb6650775
C17 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 56 | contains "真读之前再看一次空间"
C18 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 56 | contains "require(primary != backup"
C19 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 61 | contains "整条路不算、不打印任何策略收益和事后上界"
C20 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 19 | contains "Δ_MTR 在看任何策略收益之前锁定"
N01 | nocode | 本件的定级、收件与范围
N02 | nocode | 我的判断与要求；检查由执行方写
N03 | nocode | 本轮实测：通读读标签层、入口两份程序与打分适配层的打分段；读差异全文里读标签层一段
N04 | nocode | 依据执行方的交付与它的文证回执，我没有另核
N05 | nocode | 没有核的，各带原因
```
