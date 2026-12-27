# MTR WOMD：S 减 CG 与同口径表怎么读

Tier 1 - 读法写宽了，总表会多一句站不住的话；恢复途径：改字 [N01]。
Action: none
写于 2026-12-27 18:00，主线总表（二）（Claude 对话）。**含 MTR 的数，只给负责人与 Codex 主线总表；不进台账和日志，不外发** [N01]。不含 DenseTNT 的数 [N01]。读法用数出来之前写好的那一份 [C01][C02][C03]。

## 一　结论

1. **MTR 上没有分出 S 胜过主对照。** 全部窗 S 减 CG +0.122 毫米，95% 带 [−0.209, 0.452] [C04][C05]。
2. **十条固定修正里，S 胜过三条**：N6、N6-1se、M1 的同时带在零以上，其余七条含零 [C06][C07][C08][N03]。照事先的读法，写明是这三条，不写“胜过直接修正” [C02]。
3. **最强的固定修正就是 CG。** 相对原生，S 降 2.917 毫米，CG 降 2.795。不换输入对象，已经拿到 S 的 95.8% [C09][C10][N03]。
4. **事后上界 41.234 毫米，S 拿到 7.1%。真正换对象比 CG 多出来的，是上界的 0.3%** [C11][C12][N03]。上界是联合点值，没有联合带 [C13][N02]。
5. **本窗的候选有用，但不是非它不可。** 同一套策略改借别窗的菜单，S 仍多 +0.590 [0.219, 0.972] [C14][C15]；CG 不看候选，却与 S 分不出高下 [N02]。

**论文里这是一句硬结论** [N02]：事后上界很高，换对象的策略也确实比原生准；可是换一个更强、仍不换对象的对手，领先就分不出来了。不算 DenseTNT 的四个 WOMD 格里，S 减 CG 的带在零以上的仍只有 Wayformer [C16][C17][N02]。

## 二　核过什么

| 项 | 来源 | 结果 |
|---|---|---|
| 您转来的数 | 首行与余表两份原件 [C04][C18] | 逐项相同 [N03] |
| 首行与余表的 S 减 CG | 同上 | 点值与两端逐位相同 [N03] |
| S 减 CG = 两臂相对原生之差 = 两臂相对校准之差 | 余表 | 相同 [N03] |
| 全部窗的数 = 可替换窗的数乘 3,247 再除以 5,858 | 余表 | S 减 CG、S 减借菜单都相同 [N03] |
| 占上界的三个比例 | 余表 | 重算相同 [N03] |
| CG 可换却没出手 2,120、2,222、2,795 窗，加出手 1,127、1,025、452 | 首行、余表 | 三颗都合 3,247 [N03] |
| 借菜单臂相对原生 2.327，与 N6 的 2.326 几乎一样，疑心拿错列 | 程序第 3 行 [C19] | 程序取的是 Sdonor 那一列；两条带的端点也不同。是巧合 [N03] |

您收到的那张表按四舍五入取位，个别端点略向内收；总表请照下一节填，都向外取 [N02]。

## 三　总表要填的

- 第三项审计主表，MTR 一行，全部窗：S 减 CG 0.122，普通带 [−0.209, 0.452]，同时带 [−0.281, 0.525]；可替换窗 0.220，[−0.377, 0.815]，[−0.507, 0.947] [C04][C18][N03]。
- 全部窗，普通带与同时带：C 0.301 [−0.005, 0.616] [−0.077, 0.679]；N1、N2 0.370 [0.018, 0.727] [−0.063, 0.804]；N3 0.384 [0.031, 0.740] [−0.049, 0.818]；N4 0.394 [0.041, 0.750] [−0.040, 0.827]；N5 0.321 [−0.012, 0.659] [−0.086, 0.729]；N6 0.591 [0.225, 0.962] [0.141, 1.041]；N6-1se 0.641 [0.264, 1.030] [0.171, 1.111]；M1 0.465 [0.106, 0.827] [0.025, 0.905] [C18][N03]。
- 事后上界（原生单换，全部窗）41.234；占比 S 7.07%、CG 6.78%、N6 5.64% [C11][N03]。
- S 减借菜单：全部窗 0.590 [0.219, 0.972]；可替换窗 1.065 [0.396, 1.746] [C14][C15][N03]。

