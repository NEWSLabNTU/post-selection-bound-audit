# 场景复杂度与单次换对象收益 | 新分析前的口径快照
Tier 1 - A wrong estimate affects exploratory prose. It can be recovered from the same stored scores.
Action: none
Kind: supplement

2026-12-15 · 事后探索，非登记读数。research-core 和 research-analysis，审查工具 v6。仅固定本次可重复的补充统计，不改变原设计、登记、锁定页或留出流程。已知 CL1218、CL1224、CL1231 的汇总和原切点，尚未计算新分布、斜率、切点或半径结果 [C01][C03][C08][C11][C91][C92][N01]。

## 问题与读法

AutoBot 在哪些密度下换对象 S 比一次前向修正 N6 更有利？同窗 F0 总 ADE 差 E 为 S 减 N6，毫米。两份收益列按 N6 减 S 计算。负值支持 S。按输入锚点计当前有效、非自车、平面距离不超过半径的所有车辆，含上下文与候选。保留未出手、无可换入对象及所有零差。只有两集合斜率区间同向排除零、种子斜率同号、全部替代两端差点值同向时，才描述跨集合稳定线性方向。出现中间起伏只做形状描述。反转需低高两端均值区间在零的两侧且逐种子同向支持。未预设等效界值，任何结果都不能证明独立或因果。机会与速度构成可能变化 [C03][C04][C14][N01]。

## 补充指示与执行顺序

初稿的文档检查拒绝了未声明文档类型的数字说明及缺少来源标记的两行。保留退件，未改检查或方法。第二稿尚未提交即收到补充要求。以本稿为计算前唯一生效快照 [C32][N01]。

SUPERSEDED-OK CLAIMS_METHODS_LOCK.txt 只作为首稿拒绝记录。新稿不替代这项历史事实 [C32]。

第一阶段只核对既有结果。用独立脚本从原分数复现两集合共六个档均值和两个高减低区间，八项全部对上才可进行第二阶段。开发原二级带沿用百分之九十八点七五，WOMD 用原 A95。第二阶段开发同一二级分布另取百分之九十五等尾带，与原带并列。所有新增比较统一百分之九十五，原档内层级权重与新等窗口径分列 [C01][C11][N01]。

按本次确认的十二月十四日转述，单检方向假设。简单档 E 正且复杂档 E 负，同时检视简单减复杂为正。以三种子均值、30 米原档为准。三项双侧区间均严格落在预期一侧且各颗的低高档点值均符合反转才标为“数据支持”。任一项区间排除零且在反方向标为“不支持”。其余为“无分辨力”。两集合均支持且开发整日和原权重对照一致才给总体支持，有明确反向证据则总体不支持，其余无分辨力。单列方向不代表事前验证。区间对比使用同次配对相减，不以两条边际区间相减 [C03][N01]。

## 数据和核对

只用清单中的既有开发逐窗和 WOMD 逐场景收益。其他半径只从原逐窗历史缓存锚点和普查已存距离计数，不读取新真值，不前向，不用 GPU，不处理留出。核摘要、唯一键、同一集合和顺序、无机会逐种子零差。原档与全体重现三种子和合并点值，重现题述高减低区间，用原输出未舍入值核对，误差容差 1e-9 mm。开发按档内录制段内窗、日内段、日、种子逐层等权。WOMD 按最终场景、种子等权。任一不符立即停报，不改检查。原检查与下列新估计分列 [C05][C06][C14][C22][C31][N01]。

## 新估计及分辨力

