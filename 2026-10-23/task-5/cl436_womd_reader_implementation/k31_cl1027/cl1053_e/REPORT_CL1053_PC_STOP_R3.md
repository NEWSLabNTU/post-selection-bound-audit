# CL1053：PC 读取器正对照交付（停在 P1b）

Tier 1 - 本地合成性质核查，可在另行裁定后另存重做 [N01]。
Action: none
Kind: disclosure

**首轮未通过。** 空信号 P0 未造出正 W4，低幅方向 P1a 的 W4 为正、W2 为负；高幅方向 P1b 的 W4 仍为正且随幅度增加，但 W2 转正，触发原计划停止。原进程退出，P2 未启动。未修判据、未重跑，不把失败解读为真实模型结果 [C01][C02][C06][C07][C08][C09].

## 第 0 步、验收计划与实际范围

派发相邻通过回执末行与来信摘要一致。与旧丁段对照：已有合成单窗反号和植入矩阵对调反例，不是从零开始；这些不能替代本轮正式窗数的故障表 [C01][C03][C10]。验收计划、生成器和检查器的 SHA-256 先写入首次运行记录：同一组 5858[C232] 合成窗及五折，Windows LAPTOP-THSXW、单数值线程、每条件独立进程；只覆盖 NDPNet 假输入的一颗及主几何视图，31 槽但每窗仅一个外部候选。调用丁段原评分与嵌套拟合；本轮不是 SQLite 全量适配、真实动作量、三颗联合、正式访问或 DenseTNT 线上结论 [C02][C04][C05][C06][C07][C08][C11]。

## 结果（每窗等权、mm）

| 条件 | W4 点值与区间 | W2 点值与区间 | 已知植入总收益恢复比（无门槛） | 墙钟秒 / 峰值 MiB | 结果 |
|---|---|---|---|---|---|
| P0 空信号 | -0.000132 [-0.000275, 0.000011] | 0.000132 [-0.000011, 0.000275] | 0.999992 | 250.86 / 835.4 | W4 下端不大于零，通过 [C06] [C200][C201][C202][C203][C204][C205][C206][C207][C208] |
| P1a 低幅 | 284.981 [278.701, 291.286] | -45.289 [-49.997, -40.533] | 0.574296 | 153.10 / 835.2 | 两个方向条件均成立 [C07] [C209][C210][C211][C212][C213][C214][C215][C216][C217] |
| P1b 高幅 | 570.656 [558.043, 583.343] | 35.135 [12.175, 58.627] | 0.572989 | 293.65 / 835.4 | **W2 不得为正的条件失败，原脚本退出** [C08][C09] [C218][C219][C220][C221][C222][C223][C224][C225][C226] |
| P2 菜单 | 未运行 | 未运行 | 不可报 | 不可报 | 此轮未验 [C09][N01] |

比率分子是 N6 相对 S0 的总收益，分母是独立用无噪理想植入路径对同一带噪合成目标重算的相对 S0 收益；含速度层偏移校正，P0 近一不是 W4 学出正收益。原始高幅 C-eval、N6、S 分别约 0.190[C229]、570.847[C230]、605.982[C231] mm，S 真正在该玩具菜单上更高。合同的真实 W2 本来就无预定符号；这里失败的是合成 P1 的隔离性质。评分器的方向没有被这个结果判反：W4 换臂与 N6 外折方向反向均被拒 [C02][C06][C07][C08][C12]。

## 故障表

| 条 | 单点注入位置 | 观察与边界 |
|---|---|---|
| A1 | check.py [C17] 行 159，C-eval 与 N6 互换 | 三个已跑条件 W4 均反号；两幅 P1 的坏接线均被拒。P2 未到 [C13][C14][C15] |
| A2 | check.py [C17] 行 160，S 与 N6 互换 | 三个已跑条件反号；低幅 P1a 的坏接线被拒。P1b 的原始 W2 已违背构造，未取得可接受的双符号正对照；P2 未验 [C13][C14][C15] |
| A3 | check.py [C17] 行 164–167，整列均值取反 | 三个已跑条件均拒；补足旧记录只验证单窗反号的覆盖。汇总反号断言不代替独立的生产真值验证 [C10][C13][C14][C15] |
| A4 | check.py [C17] 行 155 起，外折已选 N6 修正方向取反 | 低/高幅 W4 变为 -286.794[C227] / -572.470[C228] mm，均被判拒；保持内层选择、门与参数不变，未声称演练了全套反号重训。P0 同样计算，P2 未到 [C06][C07][C08][C13] |
| A5 | check.py [C17] 行 109–122，真实校正表入口加入一条外折 eligible | P0 的第一条刻意混入被拒；正确掩码经实际入口进入拟合 [C13] |
| A6 | check.py [C17] 行 128–131，一条非零 C-eval 的弃权总收益置零 | 正例保留 8，置零拒。另对 P0 的实际弃权逐行复核 [C13] |
| A7 | check.py [C17] 行 140–141，多放一个 S0 到候选 mask | 两个真替换并列时原入口取第一个；把较优 S0 错纳入后拒 [C13] |
| A8 | 丁段 accept.py verify_scene，原始输出行 64、71、78 | 三个种子的替身数值换种子均被拒；复用、不重复。已证合成身份辨别，不等同真实库签收 [C10] |

