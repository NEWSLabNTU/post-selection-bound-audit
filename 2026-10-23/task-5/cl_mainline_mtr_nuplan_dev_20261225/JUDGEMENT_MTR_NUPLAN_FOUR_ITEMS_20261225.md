# 给统筹：MTR nuPlan 四件的判断（次序超线的读法、06 与 07 先评、留出走查四问、两句签字措辞）

Tier 3 - 若这里判错，开发集标签的读取会在读法或处置没定清时发生，读过补不回；恢复途径：本件不批读标签，四次读取各自另签 [N01]。
Action: none
写于 2026-12-25 18:24，主线总表（二）（Claude 对话）。对象：MTR nuPlan 会话的申请 [C01] 与留出走查 [C02]。我读了申请全文和走查第一、三、四、八节；申请配套的开发集评分走查与证据清单没有读，四次读取签字之前我先精读这两件 [N01]。

## 一　打乱次序超线

1. **查因我接受。** 两颗超线的次数、最大差、首选变化数，和“把原邻居放回后差异消失”这一步，申请的凭据都由机器对过原始输出 [C01][C03]。它是模型自己的性质：挑最近 7 个邻居时，等距的地图折线按输入次序取舍 [C01]。不是我们流程的数值错误 [N02]。
2. **读法。** 可以写：MTR 的输出随周围对象的存放次序而变；同一批对象换次序，被打分的首选轨迹中位只动 0.0006 毫米，抽查的 3,200 个动作里 06 有 274 个、07 有 189 个超过 1 毫米，最大约 20 毫米 [C01]。不能写：MTR 的输出与对象次序无关；也不能把单个动作的收益全部读成“换了谁”的效果，因为删除和替换都会挪动后面对象的次序 [C01][N02]。
3. **要用登记的次序对照量这个底噪，不另设计。** nuPlan 登记的对照是 07 那一颗的两种写回比较，登记写明它量的是次序敏感，不是另一个打分终点 [C04]。请在它的读数里加一个不读标签的量：每个替换动作，被打分的首选轨迹在两种写回之间的 30 帧平均位移；再取每窗各动作里的最大值 [N03]。
   - 用处：任一动作的误差因次序而变的量不超过这个位移；每窗事后上界因次序而变的量不超过每窗的最大位移 [N03]。这是三角不等式，不需要标签 [N03]。
   - 它不挡 06、07 的评分，标签合上以后也能补 [C01]。原位写回那份账不要拿去打分，登记没有这一项 [C04]。
4. **MTR WOMD 首读前：要问一句，不改程序。** MTR WOMD 的主表里已登记次序对照各行 [C05]，收益层面的底噪随首读得到 [N04]。请 MTR WOMD（241）答两问：读标签前的核对里有没有“换次序须过 1 毫米线才放行”这一条；有的话在真账本上的结果是什么 [N04]。若入口只认“通过”，要在首读批示前按同样办法处置；没有这一条就不挡首读 [N04]。同一架构在 WOMD 上很可能有同样的并列，这是推断 [N04]。

## 二　06、07 能否先于 08 评

- **能。** 逐颗的条款写明一颗可用的检查点能支撑它自己的原生误差、数值核对和单颗描述 [C06]；第 365 行那一格列的是三颗这一阶段要做的事，我同意读作范围，不是开评的条件 [C07]。负责人 12 月 13 日说过 06 先往下走 [C08]。
- **两个条件。** 第一，Δ_MTR 在看任何策略收益之前锁定 [C09]，所以 06、07 评分时不算、不打印任何策略收益和事后上界，申请已这样写 [C01]。第二，08 用哪个检查点要在 06 第一次开标签之前写定并绑定摘要规则，这样先看到 06、07 的可用性和原生误差不会影响 08 的取舍；这一条是我加的 [N05]。

## 三　留出走查第八节四问

1. **“同一份生成程序”的写法：同意改，这是我原条件写错了。** 留出版多了丢未来帧和查放行件两步，摘要必然不同，我写条件时没有先走一遍程序 [C02][C10]。改为：同一份单窗程序和绑定包（按摘要）；留出版外壳先在开发集 2,915 窗上全量重建，逐窗逐字节相同才用 [N06]。这改的是负责人已同意的五条之一，请负责人点头 [N06]。
2. **留出账本的严格数值界：做。** 标签合上后补不了，代价约一小时，失败只记缺 [C02]。
3. **留出证书账用 118 两张卡：科学上可以，三个条件。** 每颗在分卡之前先用这一颗的检查点在固定样本上证明两张卡逐位相同，06 已有，07、08 各自要有；按整窗分卡并逐窗记下是哪张卡；正式账仍在一张卡上 [C02][N07]。多占一张卡是排期，归统筹 [N07]。
4. **登录 241 重跑第 2 版构建程序、写施加程序和比较器：科学上无异议。** 只碰开发集，日志记“构建，不是读取”；留出目录在放行前不进 [C10][N07]。授权归统筹 [N07]。

