# CL675 登记草稿 r2：MTR 训练确定性的偏离，附负责人 22:45 的裁定与给设计页的事项（草稿，不是冻结件）

级别 1 - 这是草稿；写错的代价是设计页按不对的条文去送复审，多一轮；恢复途径是设计页冻结前的跨模型族复审。
Action: none
写于 2026-11-27 22:47，审查方（MTR 复现性问询的撰写与对照会话）。收件：负责人；写出设计页草稿 r4 [C01] 的审查会话（第 1 至 5 节并入设计页第 6 节，第 6 节各项并入设计页相应小节）。本文件取代 r1 [C02]，r1 没有被任何会话使用。输入：负责人 22:21 与 22:45 的消息、10-30 裁定记录 [C03]、Wayformer 计划 [C04]、UniTraj 仓库里的聚类脚本与配置。写入目标：本文件。下游：设计页；冻结随设计页一起走复审，本文件自己不冻结任何东西。可能的花费：无。

## 1 已裁定（逐条对应负责人原话）

22:21 的三条：
1. “我决定 MTR 不做暴露重训。”
2. “这样正式训练用原核，加三项条件（启动前指定被评分的运行、检查点发布时存摘要、未经裁定不给重跑打分），由你登记一条偏离。”
3. “确定反向只写成验收工具，不进正式训练。”

22:45 的一句：“两件事情我都同意。”它回答的是我 22:41 请他定的两件事，照我当时的原文：
4. 意图点改为“两个数据集各自重聚”，取代 22:23 裁定记录的第 3 句 [C05]。
5. S4 照两级线加单样本补救（内容见第 3 节 S4）。

同一条消息里他另提三点，自己标为“建议补三点（你可以质疑和反驳）”，其中第 (1) 点他标为假设。原话与我的处理在第 7 节，不算裁定。

**尚未有他明确一句话的**：第 2 节的表述、第 3 节 S1 至 S3 与 S5 至 S8、第 4 节的展开。22:30 他转来的一段想法里有“可以确认”，那一段是以“想法”的形式给我比较的，我没有把它当裁定。

## 2 偏离的是哪几句（审查方的表述，待负责人确认）

对照 10-30 裁定第 1 项 [C03]：

- **“确定性算法不支持就报错停止”[C06]。** MTR 的两个自编注意力算子不在 PyTorch 确定性开关的管辖内，反向里的浮点原子加既不报错也不被修正。偏离：对这两个算子，严格模式的报错机制不起作用，改由第 3 节的归因测试来界定它们是不确定性的全部来源。
- **“未经格式化舍入的逐步损失一致”与“指定检查点的模型、优化器、调度器及相关随机状态一致”[C07] [C08]。** 偏离：这两项在正式训练所用的配置（原核）上不作要求；它们在“把两个算子的反向换成确定实现”的验收配置上、在预先固定的短段上照原文验收。
- 不偏离的：样本身份与次序一致、初始模型状态一致 [C09]，在正式配置上照原文验收；“无 dev 依赖”照旧；绑定软硬件版本、精度、随机源与环境变量照旧。
- 宣称范围：“该绑定环境与测试范围内，入口与两个算子之外的部分复现；两个算子的反向不可逐位复现”。

## 3 审查方补充（S4 已裁；其余待负责人确认，未确认前不作为规则写进任何派发）

| # | 补充 | 它对研究问题做什么 | 被否的替代 |
|---|---|---|---|
| S1 | 确定反向写成慢而简单的参考实现，不新写 CUDA 核（主审查会话的建议，我同意）；前向核不动，换上之后前向输出逐位不变；四个梯度输出对双精度参考核对后才用于验收。怎么做由执行方定 | 验收工具自己若有错，第 2 节的验收没有意义；简单实现把出错面降到最小，对应负责人对“错训风险”的顾虑 | 新写确定的 CUDA 核：快，但正是负责人不要的那种新代码 |
| S2 | 归因测试在正式的批大小上做：同一状态、同一批，原核重复反向若干次，首个不同的节点须是两个算子之一且其输入相同。参考实现太慢就缩短段长，不缩批 | 把“验收配置通过”接到“正式配置的噪声来自这两个核”上 | 在小批上做：键被多个查询共用的程度不同，结论接不上 |
| S3 | 短段恢复测试用确定反向做一次，逐项通过 | 正式训练中断后续训，恢复语义是核过的 | 禁止续训、中断即换新身份重跑：原核下重跑并不比续训更“相同” |
| S4（已裁） | 评估前向的无标签检查，在任何 dev 打分之前。(a) 同一检查点重复前向；(b) 同一样本换批内位置与换批次构成；(c) 五个标签键换两种合成内容而输出不变。(b) 的线沿用 Wayformer 计划已签的两级结构 [C10] [C11]：轨迹最大差超过 0.1 mm 先调查；通过条件是不超过 1 mm 且 Top-1 序号相同。不过时的补救现在写定：评估改单样本前向并重做 (a)，不放宽容差 | 论文的读数全在评估前向上；训练不可复现之后，这是读数可复现的全部保障 | 先登记逐位相同、不过再推容差：那是看了数再画线（主审查会话已收回） |
| S5 | 原核同种子短段两次启动，记录首次分歧的步与指定步上的参数距离；作描述，不设门 | 披露时有实测可写 | 设容差门：分歧随步数增长，长段上的容差没有意义 |
| S6 | 入口断言注意力版本为 v2 | v1 的前向也有原子加，误用会让评估前向也不可复现 | 靠配置默认值 |
| S7 | 论文写“三次独立训练”，写明 MTR 训练不可逐位复现、被评分的运行在启动前指定 | 范围说准 | 不写 |
| S8 | 检查点发布时在两台主机各存一份并核逐张量摘要（主审查会话的建议，我同意） | 训练不可逐位复现之后，检查点丢失即不可重建 | 单机存放 |

