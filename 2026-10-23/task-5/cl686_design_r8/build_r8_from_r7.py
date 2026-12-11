# Builds design page r8 from r7 by exact single-occurrence replacements; everything else stays byte-identical.
import hashlib,sys
src='../cl684_design_r7_section8/DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r7.md'
raw=open(src,'rb').read()
assert hashlib.sha256(raw).hexdigest()=='06e6827c97d2f44100fe6650a7784ce4b6f111bc2d0934f303039e8aa7b9d356'
t=raw.decode('utf-8')
def rep(old,new):
    global t
    assert t.count(old)==1,(t.count(old),old[:40])
    t=t.replace(old,new)
def line_starting(prefix):
    ls=[l for l in t.split('\n') if l.startswith(prefix)]
    assert len(ls)==1,(len(ls),prefix)
    return ls[0]

rep('# 第三模型设计页草稿 · MTR 部分 r7（第 8 节写全：竞争解释、对照、分辨率、结果表、代价；评估装批并列两个候选）',
    '# 第三模型设计页草稿 · MTR 部分 r8（并入 11-28 08:52 的三条裁定；模态身份对上登记原文；带半宽先验；结果表里“方向”的读法）')
rep(line_starting('写于 2026-11-28 08:39，审查方'),
    '写于 {{NOW}}，审查方（按交接 [N01] 新开的审查会话）。收件：负责人与主审查会话。本文件取代 r7 稿 [N02]。相对 r7 的改动：第 2 节 Top-1 一行；8.2 节表的第 8 条及其后一段；8.3 节加三段（Wayformer 的评估装批、负责人对开发集账本的裁定、AutoBot 留出集账本的状态）；8.4 节阳性对照一句；8.5 节补带半宽先验；8.6 节换概率文件并加“方向”读法一段；8.8、8.9 节与第 9 节更新。其余文字与 r7 逐字相同，由本目录的生成脚本从 r7 逐处替换得到，其中的引用由文末的引用核对一并重核。输入：r7、交接与裁定记录 [N01][N03]、登记修订冻结件与补充 01 [N04][N05]、留出登记冻结件 [N06]、AutoBot 策略阶段报告 [N07]、UniTraj 的 NMS 函数与 MTR 出口函数。写入目标：本目录。下游：负责人定 8.6 节的读法与 8.2 节的两项待登记；评估装批与地图方案等实测；之后送 GPT 一侧复审，再锁定。可能的花费：无。本页须在 AutoBot 留出集揭示之前锁定。')
rep('| Top-1 | 待登记 | 评估态 64 路经 NMS 留 6 条，6 个分数不归一，取最大者 [M05]；Wayformer 计划里“概率和偏离 1 即停”的数值门不能照搬 |',
    '| Top-1 与模态身份 | **模态身份已裁；两项待登记** | 负责人 11-28 08:52 确认模态身份取同一个查询序号 [N08][N09]。读码结论（已核实，未运行）：64 路分数先做 softmax [N10]，NMS 按分数降序排好 [N11]，第一轮取的就是分数最高的那一路 [N12]；所以 Top-1 等于 64 路里分数最高的查询，它的身份与轨迹不经过 NMS 的取舍。留下的 6 个分数是 64 路 softmax 里的 6 个，和小于 1，Wayformer 计划里“概率和偏离 1 即停”的数值门不能照搬。两项待登记（并列规则、概率加权 ADE 的权重）见 8.2 节 |')