## 下一步建议（未做）

构造的风险在于同一条轴既用来植入方向，又有较远的真实替换动作。P1 的目标可被 N6 修正，不代表 N6 在外折门和步幅网格下必然超过已有菜单。建议另行审定一套**四组共用**的新合成动作库：保留固定速度层偏移，P1 的分层主轴放在与全部替换位移正交的方向，P2 仍沿真实替换轴植入；事前独立证明在无噪理想路径上 P1 的菜单不能吃到方向增益，然后原样重验两个幅度、W2 异号和空信号。不要删除高幅、不要把 W2 的正值降格成通过，也不对当前结果另设阈值。本次不实施替代，也不替统筹派发服务器 [C01][C02][C08][N01]。

[后续服务器所需输入名称与用途](FUTURE_SERVER_INPUTS_CL1053.md) 已备，未核实际位置或可用状态。仍须另行授权，只能用真无标签的输入接合成源 [C16]。

## 前提与操作范围

前提：派发/回执用于范围，CL1049 合同与 CL1036 候选/原始输出用于符号及复用，验收计划和首次摘要记录用于判据，独立合成输出用于数值。未读真实账本、留出、封存、确认集或历史标签。工具：PowerShell 本地列名及摘要、已准许目录内新增文件、Python 本地单线程；未委派、删除、覆盖旧产物或连接服务器。审计钩子证明虚构保护路径的反例被拒，在本次合成程序的其余路径中没有记录真实保护打开；不扩大为生产访问保证 [C01][C04][C10][C11][C13][C14][C15][N01]。