## 四　封存判断对账

- 摘要 7dc321cdf8f8 那一份里 MTR 的五条，中三条：点值为正（我给 0.85）、最强的是 CG 或 C（0.75）、占上界不到 10%（0.85）。没中的两条，我给的本来就低于一半：普通带在零以上（0.45）、十条全过（0.20） [N03]。
- 摘要 f8463c925933 那一份里 MTR 的三条，都按相对校准算：CG 的收益占误差不到 1%，中（0.85）；S 与 CG 的收益之比大于 1，中（0.75）；这个比在 1.2 到 2.6 之间，没中（0.50），实际 1.16。S 的领先比我想的小 [N03]。

## 五　该定的一件事：机制读取要不要加 MTR，作第五格

第五版设计写明，等 MTR 首读验收以后由您另批 [C22]。现在数齐了。**我建议加，另开一单，不拖那四格** [N02]。

- **作用：** 五个模型都有同一套机制表 [N02]。
- **会改什么：** MTR 正好是打平的一格。机制表能说出为什么平：是 S 瞄得更准、但走的冤枉路更多，还是两者指着同一截误差 [N02]。记账表再说明，对手调到最好以后，换对象还剩不剩 [N02]。
- **花费：** 不训练。再用一次 MTR 的 WOMD 标签，与那四格同样是第二次。同一套程序，要另备 MTR 的输入 [N02]。
- **不做会丢什么：** 机制部分缺一格，缺的又是打平的那一格 [N02]。
- **要写明：** 五格是同一批场景，不算五份独立样本 [C23]。第五版本体在 MTR 首读之前就钉死；补充 02、03 是看过 MTR 主表以后写的 [N02]。

## 六　没有核的

- 逐窗记录没有打开，借菜单臂没有另一份独立的点值可对 [C24][N05]。
- MTR 低速那一单还冻结着，没有数 [N05]。

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md | cda05daec3f06fc9a05c12d8736c72285211e865aba463a227414f7f5cf5e9cf
C02 | line | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md | 41 | contains "写明是哪几条"
C03 | line | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md | 40 | contains "同时带下端在零以上"
C04 | line | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\first.json | 1 | contains "0.12210823958401998"
C05 | line | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\first.json | 1 | contains "-0.20850916862585075,0.45155895051008976"
C06 | line | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 1 | contains "0.14187176248754796,1.040918465510038"
C07 | line | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 1 | contains "0.171632097625662,1.110061931351108"
C08 | line | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 1 | contains "0.025733341455367098,0.9044288765801762"
C09 | line | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 1 | contains "2.917187864469188"
C10 | line | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 1 | contains "2.795079624885168"
C11 | line | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 1 | contains "41.23402120630626"
C12 | line | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 1 | contains "0.07074711073832979"
C13 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIVED_MTR_SCG_12749_20261227.md | 16 | contains "没有联合带"
C14 | line | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 1 | contains "0.5902591092087048"
C15 | line | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 1 | contains "0.21955623949910805,0.9712330292510614"
C16 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C17 | line | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md | 48 | contains "仍只有 Wayformer 一个"
C18 | sha | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\borrowed.py | 3 | contains "Sdonor"
C22 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 153 | contains "由负责人另批"
C23 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 153 | contains "不算独立样本"
C24 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIVED_MTR_SCG_12749_20261227.md | 16 | contains "没有借菜单臂的独立参照"
N01 | nocode | 本件的定级、收件与保管范围
N02 | nocode | 我的读法、判断与建议
N03 | nocode | 我用两份原件重算的数
N05 | nocode | 没有核到的事
```