rep(line_starting('| 8 | MTR 特有：'),
    '| 8 | MTR 特有：评估态 64 路经 NMS 留 6 条，分数不归一 | 输入的微小改动可以换掉留下的 6 条 | 登记原文：模态编号取模态概率最高的那个，切换指示是动作下的编号与原始输入的编号不同 [N13]；同模态的收益空间是不切换的动作上的最大收益与 0 的较大者 [N14]。MTR 上编号取查询序号 [N09]；Top-1 是 64 路里分数最高的查询，不经过 NMS 的取舍（第 2 节），所以切换指示与同模态的收益空间都从 NMS 之前的 64 路输出算，不出现“原始输入的 Top-1 查询在变体里被 NMS 压掉”的缺失。NMS 够得着的是 minADE@6 与留下哪 6 条。换模态份额并列报 Top-1 终点位移 [N09] | **r8：已有定义**；并列规则与概率加权 ADE 的权重待登记 |\n\n'
    '**第 8 条的说明与两项待登记（r8）。** 裁定第 2 条里“同模态的量从 NMS 之前的 64 路里按原始输入 Top-1 的序号取”一句，对上登记原文后的写法是：在 64 路输出上定每个动作的 Top-1 查询序号，序号与原始输入相同的动作算不切换，同模态的收益空间在这些动作上取最大。台账 08:47 条担心的缺失不会出现，原因见上表。另一种读法（不管变体的 Top-1 是谁，都拿原始输入 Top-1 那一路在变体里的轨迹打分）是登记里没有的新量，我不加：它不服务第 1 节的句子，AutoBot 与 Wayformer 上也没有登记对应的量。相邻意图点之间的切换轨迹可以几乎不动，所以 MTR 的换模态份额不与另两个模型的直接比，这一句是假设，未核。\n\n'
    '- 并列规则（我的决定，待负责人裁）：64 路最高分并列时取查询序号最小的一路，在模型之外从 64 路输出算。理由：Wayformer 计划的规则是取首个最高、保留原序 [N34]；NMS 里降序排序对并列分数的先后，代码没有写明，是否稳定我没有查。无标签检查的性质：全部开发窗口的原始输入上，模型外算出的 Top-1 轨迹与模型返回的 6 条里分数最高的一条逐位相同。不选的方案：直接用模型返回的第一条；并列时它取决于排序实现。\n'
    '- 概率加权 ADE 的权重（我的决定，待负责人裁）：在 64 路上算，用 64 路 softmax 概率。理由：登记补充 01 要求直接用账本里存的模态概率、不重新归一化、概率和偏离 1 即停 [N15]；64 路 softmax 的和为 1，这条门原样适用，而且不随 NMS 留下哪 6 条而变。不选的方案：把留下的 6 个分数重新归一化；它与“不重新归一化”相悖。代价与会改变决定的证据：与 AutoBot、Wayformer 的 6 模态加权量模态数不同，并列时写明；账本要存 64 路输出，体积见 8.8 节，排不下时改存逐动作的 64 路概率与逐路 ADE 所需的最小量，由执行方在容量预算里报。minADE@6 照旧用 NMS 留下的 6 条。')
rep('31 槽专用的账本工具我没有找到（没有在 T5 根目录递归找）。',
    '31 槽专用的账本工具我没有找到（没有在 T5 根目录递归找）。\n- r8：负责人 11-28 08:52 确认 Wayformer 的单样本前向吞吐与 MTR 的一并测 [N08][N16]。Wayformer 的评估装批与 MTR 的一起等吞吐读数再定；计划里评估批大小本来就列在待签 [M68]。')
rep('这项检验要写进偏离草稿 S4(b) 的做法里。',
    '这项检验要写进偏离草稿 S4(b) 的做法里。\n\n'
    '**负责人 11-28 08:52 的裁定（r8）。** AutoBot 开发集账本不重做；位置方向性检查排在 AutoBot 留出集揭示之前 [N08][N17]。\n\n'
    '**AutoBot 留出集账本的状态（r8 查，读留出登记冻结件；没有连服务器）。** 登记写明：7b 获批前不读取、不列出留出数据 [N18]，不打开、不列、不构建任何留出输入 [N19]；次序是批准、受保护构建与核对、无标签前向与账本、封存、连接标签 [N20]；账本的保留内容、预算及其余安排在 7b 定 [N21]。7b 的批准记录，我在台账含“7b”的各行与总交接主文件里没有找到。据此留出集账本还没有生成；这一句是从记录推断。含义有两条。第一，检查结果要赶在 7b 绑定留出集账本的装批之前回来，比“揭示之前”更早。第二，结果不好时的补救是在 7b 里给留出集账本另定装批（单样本前向，或原始输入与各动作固定批内位置），代价是前向时间，不涉及标签。检查的通过线沿用已登记的容差门 [M45]；“有方向”怎么判还没有推导，先问 Codex 与 Fable，再请负责人定。')
rep('（我这一轮没有重读那份结果）',
    '（r8 读了报告：五项里最大的一项是 0.53 mm，Δ 为 3.19 mm，状态为未通过 [N32]）')