## 4 负责人三项条件的落点（审查方对条文的展开，待确认）

- “启动前指定被评分的运行”：每个数据集、每颗种子在启动前登记一个运行身份；中断后的续训沿用同一身份，每次启动记入运行记录。
- “检查点发布时存摘要”：按张量逐项的摘要，不用整文件的字节摘要，与 10-30 裁定一致 [C12]；摘要带时间戳；两台主机各一份（S8）。
- “未经裁定不给重跑打分”：指定运行之外的任何同配置运行，不做 dev 及其后的任何打分，除非负责人另行裁定。

## 5 这条偏离让我们失去什么

- 不能再用“两次运行逐项相同”来证明某次入口修订没有改变 MTR 的训练。
- 种子不再对应单独一个 MTR 模型；检查点靠存档与摘要确认身份，不能事后重新生成。

## 6 给设计页的事项（不属于确定性偏离；请写设计页的会话并入）

**6.1 意图点（已裁：两个数据集各自重聚）。** 设计页 r4 第 2 节表里“意图点文件”一行、第 3.2 节“我的决定”与第 3.3 节的判据候选随之改写或作废；“改动落在对象上限一处”改为两处。要登记的性质（审查方补充，待确认）：
- 用仓库自带的聚类脚本，在各自训练集上做；每个数据集聚一次，三颗训练种子共用，训练前存档并记摘要。
- 脚本把结果写回配置所指的意图点文件路径 [C13]，须改指新文件；聚类之后两个自带文件的摘要不变 [C14] [C15]。
- 脚本先构建训练集 [C16]，所以排期在全量构建之后；先建的那一批做显存与时间测量时用自带文件即可。
- 随机性：脚本开头设了种子 [C17]，其中包含 numpy 的全局随机源 [C18]，但到聚类之前数据集构建还会消耗同一个随机源 [C19] [C20]。登记成性质：同一输入上跑两次，产物逐项相同才算固定；不相同再给聚类器显式设种子，并记为对仓库脚本的一处改动。聚类库版本要绑定。
- 聚类用一个单独登记的种子，不用三颗训练种子之一（负责人 22:45 的建议，我同意；脚本读的是与训练相同的那个配置键 [C17]，所以要在聚类这次运行里另行指定）。
- 未来长度登记为 60 帧，与 UniTraj 默认 [C21] 及 Wayformer 相同；脚本取的是最后一个有效未来位置，照实写进方法。
- 自带锚点与自聚锚点的距离比、被用到的锚点个数：作描述量，两个数据集都报，不设门。
- 已核实的来源事实：UniTraj 的 8 秒文件 [C15] 与 MTR 官方仓库的 WOMD 文件 [C22] 三类各 64 点数值逐项相同（我读 pickle 字节取数组比对，未加载）；6 秒文件聚自哪个数据集仍是未知。

**6.2 数值噪声这条竞争解释（写进设计页第 8 节）。** 事实：AutoBot 的批内位置与批次翻转实测上界约 0.19 mm [C11]，dev 种子 1 的赢家差中位数为 0.499 mm [C23]，两者同量级。负责人 22:45 建议直接测“空动作”。我的处理见第 7 节第 (3) 点：它的落点是已登记的噪声对照里的零幅一支，不另造对照。

**6.3 负责人请转告的一件事（原话）：**“数值噪声与赢家差同量级这一竞争解释对 AutoBot、Wayformer 同样成立，请查 AutoBot 协议里原始输入与变体的批内位置是怎么规定的，写进设计页第 8 节。”

## 7 负责人 22:45 的三点建议：原话与我的处理

**(1)** “换批检查请在全部开发窗口的原始输入上做一遍（不需要标签），报最大偏差与 Top-1 序号改变的窗口数；理由是 MTR 有 NMS 与离散选择，少量样本上的‘序号相同’管不到全体。这是假设，你有反例请指出。”
- 我没有反例，同意，并入 S4(b)。已登记的噪声对照对零幅生产也是逐行全量核对 [C24]，这与它一致。
- 补两句：换批分两种做，换批内位置与换批次构成各一遍；WOMD 上用哪一组窗口按 WOMD 自己的登记定，不从 nuPlan 开发集搬。送进模型的未来字段照设计页第 5 节用清零后的输入。

