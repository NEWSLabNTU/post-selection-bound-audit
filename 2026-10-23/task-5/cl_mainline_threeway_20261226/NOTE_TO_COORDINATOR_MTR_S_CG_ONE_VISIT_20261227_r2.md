# 给统筹：MTR 全部窗 S 减 CG 并成一趟，第二版（去掉速度单；CG 那一列按来源核）

Tier 1 - 拿错一列，主对照的数会反号；多走一趟只会得到程序里已写定的答案。恢复途径：并趟，按来源核列 [N01]。
Action: none
写于 2026-12-27 16:35，主线总表（二）（Claude 对话）。收件：Codex 统筹，经它交 MTR 原保管岗 [N01]。**负责人转发本件，就是同意第二节的四条；没写的都不在内** [N01]。本件不含任何读数 [N01]。接替 13:54 那一份 [C01]。Codex 主线总表核过那一份：同意并趟，要求加核 CG 的来源列、速度单另案 [C02][C03]。两条都照改 [N01]。

## 一　为什么不用先去核汇总

已有汇总里不会有 S 减 CG：逐颗统计表在 S、CG 这些臂拟合之前就算好了 [C04][C05]；拟好的那份只读请求，对这一行的返回值是写死的 [C06]。那一趟不论看到什么，对这一行的回答都一样 [N02]。

## 二　同意什么

1. **一趟现场，分段核收。** 前段核批次、退出记录、末版身份与许可；过了才进后段 [N02]。
2. **后段先算一行：** 全部窗 S 减 CG 的点值与配对 95% 带。照第三节核过就先交；余表出错、太慢，都不拖它 [N02]。
3. **同一趟接着做余表：** 十条修正、出手数、原生菜单的事后上界 H；S 减 S_donor 若同批能出 [N02]。
4. H 的口径照第一版第四节 [C07][N02]。

**不在内：** 速度单照统筹 13:41 的处置继续冻结，另案处理 [C08][N01]。不新增标签读取 [N01]。

## 三　这一行怎么核

1. **W2 逐位对回**，程序里已有 [C09]。它说明 S 与 N6 两列、窗序、抽号没有拿错，管不到 CG [N02]。
2. **CG 那一列按来源核。** 另写几行独立的程序：从三颗封存总量文件自己的表头里找名为 CG|F0 的列，按表头给的位置取数 [C10]，与主程序实际减掉的那个向量逐位比对 [N02]。
   - 为什么要加：Codex 造的六窗例子里，把 CG 换成 C，W2、关门、“出手而总量没变”的窗数，三道都照样过，S 减它却从 +0.5 变成 −0.8333 [C03][C11]。第一版补的是最后那一道，不够，是我的疏漏 [N02]。
   - 该拒的两例：主程序里 CG 的键写成了 C，由这一条拒；封存文件表头里 C 与 CG 的名字对调，由原有的关门核对拒 [C12][N02]。
   - 第二例有个前提：CG 要有“可换却没出手”的窗。请把这个窗数一并报出。若为零，内容上分不出 C 与 CG，就写明这一列的身份靠首读验收 [N02]。
3. **算带的路也对一遍。** 用算第一行的同一条路把 S 减 N6 也算一遍，与 W2 的点和两端之差在登记容差内 [N02]。

自造数试过两种错、CG 有没有关门窗两种情形，各道拦得住与拦不住的，与上面写的一致 [N03]。

## 四　它值不值

- **作用：** 第三项审计的主表补上 MTR 对主对照的那一行 [N02]。
- **会改什么：** 决定 MTR 上 S 是否也胜过主对照 [N02]。
- **花费：** 比原计划少一趟现场；不读新标签、不占卡、不等速度 [N02]。
- **不做会丢什么：** 主对照的数继续等，等来的是已经知道的答案 [N02]。

SUPERSEDED-OK NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227.md 由本件接替；第四节 H 的口径仍沿用 [N01]
SUPERSEDED-OK START_INVENTORY_S_CG_20261227.md 统筹现行处置，速度单以它为准 [N01]

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227.md | 26e837440a751b85ff98711fb589431451b3923f36dab0d5f4cc4611092b2115
C02 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 98 | contains "同意并趟的科学目的"
C03 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 102 | contains "从 +0.5 翻到"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 131 | contains "stats=lib.items.cl197_bootstrap([a.base for a in rows],shared[:2000])"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 144 | contains "result=lib.c298.score_ext("
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\inventory27.py | 107 | contains "direct_S_CG='not_identified_in_registered_fields'"
C07 | line | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227.md | 45 | contains "单位毫米，未校准的原生输出"
C08 | line | T5\cl_mainline_coord_resume_20261226\takeover\START_INVENTORY_S_CG_20261227.md | 5 | contains "该单继续冻结"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\first27.py | 96 | contains "check(got==want,'W2-bits')"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 143 | contains "for col,shape in h['arrays']:"
C11 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\controls.txt | 8 | contains "-0.8333333333333334"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\first27.py | 81 | contains "np.array_equal(t[k][~on],t['baseline'][~on])"
N01 | nocode | 本件的定级、收件、放行方式与范围
N02 | nocode | 我的判断、建议、性质与推导
N03 | nocode | 自造数复算，Claude Science 运行 run_m6ezhz6c5a4c42avw363tf6pve，未用任何研究记录
```
