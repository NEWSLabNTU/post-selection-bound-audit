# CL1218 | AutoBot 开发探索 · 逐系统分组汇总表 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-14 22:33 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

已核。K 是锚点 30 米内的可见非自车车辆数。F0 总误差 S − N6，单位毫米，负数表示换对象误差更小。右侧 G 是原主表的收益方向。分档使用固定切点，先按录制段再按车辆日聚合。三系统同窗配对。表格按三位小数展示 [C01][C02][C03]。

| K | 窗数 | 06 | 07 | 08 | 三颗均值 E | 二级重抽带 E | 主表方向 G |
|---|---:|---:|---:|---:|---:|---|---:|
| 0–4 | 1100 | −2.137 | −2.029 | −4.179 | −2.782 | [−9.459, 6.210] | +2.782 [C01] |
| 5–9 | 910 | +0.676 | +0.684 | −1.800 | −0.147 | [−4.252, 4.184] | +0.147 [C01] |
| ≥10 | 905 | −4.969 | −6.076 | +1.312 | −3.244 | [−10.059, 2.688] | +3.244 [C01] |
| 高减低 | 两端各自支持集 | −2.832 | −4.047 | +5.491 | −0.463 | [−10.810, 7.943] | +0.463 [C01] |

解读。总计 2915 窗。按原主程序总体 G 为 +2.501，日带 [0.630, 4.373]。表中二级带在城市层内抽日、日内抽录制段，不拆窗口，名义 98.75%。高低档之差跨零，种子方向不一致，没有观察到预设的稳定趋势或优势反转。机会率和车速构成随档次变化。事后探索，不能推出场景复杂度不起作用或两方法等效 [C01][C02][C03][N01]。

```claims
C01 | sha | T5\cl1218_autobot_dev_scene_groups\dev_groups.json | 9034d5637fb7ae53d6afc63ab88db27bba551b6df0b42f90ff4269009ff8dffb
C02 | sha | T5\cl1218_autobot_dev_scene_groups\REPORT_CL1218_DEV.md | f3124cdd9a105b9920cb3c405f8ed172debf42e46293e848eb16b6be07ad7f08
C03 | sha | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md | cdafaf387d13dbe4e17263d9224170ab9e375937623de71e131726d23fbe45f4
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
