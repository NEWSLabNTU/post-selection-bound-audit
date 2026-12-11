from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/pdf/weekly_selection_diagnostic_report.pdf'
OUT.parent.mkdir(parents=True,exist_ok=True)
pdfmetrics.registerFont(TTFont('MSYH',r'C:\Windows\Fonts\msyh.ttc'))
pdfmetrics.registerFont(TTFont('MSYHB',r'C:\Windows\Fonts\msyhbd.ttc'))
NAVY=colors.HexColor('#173F5F'); BLUE=colors.HexColor('#20639B'); PALE=colors.HexColor('#EAF2F8'); INK=colors.HexColor('#243746'); MUTED=colors.HexColor('#5B6B78')
ss=getSampleStyleSheet()
ss.add(ParagraphStyle(name='T',fontName='MSYHB',fontSize=20,leading=27,textColor=NAVY,alignment=TA_CENTER,spaceAfter=12))
ss.add(ParagraphStyle(name='S',fontName='MSYH',fontSize=10,leading=15,textColor=MUTED,alignment=TA_CENTER,spaceAfter=18))
ss.add(ParagraphStyle(name='H1',fontName='MSYHB',fontSize=14,leading=21,textColor=NAVY,spaceBefore=8,spaceAfter=8))
ss.add(ParagraphStyle(name='H2',fontName='MSYHB',fontSize=11.5,leading=17,textColor=BLUE,spaceBefore=6,spaceAfter=5))
ss.add(ParagraphStyle(name='B',fontName='MSYH',fontSize=9.0,leading=13.8,textColor=INK,spaceAfter=5,wordWrap='CJK'))
ss.add(ParagraphStyle(name='SM',fontName='MSYH',fontSize=7.5,leading=10.2,textColor=MUTED,wordWrap='CJK'))
ss.add(ParagraphStyle(name='FX',fontName='MSYHB',fontSize=10.5,leading=16,textColor=NAVY,alignment=TA_CENTER,spaceBefore=0,spaceAfter=0))
def P(x,s='B'):
    if s == 'F':
        return F(x)
    return Paragraph(x,ss[s])
def H(x,n=1): return P(x,'H1' if n==1 else 'H2')
def F(x):
    # Apply the few multi-character operators first; the remaining symbols are
    # then converted to compact HTML subscripts/superscripts understood by
    # ReportLab's Paragraph parser.
    for a,b in [
        ('R_B^random(s)','R<sub>B</sub><super>random</super>(s)'),
        ('max_{b=1,...,B}','max<sub>b=1,...,B</sub>'),
        ('D_s(S_b)','D<sub>s</sub>(S<sub>b</sub>)'),
        ('max_(o in S_0, i in A_s \\ S_0)','max<sub>(o in S0, i in As \\ S0)</sub>'),
        ('max_(S in N_r(S_0))','max<sub>(S in Nr(S0))</sub>'),
        ('max_pi','max<sub>π</sub>'),
        ('J_s(S_0; pi_0)','J<sub>s</sub>(S<sub>0</sub>; π<sub>0</sub>)'),
        ('J_s(S_0; pi)','J<sub>s</sub>(S<sub>0</sub>; π)'),
        ('X_s^i','X<sub>s</sub><super>i</super>'),
        ('D_s(:,i)','D<sub>s</sub>(:,i)'),
        ('beta^T','β<super>T</super>'),
    ]:
        x=x.replace(a,b)
    for a,b in [
        ('J_s','J<sub>s</sub>'),('S_0','S<sub>0</sub>'),('D_s','D<sub>s</sub>'),
        ('G_1','G<sub>1</sub>'),('G_2','G<sub>2</sub>'),('G_r','G<sub>r</sub>'),
        ('A_s','A<sub>s</sub>'),('N_s','N<sub>s</sub>'),('N_r','N<sub>r</sub>'),
        ('X_s','X<sub>s</sub>'),('X_i','X<sub>i</sub>'),('H_0','H<sub>0</sub>'),
        ('O_s','O<sub>s</sub>'),('R_B','R<sub>B</sub>'),('B_oracle','B<sub>oracle</sub>'),
        ('B_random','B<sub>random</sub>'),('Delta_s','Delta<sub>s</sub>'),
        ('S_hat','S<sub>hat</sub>'),('pi_phi','π<sub>φ</sub>'),('alpha_s','α<sub>s</sub>'),
        ('gamma_o','γ<sub>o</sub>'),('rank_i','rank<sub>i</sub>'),
        ('epsilon_s,o,i','ε<sub>s,o,i</sub>'),('rho','ρ')
    ]:
        x=x.replace(a,b)
    t=Table([[P(x,'FX')]],colWidths=[174*mm],hAlign='CENTER')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#F2F7FA')),('BOX',(0,0),(-1,-1),.7,colors.HexColor('#8FAFC2')),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
    return t
