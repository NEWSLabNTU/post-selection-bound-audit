# Builds design page r9 from r8 by exact replacements; everything else stays byte-identical.
import hashlib
src='../cl686_design_r8/DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r8.md'
raw=open(src,'rb').read()
assert hashlib.sha256(raw).hexdigest()=='610f71556b4cec93a4471e2b6eab6ab6dddade9bd726d3c493aa291402f68460'
t=raw.decode('utf-8')
def rep(old,new):
    global t
    assert t.count(old)==1,(t.count(old),old[:40])
    t=t.replace(old,new)
def line_starting(prefix):
    ls=[l for l in t.split('\n') if l.startswith(prefix)]
    assert len(ls)==1,(len(ls),prefix)
    return ls[0]
def between(a,b):
    i=t.index(a); j=t.index(b,i)
    assert t.count(a)==1
    return t[i:j]

rep('# 第三模型设计页草稿 · MTR 部分 r8（并入 11-28 08:52 的三条裁定；模态身份对上登记原文；带半宽先验；结果表里“方向”的读法）',
    '# 第三模型设计页草稿 · MTR 部分 r9（并入 11-28 10:51 对跨模型 θ 读法的裁定；第 1 节的句子改弱；结果表按裁定的五格重写）')
rep(line_starting('写于 2026-11-28 09:05，审查方'),
    '写于 {{NOW}}，审查方（写出 r8 的审查会话）。收件：负责人与主审查会话。本文件取代 r8 稿 [R01]。相对 r8 的改动：第 1 节服务的句子；8.1 节一句；8.6 节的结果表与读法一段按负责人 11-28 10:51 的裁定 [R02] 重写；8.9 节与第 9 节更新。r8 第 8.6 节里我提出的读法（含把“一方的带整条在 0 之下、另一方含 0”归进方向相反）作废。其余文字与 r8 逐字相同，由本目录的生成脚本从 r8 逐处替换得到。输入：r8、裁定记录 [R02]、两份把关记录 [R03][R04]、Wayformer 计划修订 02 的草稿 [R05]。写入目标：本目录。下游：修订 02 送 GPT 一侧复审、负责人对确切字节签字并推时间戳；本页其余欠项见 8.9 节。可能的花费：无。本页须在 AutoBot 留出集揭示之前锁定。')
rep('“固定预算下事后挑选对象的收益空间不可靠，以及其背后的机制，在五个模型上成立，其中两个模型的代码不来自 UniTraj。”[M06] MTR 在这句话里是',
    '原句是“固定预算下事后挑选对象的收益空间不可靠，以及其背后的机制，在五个模型上成立，其中两个模型的代码不来自 UniTraj。”[M06]。这句话出自旧主审查会话 11-27 的派发，不是负责人的话，也不是登记句；登记的同向一行写明不写“得到验证”“普遍成立”[R06]。负责人 11-28 10:51 裁定改弱、不出现“成立”[R14]。改后的句子（审查方的措辞，待负责人确认）：“固定预算下事后挑选对象的收益空间不可靠这一结果及其机制读数，由 AutoBot 承担确认；在另外四个模型上按登记的读法逐项并列报告，其中两个模型的代码不来自 UniTraj。” MTR 在这句话里是')
rep('能写的最强的一句是登记读法里的“在又一个架构上观测到同方向的结果”，nuPlan 与 WOMD 各判一次。',
    '第一轮（开发集）θ 的跨模型读法按 8.6 节裁定的规则；在 nuPlan 开发集上，登记的“在又一个架构上观测到同方向的结果”这句话写不出来，能写的是并列的位置句（原因见 8.6 节）。跨模型的支撑因此主要落在描述量、噪声对照与留出集的读数上，这一句是推断。nuPlan 与 WOMD 各判一次。')