**(2)** “聚类用一个单独登记的种子，不用三颗训练种子之一。”同意，已写入 6.1。

**(3)** 他的建议：对同一个输入做“空动作”，内容完全不变，只换它在批里的位置；用和正式读数相同的统计量算一遍；作为阴性对照写进第 8 节，和正式读数并排报告。
- 方向我同意。有两处要改，一处要先查：
- **不另造对照。** Wayformer 计划里已登记的噪声对照有零幅一支：零幅生产的每一行与原生参照对齐，轨迹最大差超过 1e−4 m 须查明，超过 1e−3 m 或 Top-1 改变不通过 [C24]；它的读数用的是按候选数配平的最大值 [C25]。这就是“空动作”，而且已经按“每窗取最大”的挑选方式配平。MTR 照 Wayformer 计划做噪声对照时，把零幅一支的读数从通过与否扩成并排报告即可。
- **为什么要配平。** 正式读数是每窗在几十个候选里取最大（AutoBot 开发集中位数 38 个 [C23]）。单个空动作的“收益”低估了噪声能造出的赢家：要每窗做与候选数相同个数的空动作、放在真实候选会占的批内位置上、再取最大。
- **标签的界线。** 轨迹层面的差不需要标签，可以在任何开发集打分之前做。“收益的大小与符号”是 ADE 的差，需要标签，放进已登记的那一次开发集读取里一起算，不另开一次访问。
- **先查的一件事。** 我读的是 Wayformer 计划里的几行 [C24] [C25] [C10] [C11]，没有读噪声对照的原始协议文件。零幅一支在 AutoBot 上实际是否逐位相同、生产时原始输入与变体的批内位置如何排，由写设计页的会话查原始协议后写定（即 6.3）。

```claims
C01 | sha | T5\cl674_survey_ruling_design_r4_womd_survey\DESIGN_MTR_THIRD_MODEL_DRAFT_20261127_r4.md | bb17e2076c9c57d0c1efa6bba59cca79e479f3d3c43da2242055db58f8ef386d
C02 | sha | T5\cl673_mtr_determinism_deviation_draft\DEVIATION_DRAFT_MTR_DETERMINISM_20261127.md | 14dbe23baf4b06f834770251291bf0b39b76fa717b23784ea8897a4be120f6ab
C03 | sha | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | d516e78159d0d75a4ed412b8e44a1f90f27c49e838e44c30ed5bf49a784e16ca
C04 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C05 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 7 | contains "意图点文件：同意直接用自带的 6 秒文件"
C06 | ruling | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | 9 | contains "确定性算法不支持就报错停止"
C07 | ruling | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | 13 | contains "未经格式化舍入的逐步损失一致"
C08 | ruling | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | 14 | contains "指定检查点的模型、优化器、调度器及相关随机状态一致"
C09 | ruling | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | 12 | contains "实际样本身份与顺序一致，初始模型状态一致"
C10 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 318 | contains "置换／批次翻转≤1e−3 m 且 Top-1 相同"
C11 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 500 | contains "For Wayformer, an exceedance of 0.1 mm requires investigation before freeze. The changed-batch pass criterion remains at most 1 mm with identical Top-1."
C12 | ruling | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | 16 | contains "也不能直接用整个 checkpoint 文件字节 SHA 判断数值状态一致"
C13 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\k_means.py | 58 | contains "with open(cfg['MOTION_DECODER']['INTENTION_POINTS_FILE'], 'wb') as handle:"
C14 | sha | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\cluster_64_center_dict_6s.pkl | c4239e2f6261e1811de43fcf5a65e19245cf0cc1bbb281c52119bf250d7bab88
C15 | sha | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\cluster_64_center_dict_8s.pkl | 91640dfd39048601f9c4cca1b4b1f12a8f5963d9a14fd7d1b1e07c8d2701954e
C16 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\k_means.py | 20 | contains "train_set = build_dataset(cfg)"
C17 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\k_means.py | 16 | contains "set_seed(cfg.seed)"
C18 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\utils\utils.py | 36 | contains "np.random.seed(seed_value)"
C19 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 90 | contains "np.random.shuffle(data_list)"
C20 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 526 | contains "np.random.shuffle(data_list)"
C21 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\config.yaml | 16 | contains "future_len: 60"
C22 | sha | T5\cl649_three_model_tech_survey\repos\MTR_official\data\waymo\cluster_64_center_dict.pkl | 68fa2f4fd457b961e40270cbd403060ae8449ebaae3e2f12096541bbf3b3416e
C23 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 497 | contains "The median candidate-bearing window had 38 candidates, and available development measurements included a 0.499 mm median seed-1 winner gap"
C24 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 272 | contains "轨迹最大差 >1e−4 m 须查明，>1e−3 m 或 Top-1 改变不通过"
C25 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 499 | contains "row permutations can change the candidate-count-matched maxima"
```