def T(data,widths):
    t=Table([[P(str(x),'SM') for x in row] for row in data],colWidths=widths,repeatRows=1,hAlign='LEFT')
    cmd=[('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),.35,colors.HexColor('#B8C7D1')),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('BACKGROUND',(0,0),(-1,0),NAVY),('TEXTCOLOR',(0,0),(-1,0),colors.white)]
    for r in range(1,len(data)):
        if r%2==0: cmd.append(('BACKGROUND',(0,r),(-1,r),PALE))
    t.setStyle(TableStyle(cmd)); return t
def foot(c,d):
    c.saveState(); c.setStrokeColor(colors.HexColor('#B8C7D1')); c.line(18*mm,14*mm,192*mm,14*mm); c.setFont('MSYH',7.5); c.setFillColor(MUTED); c.drawString(18*mm,9*mm,'SkillFormer 固定预算选择诊断 | 周工作整理'); c.drawRightString(192*mm,9*mm,str(d.page)); c.restoreState()
S=[]
S += [Spacer(1,18*mm),P('SkillFormer 固定预算选择诊断','T'),P('本周实验设计、结果与证据边界整理报告','S'),P('报告范围：新的 Fixed-Budget Oracle Selection-Headroom Diagnostic 设计、已完成的 Level 1 - Level 3E 实验、数据划分核查，以及本周文献检索结果。文中只记录实验设计、公式、数据和结论，不包含代码与运行步骤。'),Spacer(1,4*mm),T([['项目','当前设定'],['模型','冻结的 SkillFormer version 3 checkpoint；VAE 同步冻结'],['输入预算','固定 K = 18 个邻车，连同 ego 共 19 个 agent'],['候选池','原 pipeline 非 Top-K 过滤后、满足历史有效性规则的 pre-TopK eligible pool'],['预测目标','单条 ego-local 轨迹；主要目标为 ADE，辅以 FDE 和 miss'],['诊断数据','nuPlan-mini；265 个已提取场景，主结论限定在该 checkpoint 与数据范围内']],[36*mm,134*mm]),PageBreak()]
S += [H('1. 新版诊断实验的目标与基本假设'),P('旧设计试图预先定义 critical agent，再观察其影响。新版设计改为直接测量：在输入 agent 数量、模型参数、排序规则和计算预算都固定时，历史距离 Top-K 是否错过了当前模型更喜欢的 agent composition。'),P('设场景 s 的 eligible pool 为 A_s，原始距离选择为 S_0，且 |S_0| = K。实验检验是否存在合法子集 S，使：'),F('J_s(S) < J_s(S_0),   |S| = K。'),P('其中 J_s(S) 是固定预测目标上的误差。该假设只表示 model-conditioned selection headroom，不等价于模型无关的真实 agent importance，也不是所有 K-agent 子集中的理论全局上限。'),H('2. 固定约束、变量与收益定义'),T([['符号','含义'],['A_s','场景 s 中经过原始 preprocessing、尚未执行最终 Top-K 的全部合法候选 agent'],['S_0','按历史空间距离得到的 baseline Top-K subset'],['S','任意满足 |S| = K 的替代 subset'],['J_s(S)','subset S 下的 prediction objective，主分析使用 ADE'],['D_s(o,i)','把 baseline 内 agent o 换成 baseline 外 agent i 后的收益'],['G_1(s)','完整 1-swap 邻域内的最大收益'],['G_2(s)','允许两次替换时的最大收益'],['P_beneficial','收益高于预设数值阈值的合法 replacement 比例']],[30*mm,140*mm]),P('1-swap 收益定义为：'),F('D_s(o,i) = J_s(S_0) - J_s(S_0 - {o} + {i}).'),P('因此 D_s(o,i) > 0 表示替换后 ADE 下降。Level 1 的完整矩阵包含 K(N_s - K) 个元素；其 oracle headroom 为：'),F('G_1(s) = max_(o in S_0, i in A_s \\ S_0) D_s(o,i).'),P('对 r-swap，候选 subset 从 outside pool 中选 r 个 agent，并从 baseline 中换出 r 个 agent。Level 2 记录：'),F('G_r(s) = J_s(S_0) - min_(S in N_r(S_0)) J_s(S).'),P('所有替换后的 agent membership 都重新按原始 distance ordering 输入；padding、mask、tie-breaking 和 indexing 不变。'),PageBreak()]
S += [H('3. 已完成实验一：候选池、baseline 与 Level 1 exact r=1'),P('候选池提取首先解决了旧设计中“Top-K 之前到底有哪些 agent”的定义问题。完整校验后得到 265 个场景，其中 221 个场景满足 N > K、可进行替换；41 个场景 N < K，3 个场景 N = K。221 个可替换场景共枚举 107,478 个合法 1-swap。'),T([['统计量','Baseline distance Top-K','Full r=1 oracle','差值/解释'],['平均 ADE (m)','0.271582','0.180469','下降 0.091113 m；相对下降 33.55%'],['平均 FDE (m)','0.770802','0.504432','下降 0.266371 m；相对下降 34.56%'],['miss rate','7.69% (17/221)','5.43% (12/221)','减少 5 个场景'],['场景 ADE 改善','-','220/221','1 个场景在数值容差内不变'],['中位 G1','-','0.054849 m','改善并非只由均值造成'],['最大 G1','-','0.808649 m','存在高收益长尾场景']],[42*mm,38*mm,38*mm,52*mm]),P('在 1-swap 矩阵中，超过 0、0.005、0.01、0.02 m 实用阈值的场景分别为 220、220、219、217。按所有合法 swap 加权，收益超过 0.02 m 的 replacement 占 39.48%。候选池规模为 60+ 的 47 个场景平均 G1 为 0.147635 m，20 - 40、40 - 60 两组分别为 0.074122 m 和 0.079866 m。'),P('数据含义：固定预算下，原始 distance Top-K 的确留下了大量当前模型可利用的事后改善空间。它证明了 selection composition 会影响 frozen SkillFormer 的预测；但 G1 是在看到真实未来后从大量候选中取最大值，不能直接解释为部署时可获得的收益。'),H('4. Level 1 的辅助校验与结构化输出'),P('每个场景都保存完整 gain matrix D_s(o,i)，并计算 outside-agent 的均值、中位数、最大条件收益和 beneficial ratio。ordering sanity check 固定相同 agent membership、只改变 token permutation：baseline 最大绝对差为 4.47e-6 m，exact r=1 最大绝对差为 3.84e-6 m，且 0 个场景的 ordering delta 达到 G1。'),P('数据含义：在当前实现和数值容差下，主要结果不是由同一组 agent 的 token 顺序变化造成的；membership effect 是主导因素。'),PageBreak()]
S += [H('5. 已完成实验二：Level 2 exact r=2 与候选 cutoff sensitivity'),P('对 N > K 的 217 个场景，完成 r=2 的 full eligible pool 分析，共 5,146,155 个理论双替换 subset。所有场景均完成完整性校验，baseline 重放、pool hash、subset 数量和结果来源均核对通过。'),T([['统计量','Baseline J0','r=1 full','r=2 rank<=40','r=2 full'],['平均 ADE (m)','0.272252','0.180593','0.152937','0.147394'],['相对 baseline 下降','-','33.66%','43.83%','45.86%'],['相对 r=1 的额外下降','-','-','15.28%','18.38%'],['平均 FDE (m)','0.768735','0.502809','0.425701','-'],['miss 场景数','17','12','8','-']],[44*mm,32*mm,32*mm,32*mm,32*mm]),P('相对于 full r=1，r=2 full 在 200 个场景更好、13 个更差、4 个持平。r=2 的额外收益均值为 0.033199 m，中位数为 0.015059 m；这说明 agent effects 具有组合依赖，但不能仅凭 G2 - G1 宣称已证明因果 synergy。'),H('6. Rank cutoff sensitivity'),T([['子集','场景数','平均 J2 (m)','相对 full 的信息损失'],['rank <= 40','217','0.152937','相对 full 多 0.005543 m'],['rank <= 60','217','0.148071','相对 full 多 0.000677 m'],['full eligible','217','0.147394','参考值']],[38*mm,25*mm,35*mm,72*mm]),P('在 N > 40 的 106 个场景中，full 相对 rank <= 40 的平均 ADE 进一步下降 7.72%；其中 65 个场景有超过 1e-6 m 的差异。rank <= 60 到 full 的平均下降仅 0.457%，但仍有 21 个场景出现超过 1e-6 m 的差异。'),P('数据含义：rank <= 40 不能被当作 Level 2 的精确边界；它是计算近似。full r=2 结果更适合作为这批场景的主要 Level 2 参考。'),PageBreak()]
S += [H('7. 已完成实验三：历史信息选择可行性检验（Level 3E）'),P('Level 3E 问：仅使用部署时可获得的历史信息，是否能提前选择具有正实际收益的 1-swap。监督标签来自已保存的 D_s(o,i)，但留出场景的动作选择只使用历史特征。按完整驾驶记录分组，221 个场景分为 5 折，40 个 recording group 不跨折。'),P('选择策略为：对所有合法动作预测收益，选择预测值最高的动作；若最高预测收益低于阈值 tau，则保留 baseline。实际收益定义为：'),P('Delta_s = J_s(S_0) - J_s(S_hat),   S_hat = pi_phi(X_s^history).','F'),T([['方法','平均 ADE (m)','相对 Top-K 平均收益 (m)','平均相对改善','改善/恶化/保留'],['distance Top-K','0.271582','0','0%','-'],['均匀随机替换期望','0.273298','-0.001716','-0.63%','-'],['历史线性探针','0.266675','0.004907','1.81%','128 / 88 / 5'],['固定容量非线性探针','0.266903','0.004678','1.72%','127 / 94 / 0'],['full r=1 oracle','0.180469','0.091113','33.55%','220 / 0 / 1']],[39*mm,30*mm,37*mm,28*mm,36*mm]),P('线性探针相对 baseline 的描述性 95% cluster bootstrap 区间为 [-0.005016, 0.013005] m；非线性探针为 [-0.001043, 0.009987] m。非线性相对随机替换的区间为 [0.001535, 0.010861] m，但相对线性探针为 [-0.007625, 0.007774] m。五折非线性平均收益分别为 0.009783、0.004426、0.005022、-0.002778、0.006824 m。'),P('数据含义：历史特征中存在弱的、探索性正向结构，且两种探针总体优于均匀随机替换；但是相对于原始 distance Top-K 的稳定优势尚未被证明，区间跨越零，且非线性扩展没有改善线性探针。该结果不能否定所有可能的 selector，只能说明当前两种受限探针不足以把 oracle headroom 稳定转化为部署收益。'),PageBreak()]
S += [H('8. 数据划分与证据边界'),T([['核查对象','已核实结果','解释'],['旧诊断总体','265 场景，42 个 recording，64 个 DB 片段','适合开发与探索；不能自动视为全新测试集'],['Level 3E','221 个可替换场景，40 个 recording group，5 折按 recording 分组','避免同一 recording 的场景跨折'],['训练缓存审计','发现 train/val 缓存 token 与轨迹存在重叠线索','不能据此断言 version 3 已泄漏，但历史 provenance 未完全恢复'],['未观察候选 recording','9 个候选 recording 被列出','尚未认证为干净测试集，不能直接作为独立泛化证据'],['模型范围','冻结的单一 SkillFormer checkpoint','结论限定于该模型、VAE、数据处理和评价目标']],[34*mm,55*mm,81*mm]),P('因此，本周结果最稳妥的表述是“在 nuPlan-mini 上，对冻结 SkillFormer 的固定预算组成敏感性诊断”，而不是“已经证明所有轨迹预测模型都需要 selector”。'),H('9. 未完成项目的状态'),T([['项目','本周状态'],['pre-TopK pool 与 baseline 复现','完成，并通过 shape、token、hash 和重复 baseline 校验'],['full-scene exact r=1','完成，221 个可替换场景，107,478 swaps'],['r=2 exact/full 与 cutoff sensitivity','完成，217 个场景，5,146,155 个 full r=2 subsets'],['ordering sanity','完成；结果差异处于 10^-6 m 量级'],['structural permutation、rank-controlled physical analysis','未形成可报告的完整统计结果'],['r>=3 beam search','未完成'],['Level 4 legacy diagnosis convergence','未形成独立、可确认的最终主结果']],[58*mm,112*mm]),PageBreak()]
S += [H('10. 本周诊断实验的综合结论'),P('第一，固定预算下的事后 model-conditioned headroom 确实存在。Level 1 在 221 个可替换场景中，full r=1 oracle 将平均 ADE 从 0.271582 m 降到 0.180469 m；Level 2 full r=2 进一步降到 0.147394 m。这是本周最确定的现象。'),P('第二，headroom 具有组合结构。r=2 相对于 r=1 继续产生平均 0.033199 m 的收益，且 rank cutoff 会明显影响大候选池场景的结果。这说明单 agent 的独立重要性不足以完整描述当前模型的输入组成效应。'),P('第三，oracle 结果尚未转化为稳定的历史可用性证据。线性和固定容量非线性历史探针分别取得 1.81% 和 1.72% 的平均改善，但置信区间跨零，且非线性没有优于线性。当前不能把大幅 oracle gain 直接等同于可部署 selector gain。'),P('第四，顺序不是当前主要解释。ordering sanity 的数值差异约为 10^-6 m，而 G1 的平均量级为 10^-2 到 10^-1 m。'),P('第五，结论仍受单模型、nuPlan-mini、checkpoint provenance 和测试独立性限制。已有结果足以构成严谨的诊断基线，但不足以支持跨模型、跨数据集或通用 selector 的强结论。'),H('11. 文献检索记录'),T([['文献','主要问题/贡献','与本周工作的关系'],['What Truly Matters in Trajectory Prediction - NeurIPS 2023','固定数据集 ADE/FDE 与下游交互驾驶之间存在 dynamics gap；强调任务驱动评价。','分析型论文需要改变评价或理解的问题，单纯增加诊断数量不足以构成贡献。'],['You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction - ICLR 2022','用 Shapley attribution 分析自身历史与邻居信息贡献。','“测量邻居是否重要”已有先例，需要明确差异。'],['CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships - 2022','用 causal/non-causal agent 删除干预研究邻居敏感性。','删除邻居、数量控制和鲁棒性干预并非空白。'],['Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving - 2024','从历史窗口学习 inter-agent graph，并用 causal attention gating 抑制非因果信息。','与历史信息识别重要邻居并门控的想法接近。'],['CaDeT: a Causal Disentanglement Approach for Robust Trajectory Prediction - CVPR 2024','分离因果与变化潜在表示，并进行干预以改善鲁棒性。','仅提出因果/稳健 selector 不足以保证新颖性。'],['Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction - 2026 preprint','跨模型、数据集和训练运行分析有益与有害 agent、归因不稳定性，并提出 Conditional Information Bottleneck。','与本周诊断最接近；有害 agent加多模型验证不能单独作为新颖性依据。'],['Interpretable Self-Aware Neural Networks for Robust Trajectory Prediction - CoRL','在低维可解释 latent space 中估计 epistemic uncertainty，区分行为、道路和社会上下文。','SkillFormer latent 机制方向已有相关基础，不能仅以 VAE 或 latent 作为创新。']],[47*mm,63*mm,60*mm])]
S += [PageBreak(), H('12. 新版诊断设计中其余层级的目标与公式'), P('这些层级属于统一设计的一部分；本周已明确协议，但只有 ordering sanity 完成了可报告的数值校验。未完成层级不被写成已完成结果。'), H('Level 3A：matched random control',2), P('r=1 使用完整 1-swap 矩阵的均匀随机参考；r>=2 在相同评价预算 B 下，比较 oracle/beam 搜索与 B 个随机 subset 的 best-of-B 结果。其目的是区分“搜索到最优组合”与“任意换 agent 都会波动”。'), F('R_B^random(s) = max_{b=1,...,B} D_s(S_b),   B_oracle = B_random.'), H('Level 3B：ordering sanity check',2), P('固定相同 agent membership，只对输入 token permutation 做置换，测量输出目标的最大差异。正式 oracle 仍使用唯一 deterministic distance ordering。'), F('O_s = max_pi |J_s(S_0; pi) - J_s(S_0; pi_0)|.'), H('Level 3C：structural column-level permutation test',2), P('以 scene 内完整 outside-agent column 为置换单位，保持同一 outside agent 对所有换出对象的 K 个收益关系不变，检验 outside-agent identity 与物理特征是否携带超出场景结构的 gain 关联。'), F('H_0: (X_s^i, D_s(:,i)) 的配对关系在 scene 内可交换。'), H('Level 3D：rank-controlled physical-feature analysis',2), P('在 scene 和被换出 agent 的固定效应下控制 outside-agent distance rank，分别检验历史特征与 future interaction-related physical features 对 D_s(o,i) 的解释。该分析用于解释结构来源，不把 future features 当作部署时可用输入。'), F('D_s(o,i) = alpha_s + gamma_o + f(rank_i) + beta^T X_i + epsilon_s,o,i.'), H('Level 4：legacy diagnosis convergent analysis',2), P('把旧版 heuristic critical-agent 结果作为 scene-level descriptive variable，与 performance tier、candidate-pool size 和新 headroom 做交叉分析。旧 heuristic 不作为新实验的 ground truth。'), F('rho = Corr(G_1(s), legacy_score(s)).'), P('本周状态：Level 3A 的 r>=2 matched random、Level 3C、Level 3D 和 Level 4 尚未形成可报告的完整主结果；Level 3B 已完成且其数值结果见第 4 节。'), Spacer(1,5*mm), P('报告结尾。','SM')]
doc=SimpleDocTemplate(str(OUT),pagesize=A4,rightMargin=15*mm,leftMargin=15*mm,topMargin=13*mm,bottomMargin=18*mm,title='SkillFormer 固定预算选择诊断 - 本周工作整理')
doc.build(S,onFirstPage=foot,onLaterPages=foot)
print(OUT)