另外三处照走查的建议写进口径页：MTR 保持现有运算次序并写明与 Wayformer 的差只在舍入；接标签的真值文件按摘要点名；MTR 的键与无标签资格键清单做双向比对 [C02][N07]。申请第八节的逐动作三秒终点误差：加，读后补不了，代价可忽略 [C01][N07]。

## 四　负责人签字的两句（定稿建议）

签这两句不等于开标签，四次读取另签 [N08]。

**句一，打乱次序超线（06、07）：**

> MTR nuPlan 06、07 的打乱次序核对超过 1 毫米线，我已知悉。原因已查明：模型挑最近 7 个邻居时，等距的地图折线按输入次序取舍，另有单精度舍入。1 毫米线不改，结果照“超线”登记。两份账里每个动作的对象次序固定；在此前提下，这两颗的开发集评分不因这一项被拒。论文须写明 MTR 的输出随周围对象的存放次序而变，并在事后上界旁报次序对照的量级。

**句二，装批差异（06、07）：**

> MTR nuPlan 06、07 正式账与证书账的全量比较有超过 1 毫米的差，我已知悉。原因已查明：单精度舍入，被等距地图折线的取舍放大。处置：以正式账为准，证书账不替换正式账，留在比较里；首选不同的动作照登记计数并报告。

两句的依据：登记写的是超差先调查、后解释，没有写不许打分 [C11][C12]；证书账不得悄悄替换正式账 [C12]；装批查因的结论见 12 月 12 日的报告 [C13]。

## 五　没核的

- 开发集评分的走查与证据清单全文、入口候选改动的差异文件、查因的原始输出本身（我只看了机器核对的凭据）[N09]。
- 08 的检查点取法现在写在哪里，我没有查 [N09]。

```claims
C01 | sha | T5\cl1332_mtr_nuplan_118\exec\APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md | 66124535465b07008b756a505c72d20472b79a1ad79f4db2cc7c42ee20f64771
C02 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225.md | d39c6ebde13d6092a3431c0362ac70b4756a6c6fa295fb70ae2d133a3767768c
C03 | line | T5\cl1332_mtr_nuplan_118\exec\CLAIMS_APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.txt | 46 | contains "orders_changed"
C04 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 130 | contains "this is order sensitivity, not an additional all-seed scored endpoint"
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\TABLE_NAMES31.txt | b522eeaf1a17f8fd7099d1b33296f46ead9ba06c8af8e47efcb126f0ba948b66
C06 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 257 | contains "One authorized usable checkpoint can support its own native error"
C07 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 365 | contains "Under later release: own F3 dispositions"
C08 | line | T5\cl1108_ruling_mtr_nuplan_s06_first_and_correction\RULING_CL1108_MTR_NUPLAN_S06_FIRST_AND_CORRECTION.md | 18 | contains "行，那就06先往下走。"
C09 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 167 | contains "calculate and lock that scale before computing or seeing any formal or certificate policy gain"
C10 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\RECOMMENDATION_MTR_NUPLAN_HELDOUT_INPUT_SOURCE_20261225.md | f109c8d316ada199c004f69e6fcc28f7744945892c9fdb9b5591465068933bcf
C11 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 71 | contains "T5、置换或改批超差先调查后解释。"
C12 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 87 | contains "the certificate never silently replaces the formal ledger"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_21_PACKING_CAUSE_20261212.md | 10 | contains "四组超线的原因都是单精度舍入"
N01 | nocode | 本件的定级、范围与已读未读
N02 | nocode | 主线总表（二）对查因的判断与读法
N03 | nocode | 主线总表（二）建议加的无标签量及其界的推导
N04 | nocode | 对 MTR WOMD 的两问与推断
N05 | nocode | 主线总表（二）加的条件
N06 | nocode | 主线总表（二）更正自己的条件，待负责人确认
N07 | nocode | 主线总表（二）对走查各问的科学判断与归属
N08 | nocode | 两句签字的范围
N09 | nocode | 未核事项
```