- 每集合独立。每窗等权，20261006、07、08 各占三分之一。合并分布基于逐窗三者均值。标准差用样本分母，线性插值分位取第 5、25、50、75、95 百分位，另报严格小于零及恰为零的比例 [N04]。列出均值减中位数，绝对差至少达到本集合合并全窗均值绝对值时标记，逐表指出最大差。这是相对量级提示 [N01]。
- 主半径 30 米。用 5、10 作为中高档起点。两套替代起点为 3、8 和 7、13。再用各集合各半径车辆数的经验三分位，取升序第 ceil(n/3)、ceil(2n/3) 项为低、中档上界，相同计数不拆开。15 和 50 米均给原切点及三分位。报告各档支持和合并均值、高减低及区间。空档不改切点，少于 30 窗仅列覆盖 [C31][N01]。
- 三个半径都用原始整数 K 对 E 做带截距的一元最小二乘，给每增加一辆的斜率、区间。图用 30 米的 0–2、3–5、6–8、9–11、12–14、15–17、18 以上各组，横坐标为实际平均 K，给合并均值、逐点区间和窗数。预先补查弯曲形状，以原三档中档均值减两端均值的算术平均，直接重抽对比，避免仅凭图形判断。该对比不检验一般非线性 [C31][N01]。
- 每集合用 NumPy PCG64 种子 20261215 整体有放回抽 n 窗 10000 次，三种子、所有档及半径共用索引，档内重算分母，切点固定。双侧百分位区间取第 2.5 和 97.5 百分位，线性插值 [N02]，任一抽次无支持则该区间不可估。开发再按城市层内整车辆日有放回抽，种子 20261216，保留日内各窗，仍为等窗目标。该补充检验窗内相关对不确定性的影响。均为逐项名义区间，无多重校正，不推断新训练种子 [N01]。
- 以两侧一类错误率百分之五、功效百分之八十、加性位置平移及正态近似估算最小可检差。将标准正态第 97.5 和 80 百分位之和乘以高低档均值差标准误 [N03]。等窗用两档样本方差各除以窗数再相加开根，合并用同窗种子均值的方差。整日对照用重抽差值标准差。并排同权重的全体 E、差值及其区间，保留原主表估计作参照。若最小可检差大于主效应绝对值，说明对同量级差异的分辨力不足。无须任何新访问 [N01]。

```claims
C01 | sha | T5\cl1218_autobot_dev_scene_groups\REPORT_CL1218_DEV.md | f3124cdd9a105b9920cb3c405f8ed172debf42e46293e848eb16b6be07ad7f08
C03 | sha | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md | cdafaf387d13dbe4e17263d9224170ab9e375937623de71e131726d23fbe45f4
C04 | sha | T5\cl1218_autobot_dev_scene_groups\inputs.sh | 7a73f5f258e7443a6d7c9457ef2985409e4197fc185b85a637d4dc7303bf5a99
C05 | sha | T5\cl1218_autobot_dev_scene_groups\dev_groups.py | a230ca8f110837de19d22977dbd669c639bda0a749ce12e72e64df4638b5ed01
C06 | sha | T5\cl1218_autobot_dev_scene_groups\dev_groups.json | 9034d5637fb7ae53d6afc63ab88db27bba551b6df0b42f90ff4269009ff8dffb
C08 | sha | T5\cl1224_scene_groups_reconciliation\REPORT_CL1224_RECOMPOSE.md | 4cb51b4fd940fef08209689d5e975a5c603a76b51e8080d5898fdc1c0d75c31e
C11 | sha | T5\cl1231_womd_groups\REPORT_CL1231_WOMD.md | cbac9b336f7d343ab89250e050cb12a992fa0dca2e73d5cc13cea07b518dda47
C14 | sha | T5\cl1231_womd_groups\w2_groups.sh | 898c54f1f63f99998ccc542c296ef9b84b2a9261c22e6ba3d34cccba7f89e52c
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9057_10.4.42.241\stdout.txt | dfa5b2c8cc90ec6d00df1b7edc2a2e315a58fa202de691af012095df09a66d6a
C31 | sha | T5\scene_complexity_20261215\SOURCES.txt | abbc4c5753fb360b94efffacc6556ecb168b1d7040d6d6d623a54a0a888deca1
C32 | sha | T5\scene_complexity_20261215\CLAIMS_METHODS_LOCK.txt | f955ff8308a74194c5cc473961ca07769be9b5054969dc6ecabf08625b9a5f34
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | User scope and prospective statistical definitions for this descriptive extension only
N02 | nonvalue | 2.5,97.5 | Nominal bootstrap probability levels chosen before recomputation
N04 | nonvalue | 零 | Definition of exact ties, not observed frequency
N03 | nonvalue | 97.5 | Normal quantile for the two sided design calculation
```