```claims
C01 | sha | T5\cl1053_dispatch_reader_positive_control\DISPATCH_CL1053_READER_POSITIVE_CONTROL.md | c59f5830098627b720103f359c412881595504be20d34aa50b3970c1736279d0
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\ACCEPTANCE_CL1053.md | c8d12fcb70a86523d70042226960fbf84ca57f7cb7aa28bb9ed2ac2f89ea446c
C03 | output | T5\cl1053_dispatch_reader_positive_control\CLAIMS_DISPATCH_CL1053_READER_POSITIVE_CONTROL.txt | regex ^RESULT: PASS$ | exactly 1
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\before_run.txt | 85a8c205ad98c6c10c79b369da63a942f4ba6e2d1b7051278a2012d7ad713644
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\generate.py | e2cb5fe9e072e016b1fb248e9f2239b4a672bbefa7be76e629dc98e433ae6b5f
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P0.json | 3308b42b33cd7c8c89f212950472bc8a1256e1fb3e498794379c49f971facdca
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1a.json | 553cf4295919c723ac01de8d223087292506c07cb485be5f44696854b19e8b6f
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.json | 2ecbbfe035fe653687b6da92a1d15c413933d86cadd3e11c86635c2aee8f56b9
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.stderr.txt | 5261d5729a7fceb218e4438ebf7d351477172d2e30f35a8ded22d57016366fd7
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | fa88c05a88fa570ef22de51217d8d77e553190f4666f620c9902db211641acfd
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | b9c10bb6ab9f589e8e1fef1ee29e253ec9e42b71eb30a14b5aab8685abea3efd
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | eb730d048235a8d70b94fcb489f6691a3f8c5e9da47fbd409a3f0c9a4a0ec837
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P0.stdout.txt | 019011e87a0f91acdf5a3717af311e84d9a7570f643f508e6b38eb4b109103fd
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1a.stdout.txt | e2a4eb6145e3617a1115bfdf82ba233288c4c41fa36c665e8769398bb1e90531
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.stdout.txt | b60b110e0881479ece624b3037fa7e16a45c28f655f2b222b9e24356c7a5c8cc
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\FUTURE_SERVER_INPUTS_CL1053.md | 4c2f1c44fb9c25a65b0c0a93cd83daf03778e01595f91bcc5a7240dbdba69be7
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\check.py | 32472498250a7f0a2c7c2e41481197182c3e0a2843cb2ecc1ac4263a16d907fe
N01 | nocode | 本轮范围、停止与待审替代构造

C200 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P0.json | 1 | "W4": \{"band": \[[-0-9.e]+, [-0-9.e]+\], "mean": (-?[0-9]+(?:\.[0-9]+)?) | -0.000132 | point | single
C201 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P0.json | 1 | "W4": \{"band": \[(-?[0-9]+(?:\.[0-9]+)?) | -0.000275 | point | single
C202 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P0.json | 1 | "W4": \{"band": \[[-0-9.]+, (-?[0-9]+(?:\.[0-9]+)?)e-05 | 0.000011 | point | single | 0.00001
C203 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P0.json | 1 | "W2": \{"band": \[[-0-9.e]+, [-0-9.e]+\], "mean": (-?[0-9]+(?:\.[0-9]+)?) | 0.000132 | point | single
C204 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P0.json | 1 | "W2": \{"band": \[(-?[0-9]+(?:\.[0-9]+)?)e-05 | -0.000011 | point | single | 0.00001
C205 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P0.json | 1 | "W2": \{"band": \[[-0-9.e]+, (-?[0-9]+(?:\.[0-9]+)?) | 0.000275 | point | single
C206 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P0.json | 1 | "ratio": (-?[0-9]+(?:\.[0-9]+)?) | 0.999992 | point | single
C207 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P0.json | 1 | "seconds": (-?[0-9]+(?:\.[0-9]+)?) | 250.86 | point | single
C208 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P0.json | 1 | "peak_working_set_MiB": (-?[0-9]+(?:\.[0-9]+)?) | 835.4 | point | single
C209 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1a.json | 1 | "W4": \{"band": \[[-0-9.]+, [-0-9.]+\], "mean": (-?[0-9]+(?:\.[0-9]+)?) | 284.981 | point | single
C210 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1a.json | 1 | "W4": \{"band": \[(-?[0-9]+(?:\.[0-9]+)?) | 278.701 | point | single
C211 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1a.json | 1 | "W4": \{"band": \[[-0-9.]+, (-?[0-9]+(?:\.[0-9]+)?) | 291.286 | point | single
C212 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1a.json | 1 | "W2": \{"band": \[[-0-9.]+, [-0-9.]+\], "mean": (-?[0-9]+(?:\.[0-9]+)?) | -45.289 | point | single
C213 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1a.json | 1 | "W2": \{"band": \[(-?[0-9]+(?:\.[0-9]+)?) | -49.997 | point | single
C214 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1a.json | 1 | "W2": \{"band": \[[-0-9.]+, (-?[0-9]+(?:\.[0-9]+)?) | -40.533 | point | single
C215 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1a.json | 1 | "ratio": (-?[0-9]+(?:\.[0-9]+)?) | 0.574296 | point | single
C216 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1a.json | 1 | "seconds": (-?[0-9]+(?:\.[0-9]+)?) | 153.10 | point | single
C217 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1a.json | 1 | "peak_working_set_MiB": (-?[0-9]+(?:\.[0-9]+)?) | 835.2 | point | single
C218 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.json | 1 | "W4": \{"band": \[[-0-9.]+, [-0-9.]+\], "mean": (-?[0-9]+(?:\.[0-9]+)?) | 570.656 | point | single
C219 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.json | 1 | "W4": \{"band": \[(-?[0-9]+(?:\.[0-9]+)?) | 558.043 | point | single
C220 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.json | 1 | "W4": \{"band": \[[-0-9.]+, (-?[0-9]+(?:\.[0-9]+)?) | 583.343 | point | single
C221 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.json | 1 | "W2": \{"band": \[[-0-9.]+, [-0-9.]+\], "mean": (-?[0-9]+(?:\.[0-9]+)?) | 35.135 | point | single
C222 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.json | 1 | "W2": \{"band": \[(-?[0-9]+(?:\.[0-9]+)?) | 12.175 | point | single
C223 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.json | 1 | "W2": \{"band": \[[-0-9.]+, (-?[0-9]+(?:\.[0-9]+)?) | 58.627 | point | single
C224 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.json | 1 | "ratio": (-?[0-9]+(?:\.[0-9]+)?) | 0.572989 | point | single
C225 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.json | 1 | "seconds": (-?[0-9]+(?:\.[0-9]+)?) | 293.65 | point | single
C226 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.json | 1 | "peak_working_set_MiB": (-?[0-9]+(?:\.[0-9]+)?) | 835.4 | point | single
C227 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1a.json | 1 | "reverse_W4": (-?[0-9]+(?:\.[0-9]+)?) | -286.794 | point | single
C228 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.json | 1 | "reverse_W4": (-?[0-9]+(?:\.[0-9]+)?) | -572.470 | point | single
C229 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.stdout.txt | 18 | A3 mean arm gains \[(-?[0-9]+(?:\.[0-9]+)?) | 0.190 | point | single
C230 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.stdout.txt | 18 | A3 mean arm gains \[[-0-9.]+, (-?[0-9]+(?:\.[0-9]+)?) | 570.847 | point | single
C231 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.stdout.txt | 18 | A3 mean arm gains \[[-0-9.]+, [-0-9.]+, (-?[0-9]+(?:\.[0-9]+)?) | 605.982 | point | single
C232 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P0.json | 1 | "windows": (-?[0-9]+(?:\.[0-9]+)?) | 5858 | exact | single
```