rep('- 欠着的一项：AutoBot 开发集各读数的带半宽可以当先验，我这一轮没有去读那几张表；送复审之前补上。',
    '- 带半宽先验（r8 补；读 AutoBot 策略阶段报告的 θ 表，由脚本重算 [N22]）：AutoBot 在 nuPlan 开发集、40 个车日、名义 98.75% 带下，三系统平均的 θ1 至 θ4 点值为 −1.01、−0.67、−0.17、−0.17 mm，带半宽为 1.18、1.17、0.73、0.86 mm，合 Δ 的 0.37、0.37、0.23、0.27 倍 [N23][N24][N25][N26]。逐系统的带半宽在 0.165 至 2.638 mm 之间，最宽的合 Δ 的 0.83 倍 [N33]。四条三系统平均的带都含 0，上端都在 Δ 之下。逐系统的点值符号在 AutoBot 自己的三个系统之间就不一致：θ2 与 θ3 都是两负一正 [N27][N28]。\n'
    '- 对 MTR 的含义（推断）：同样 40 个车日时，逐系统的带大致能把 Δ 量级的 θ 与 0 分开，分不开 1 mm 以下的符号。WOMD 上 AutoBot 的 θ 我没有找到，WOMD 没有先验。')
rep('重训另行登记 | 见概率文件 [M75] |','重训另行登记 | 见概率文件 r2 [N29]；r7 时的一份 [M75] 写在读 θ 表之前，留存 |')
rep('各照计划 2.4 节的分支输出原句；策略阳性对照未通过时照登记的降级条款。',
    '各照计划 2.4 节的分支输出原句；策略阳性对照未通过时照登记的降级条款。\n\n'
    '**“同向”与“方向相反”怎么判，读法里没有写（r8 发现；我的决定，待负责人裁）。** 读法的出处写的是“只描述方向与相对 0、Δ 的位置，不设新的门槛”[N30]，Wayformer 计划照引 [M74]；登记修订、策略阶段登记与留出登记三份冻结件里我检索“同向”“方向相反”没有命中。AutoBot 的 θ 点值离 0 不到一个带半宽，逐系统的符号在它自己的三个系统之间就不一致（8.5 节）。若“方向”按点值符号读，MTR 落进“方向相反”一格主要由噪声决定，主结论会因为符号的偶然被写成“依赖模型”。\n\n'
    '- 我的决定：在 MTR 的计划里把“方向”写成带相对 0 的位置，用登记报告里已有的“带下端对 0”“带上端对 0”两栏 [N31]，不新造数值线；逐数据集按三系统平均的 θ 判，逐系统的并列报告。四格相应为：门失败；四个 θ 的带对 0 与对 Δ 的位置都与 AutoBot 的相同；对 0 的位置相同而对 Δ 的位置有不同；至少一个 θ 的带对 0 的位置不同。\n'
    '- 理由：这样“方向相反”对应的是带分得开的差别，“结论依赖模型”这句话才有读数支撑。\n'
    '- 主要风险与会改变决定的证据：这是看过 AutoBot 开发集 θ 之后写的读法，论文里照实标注。它对 Wayformer 同样适用，而 Wayformer 的计划已经签过，要改得走修订，并且排在首个 Wayformer 标签之前。若裁定记录里已有对“方向”的定义，以那里为准；我查了 Wayformer 计划的两稿与三份冻结件，没有查全部裁定记录。\n'
    '- 不选的方案：按点值符号判。原因见上。')
rep('- 真值访问：nuPlan 开发集与留出、WOMD 各照各自的登记，次数在 MTR 的计划里写。',
    '- 真值访问：nuPlan 开发集与留出、WOMD 各照各自的登记，次数在 MTR 的计划里写。\n'
    '- 账本体积（r8，脚本从前向次数算；按每个动作存各路前 30 帧 xy、单精度）：存 6 路时 nuPlan 开发集每颗种子约 3.4 GiB、WOMD 约 4.2 GiB [N37][N38]；存 64 路时约 36.7 GiB 与 45.1 GiB [N35][N36]。8.2 节概率加权 ADE 的决定用到 64 路。')
old89=t[t.index('1. 第 8 条竞争解释的模态身份定义（读 MTR 的 NMS 输出）。'):t.index('6. 整页送 GPT 一侧复审。')+len('6. 整页送 GPT 一侧复审。')]
rep(old89,
    '1. 负责人裁 8.6 节“方向”的读法，以及 8.2 节的并列规则与概率加权 ADE 的权重。\n'
    '2. 评估装批在甲、乙之间定（等吞吐，Wayformer 一并）；地图方案定（等先建那一批的三个数）。\n'
    '3. AutoBot 位置方向性检查：“有方向”判法的问询，然后是派发；结果先于 7b。\n'
    '4. 噪声对照在 MTR 上的前向次数。\n'
    '5. 删除与替换的写法、检查点两行（第 2 节表里仍是待定或待登记）。\n'
    '6. WOMD 上没有 θ 的先验。\n'
    '7. 整页送 GPT 一侧复审。')