old_table=between('| 区间 | 论文可以写的话 | 下一步 | 我的概率 |','四个区间对应四句不同的话。')
rep(old_table,
    '第一轮、开发集对开发集，逐个 θ 判，不设四个 θ 合起来的裁决 [R08]。每个模型按登记的名义带对 0 分三态（带在 0 之下、含 0、在 0 之上），对各自的 Δ 也按带分三态；格子与逐字的句子在修订 02 的草稿第 3 节 [R05]，这里只列格子。\n\n'
    '| 格 | 条件 | 论文写什么 | 下一步 | 我的概率 |\n|---|---|---|---|---|\n'
    '| 门失败 | 最低可用性门不过 | 报告失败；该检查点不作收益空间的科学解读 [M72] | 查配置，重训另行登记 | 见概率文件 r3 [R09] |\n'
    '| 1 | 至少一方的带含 0 | 不写方向句；写位置句，附各自阳性对照是否通过 | 并列进五模型表 | 同上 |\n'
    '| 2 | 两方同侧，对 Δ 的状态相同且都不含 Δ | 登记的同向一行 | 同上 | 同上 |\n'
    '| 3 | 两方同侧，对 Δ 一个在下一个在上 | 登记的并列一行，写明大小不同 | 同上 | 同上 |\n'
    '| 4 | 两方同侧，至少一方的带含 Δ | 不写大小的比较 | 同上 | 同上 |\n'
    '| 5 | 两方的带分在 0 的两侧 | 登记的方向相反一行，点名这个 θ | 先看 8.2 节各条在该模型上的读数 | 同上 |\n\n'
    '另有一句正文点名句：某个模型 θ1 的带整条在 0 之上时，不论落在哪一格，正文照实写出 [R07]。\n\n')
rep('四个区间对应四句不同的话。','')
old_para=between('**“同向”与“方向相反”怎么判，读法里没有写（r8 发现；我的决定，待负责人裁）。**','### 8.7 最强构造')
rep(old_para,
    '**读法的来历（r9）。** 登记读法没有定义“同向”“方向相反”。问询两方与一轮反驳之后的提案见把关记录 [R03][R04]；负责人 11-28 10:51 裁定同意，并改两处：对 Δ 的位置也用带判；第 1 格与新多出的第 4 格的句子逐字写定，含带阳性对照说明的位置句与 θ1 的点名句 [R07]。他另裁：修订要点明改的是登记里“不设新的门槛”那一句；Wayformer 的开发集打分等修订登记完再做 [R10][R11]。\n\n'
    '- 事先看清的后果：AutoBot 开发集四个 θ 的三系统平均带都含 0（8.5 节），所以 nuPlan 开发集上任何模型与它比都落在第 1 格。五格里第 2 至 5 格在 nuPlan 开发集上到不了；它们对 WOMD 与以后的比较才起作用。这一轮 θ 的跨模型比较分量很轻。\n'
    '- 字面的点值符号分类在每次比较旁印出；按重算，一个与 AutoBot 均值相同的模型在四个 θ 里至少一个反号的概率约一半 [R12]，这是不用纯符号读法的理由。\n'
    '- 名义带固定了三颗种子，对训练随机性偏窄；θ1 三颗种子之间折成平均的标准误约 0.67 mm，大于车日重抽的 0.42 mm [R13]，只有两个自由度。修订的披露段照实写。\n'
    '- MTR 的计划照抄同一条规则，在第一个 MTR 标签之前冻结。\n\n')