rep('r6 第 1 至 7 节所引的各源文件（沿用 r6 的引用）。',
    'r6 第 1 至 7 节所引的各源文件（沿用 r6 的引用）。\n\n'
    'r8 另读了全文：交接与裁定记录及两份引用核对回执；r7；上一份交接 [M78] 的正文；台账自 11-28 08:19 起的各条；NMS 函数与 MTR 的出口函数、评估态前向的出口一段；AutoBot 策略阶段报告的摘要一节、θ 表与阳性对照一节。读了一部分：登记修订冻结件的 B3 末尾至 B5 开头；登记修订补充 01 含“模态”的各行；留出登记冻结件含“7b”“账本”的各行；Wayformer 计划 v0.2 的第 1 节与第 6 节、第二稿的范围段、1.1 节表与来源表；总交接主文件讲留出登记的一节；留出登记修订 r7 含“ledger”“7b”的各行。没读：打分代码；噪声对照的生产代码；AutoBot 的账本工具与换批检查的代码（写方向性检查的问询与派发之前要读）；最低可用性门的定义；偏离草稿 r2 与补充 01（沿用 r7 的引用）；全部裁定记录里对“方向”的检索；研究日志。')
N='''N01 | sha | T5\\cl685_design_r8_handoff\\HANDOFF_CL685_DESIGN_R8.md | 77db58e12f1a9615423d82ee3ae32b1bf7bf3f9eb53d5c5415d5bfa9828647e3
N02 | sha | T5\\cl684_design_r7_section8\\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r7.md | 06e6827c97d2f44100fe6650a7784ce4b6f111bc2d0934f303039e8aa7b9d356
N03 | sha | T5\\cl685_design_r8_handoff\\RULINGS_2026-11-28_0852_three_items.md | 4687102e3b50ed47927f1b3e7343501e53bae2f1b3a88455117811382b3243e7
N04 | sha | T5\\cl134_registration_amendment\\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
N05 | sha | T5\\cl134_registration_amendment\\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_01.md | 7f8aeb9bd1519902ea5d4b4f8ef50aab18bbf718db987b44a7fd5a20507448c5
N06 | sha | T5\\cl413_rulings_1635_freeze_heldout\\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
N07 | sha | T5\\cl231_policy_stage_real_run\\REPORT_CL231.md | acd8d4e5eb064f62def7ae2ebcb0c5dbb544f4bb7eb009e3ff684c859934447f
N08 | ruling | T5\\cl685_design_r8_handoff\\RULINGS_2026-11-28_0852_three_items.md | 9 | contains "我确认"
N09 | line | T5\\cl685_design_r8_handoff\\RULINGS_2026-11-28_0852_three_items.md | 16 | contains "换模态份额并列报 Top-1 终点位移"
N10 | line | T5\\cl649_three_model_tech_survey\\repos\\UniTraj\\unitraj\\models\\mtr\\MTR.py | 783 | contains "pred_scores = torch.softmax(pred_scores, dim=-1)"
N11 | line | T5\\cl649_three_model_tech_survey\\repos\\UniTraj\\unitraj\\models\\mtr\\motion_utils.py | 28 | contains "sorted_idxs = pred_scores.argsort(dim=-1, descending=True)"
N12 | line | T5\\cl649_three_model_tech_survey\\repos\\UniTraj\\unitraj\\models\\mtr\\motion_utils.py | 46 | contains "cur_idx = point_val.argmax(dim=-1)"
N13 | line | T5\\cl134_registration_amendment\\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 309 | contains "m_w(a) = 动作 a 下模态概率最高的模态编号"
N14 | line | T5\\cl134_registration_amendment\\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 313 | contains "H^same_w = max(0, 不切换的动作上的最大 D)"
N15 | line | T5\\cl134_registration_amendment\\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_01.md | 27 | contains "不重新归一化"
N16 | line | T5\\cl685_design_r8_handoff\\RULINGS_2026-11-28_0852_three_items.md | 15 | contains "Wayformer 的单样本前向吞吐与 MTR 的一并测"
N17 | line | T5\\cl685_design_r8_handoff\\RULINGS_2026-11-28_0852_three_items.md | 17 | contains "位置方向性检查排在 AutoBot 留出集揭示之前"
N18 | line | T5\\cl413_rulings_1635_freeze_heldout\\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "7b 获批前不读取、不列出"
N19 | line | T5\\cl413_rulings_1635_freeze_heldout\\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "7b 批准前不打开、不列、不构建任何留出输入"
N20 | line | T5\\cl413_rulings_1635_freeze_heldout\\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 298 | contains "无标签前向与账本"
N21 | line | T5\\cl413_rulings_1635_freeze_heldout\\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 185 | contains "其余安排在 7b 定"
N22 | sha | T5\\cl686_design_r8\\theta_bands_cl686.py | @@THETA_SHA@@
N23 | output | T5\\cl686_design_r8\\theta_bands_cl686_run2.txt | regex mean3 pt=-1\\.006 band=\\[-2\\.188,\\+0\\.176\\] half=1\\.182 .*half_over_DELTA=0\\.37 | exactly 1
N24 | output | T5\\cl686_design_r8\\theta_bands_cl686_run2.txt | regex mean3 pt=-0\\.669 band=\\[-1\\.842,\\+0\\.505\\] half=1\\.173 .*half_over_DELTA=0\\.37 | exactly 1
N25 | output | T5\\cl686_design_r8\\theta_bands_cl686_run2.txt | regex mean3 pt=-0\\.168 band=\\[-0\\.900,\\+0\\.565\\] half=0\\.732 .*half_over_DELTA=0\\.23 | exactly 1
N26 | output | T5\\cl686_design_r8\\theta_bands_cl686_run2.txt | regex mean3 pt=-0\\.168 band=\\[-1\\.027,\\+0\\.690\\] half=0\\.858 .*half_over_DELTA=0\\.27 | exactly 1
N27 | output | T5\\cl686_design_r8\\theta_bands_cl686_run2.txt | regex sys3 +pt=\\+0\\.310 | exactly 1
N28 | output | T5\\cl686_design_r8\\theta_bands_cl686_run2.txt | regex sys2 +pt=\\+0\\.055 | exactly 1
N29 | sha | T5\\cl687_outcome_probabilities_r2\\OUTCOME_PROBABILITIES_CL687_r2.md | 47173929b45236552a336df52df2333dc912a621e9c8c8f48d5c004b51ddb854
N30 | line | T5\\cl192_wayformer_plan\\WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md | 80 | contains "复现的读法只描述方向与相对 0、Δ_WF 的位置，不设新的门槛"
N31 | line | T5\\cl231_policy_stage_real_run\\REPORT_CL231.md | 954 | contains "带上端对 0"
N32 | line | T5\\cl231_policy_stage_real_run\\REPORT_CL231.md | 111 | contains "status `fail`"
N33 | output | T5\\cl686_design_r8\\theta_bands_cl686_run2.txt | regex PER_SYSTEM_HALF min=0\\.165 max=2\\.638 max_over_DELTA=0\\.83 n=12 | exactly 1
N34 | line | T5\\cl443_wayformer_plan_v0_3\\out\\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 308 | contains "取首个最高，保留原序"
N35 | output | T5\\cl686_design_r8\\ledger_volume_cl686_run1.txt | regex NUPLAN_DEV actions=2563170 queries=64 bytes=39370291200 GiB=36\\.7 | exactly 1
N36 | output | T5\\cl686_design_r8\\ledger_volume_cl686_run1.txt | regex WOMD actions=3150786 queries=64 bytes=48396072960 GiB=45\\.1 | exactly 1
N37 | output | T5\\cl686_design_r8\\ledger_volume_cl686_run1.txt | regex NUPLAN_DEV actions=2563170 queries=6 bytes=3690964800 GiB=3\\.4 | exactly 1
N38 | output | T5\\cl686_design_r8\\ledger_volume_cl686_run1.txt | regex WOMD actions=3150786 queries=6 bytes=4537131840 GiB=4\\.2 | exactly 1
'''
N=N.replace('@@THETA_SHA@@',hashlib.sha256(open('theta_bands_cl686.py','rb').read()).hexdigest())
assert t.endswith('\n```\n')
t=t[:-4]+N+'```\n'
out='DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r8.md'
open(out,'w',encoding='utf-8',newline='\n').write(t)
print(out,hashlib.sha256(t.encode('utf-8')).hexdigest(),len(t.split('\n')))