old89=between('1. 负责人裁 8.6 节“方向”的读法，以及 8.2 节的并列规则与概率加权 ADE 的权重。','2. 评估装批在甲、乙之间定')
rep(old89,'1. Wayformer 计划修订 02：送 GPT 一侧复审，负责人对确切字节签字，推时间戳；之前不做 Wayformer 的开发集打分。负责人确认第 1 节改后的句子。8.2 节的并列规则与概率加权 ADE 的权重仍待负责人裁。\n')
rep('没读：打分代码；噪声对照的生产代码；AutoBot 的账本工具与换批检查的代码（写方向性检查的问询与派发之前要读）；最低可用性门的定义；偏离草稿 r2 与补充 01（沿用 r7 的引用）；全部裁定记录里对“方向”的检索；研究日志。',
    '没读：打分代码；噪声对照的生产代码；AutoBot 的账本工具与换批检查的代码（写方向性检查的问询与派发之前要读）；最低可用性门的定义；偏离草稿 r2 与补充 01（沿用 r7 的引用）；研究日志。\n\n'
    'r9 另读了全文：裁定记录与回执；台账自 11-28 10:19 起的各条（两个会话对提案的意见）；问询的两份答复、Codex 的补充答复与对反驳的回复；Wayformer 计划修订 01；计划第二稿读法一节各行与带的一段。197 份裁定记录检索“同向”“方向相反”无命中。没读：阳性对照的登记原文（策略阶段登记所引各行）；Wayformer 训练线近期的派发里有没有会自动开始开发集打分的步骤。')
N='''R01 | sha | T5\\cl686_design_r8\\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r8.md | 610f71556b4cec93a4471e2b6eab6ab6dddade9bd726d3c493aa291402f68460
R02 | sha | T5\\cl692_rulings_direction_reading\\RULINGS_2026-11-28_1051_direction_reading.md | 04cdb06e96026fb6424541e8decca83586b084dc12c2ad7e00a13f45b0ad0253
R03 | sha | T5\\cl691_direction_reading_answers_gate\\GATE_CL691_DIRECTION_ANSWERS.md | 7dce44d27ae3909ea23cc5a41ec0a757a1c6c74acb34b7d47caa4d883ece1aec
R04 | sha | T5\\cl691_direction_reading_answers_gate\\GATE_CL691_CODEX_REPLY.md | f041b2f30db59a9b7c624710621b933a476a090d59d010147351e4ed5bb134aa
R05 | sha | T5\\cl693_wayformer_amendment_02_draft\\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r2.md | 431babeae31d0da7730d8cb8b27055ec7973c34177f367f7c690c16278194c84
R06 | line | T5\\cl192_wayformer_plan\\WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md | 84 | contains "普遍成立"
R07 | ruling | T5\\cl692_rulings_direction_reading\\RULINGS_2026-11-28_1051_direction_reading.md | 9 | contains "规则同意，按这份意见改两处：Δ 的位置也用带判"
R08 | line | T5\\cl691_direction_reading_answers_gate\\GATE_CL691_CODEX_REPLY.md | 31 | contains "不设四个 θ 合起来的裁决"
R09 | sha | T5\\cl694_outcome_probabilities_r3\\OUTCOME_PROBABILITIES_CL694_r3.md | 89e8e0e9c574e5034c4aca11fcc4e1936d36d54adbcfde3cf426d93004652ad4
R10 | ruling | T5\\cl692_rulings_direction_reading\\RULINGS_2026-11-28_1051_direction_reading.md | 10 | contains "修订点明改的是登记里"
R11 | ruling | T5\\cl692_rulings_direction_reading\\RULINGS_2026-11-28_1051_direction_reading.md | 12 | contains "Wayformer 的开发集打分等修订登记完再做"
R12 | output | T5\\cl691_direction_reading_answers_gate\\sign_probs_cl691_run1.txt | regex AT_LEAST_ONE_OPPOSITE conditional=0\\.521 predictive=0\\.643 | exactly 1
R13 | output | T5\\cl691_direction_reading_answers_gate\\sign_probs_cl691_run1.txt | regex THETA1 between_seed_sd=1\\.165 se_of_three_seed_mean=0\\.673 | exactly 1
R14 | ruling | T5\\cl692_rulings_direction_reading\\RULINGS_2026-11-28_1051_direction_reading.md | 11 | contains "不出现"
'''
assert t.endswith('\n```\n')
t=t[:-4]+N+'```\n'
out='DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md'
open(out,'w',encoding='utf-8',newline='\n').write(t)
print(out,hashlib.sha256(t.encode('utf-8')).hexdigest())
