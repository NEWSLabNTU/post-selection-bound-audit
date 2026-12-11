# Supplemental pages, executed in the existing report builder environment.
n20=load('work/new_log_seed_received_v1/new_log_seed_workspace_v1/tables/summary.json')
s03=load('outputs/val_r2_seed03_analysis_20261004/received/val_r2_seed20261003_early_v1/tables/summary.json')
a03=load('outputs/val_r2_seed03_analysis_20261004/verified_analysis.json')
assert n20['scenes']==20 and n20['parents']==20 and n20['swaps_per_model']==6246
assert s03['r2_eligible_scenes']==96 and s03['exact_r2_calls']==4620141
source20='new_log_seed_confirmation_results_v1；60矩阵、18,738动作及六方向结果已重算。'
source03='val_r2_seed20261003_early_v1；原summary、逐景矩阵与verified_analysis.json复核。'

r.page('16 · 新20父日志验证','目的与设计：检验日志复现性','固定三个受控训练实例；不增加seed、不重新训练。',source=source20)
r.h('为什么继续检验')
r.p('旧100场景上，三seed的六方向中四个方向有正向米制U/E描述区间，但该面板已反复观察。需要固定模型与完整协议，在此前未尝试的录制日志上检验这些信号是否延续。')
r.table(['控制项','实际执行'],[
['面板来源','NuPlan-Val-v1.1；排除132候选父日志中112个既往尝试、mini及训练/开发日志，使用剩余20父日志'],
['选择方式','沿用原生资格和固定候选顺序；每父日志首个合法场景，不按gain/loss选择；20/20取得资格'],
['模型与输入','seed20261003/04/05最终epoch70；共享冻结VAE/z；ego+18邻车、完整eligible pool'],
['动作与指标','每模型6,246个完整r=1动作；原生单轨迹ego XY ADE；全部六方向'],
['分析','源真实gain选ceil(5%动作)，目标盲评价；固定ties与无弃权；U、E、ρ及逐景归一化均报告']],[1.05,3.9],size=9.0)
r.formula('U<sub>A→B,s</sub> = mean<sub>a∈Q<sub>A,s</sub></sub>D<sub>B,s</sub>(a),<br/>R<sub>B,s</sub> = mean<sub>a∈𝒜<sub>s</sub></sub>D<sub>B,s</sub>(a),  E<sub>A→B,s</sub> = U<sub>A→B,s</sub> − R<sub>B,s</sub>')
r.p('20个新父日志与Val100、mini预测器训练/开发零重叠。设计是在观察旧100之后形成；这是小规模新日志验证，不是新的训练实例复现。场景等权、共享2000次父日志bootstrap，区间均为未校正多重比较的描述性95%区间。','small')

r.page('16 · 新20父日志验证','结果：六方向实际与随机收益','正值为改善；U相对原Top-K，E相对完整动作域均匀随机。',source=source20)
r.table(['源→目标','U / m [95%区间]','E / m [95%区间]','改善 / 恶化'],[[label(k),cell(n20['directions'][k]['measures']['top5_gain_m']),cell(n20['directions'][k]['measures']['top5_excess_over_uniform_m']),f"{n20['directions'][k]['top5_beneficial_scenes']} / {n20['directions'][k]['top5_harmful_scenes']}"] for k in order],[.65,1.8,1.8,.9],size=9.2)
r.h('两个基准分别回答什么')
r.p('<b>实际收益U：</b>六方向的区间都跨零，本轮尚未确认任一方向稳定改善原Top-K。只有20父日志，区间较宽；不能说效应为零。')
r.p('<b>相对随机E：</b>03→04、04→03、04→05的米制描述区间为正。04→03下界仅约0.000168 m，而且全部比较未校正，不能包装成强证据。')
r.callout('本轮的准确读数','存在有限的相对随机优势，但它没有在本轮确立对原输入的可靠净改善。“优于随机”和“优于保留Top-K”是不同终点。')
r.p('所有方向共享模型与面板，不是六次独立复现。源模型仍用真实未来形成排序，不是可部署selector。','small')

r.page('16 · 新20父日志验证','结果：归一化、排序与自身空间','逐场景先除以目标baseline再平均；比例不是两个均值之比。',source=source20)
r.table(['源→目标','mean(U/J₀) / %','mean(E/J₀) / %'],[[label(k),cell(n20['directions'][k]['measures']['top5_gain_over_J0'],100,2),cell(n20['directions'][k]['measures']['top5_excess_over_uniform_over_J0'],100,2)] for k in order],[.8,2,2],size=9.1)
r.table(['模型对','Spearman [95%区间]'],[['03 ↔ 04',cell(n20['directions'][order[0]]['measures']['spearman'])],['03 ↔ 05',cell(n20['directions'][order[2]]['measures']['spearman'])],['04 ↔ 05',cell(n20['directions'][order[3]]['measures']['spearman'])]],[1.2,3.5],size=9.0)
r.table(['模型','baseline ADE / m','自身G₁ / m','mean(G₁/J₀) / %'],[[short(mid),cell(n20['model_sensitivity'][mid]['baseline_ADE_m']),cell(n20['model_sensitivity'][mid]['G1_m']),cell(n20['model_sensitivity'][mid]['G1_over_J0'],100,2)] for mid in ids],[.5,1.6,1.6,1.6],size=8.7)
r.p('六方向mean(U/J₀)区间均跨零；mean(E/J₀)仅03→04、04→05区间为正。03↔04保留弱排序关联，另两对未确认；反向ρ相同，不计作额外独立证据。自身G₁仍是事后最优空间。','small')

r.page('16 · 新20父日志验证','解释：有限信号与面板依赖','新旧面板分列；不合并120场景重写确认结果。',source=source20)
r.table(['源→目标','Val100 U → 新20 U / m','Val100 E → 新20 E / m'],[[label(k),f"{ext['directions'][k]['measures']['top5_gain_m']['mean']:+.5f} → {n20['directions'][k]['measures']['top5_gain_m']['mean']:+.5f}",f"{ext['directions'][k]['measures']['top5_excess_over_uniform_m']['mean']:+.5f} → {n20['directions'][k]['measures']['top5_excess_over_uniform_m']['mean']:+.5f}"] for k in order],[.8,2,2],size=9.1)
r.h('结果说明什么')
r.p('Val100有四个方向的米制U/E描述区间为正；新20中U六方向均跨零，E三个方向仍为正。03→04的U点估计相近；不能把“新面板区间跨零”改写成信号全部消失。')
r.p('不同方向的模式没有简单重复。部分排序或随机额外收益可以延续，但不能保证Top-5%动作在目标模型上优于原输入。新旧效应差异未正式检验，不凭跨零与否断言两个面板的效应显著不同。')
r.callout('更新结论','固定三个训练实例，在新20父日志上保留有限关联与部分随机额外收益；相对原Top-K的可靠改善仍未确立。证据不支持普遍稳定迁移，也不证明迁移不可能。')
r.h('核验范围')
r.p('60矩阵、18,738动作、六方向结果及2000次bootstrap已重算；与原模型绑定哈希一致，跨服务器固定动作回放最大误差0。结果包不含checkpoint二进制，本地未重新加载权重。','small')

r.page('17 · Val单seed r2补充','目的与设计：从一次到两次替换','已观察Val100上的响应诊断；不是新的未观察日志确认。',source=source03)
r.table(['项目','实际范围'],[
['研究问题','单替换是否穷尽局部事后改善空间？同模型的一阶响应信息能否预测双替换响应？'],
['面板','原Val100 / 100父日志；96场景N≥20可双替换；4场景N=19只有一个outside，结构性无r2'],
['模型与动作','仅seed20261003完整完成；冻结epoch70与VAE/z；full eligible pool、规范输入排序'],
['规模','完整exact r=2动作4,620,141；153个换出pair × C(N−18,2)；已提交推理耗时合计20.108小时'],
['统计','主比较同一96场景、场景等权；沿用原100父日志2000次bootstrap并按有效场景掩码统计']],[1.05,3.8],size=9.1)
r.formula('G<sub>≤1,s</sub> = max(0, max D<sub>1,s</sub>),<br/>G<sub>≤2,s</sub> = max(G<sub>≤1,s</sub>, max D<sub>2,s</sub>),<br/>Δ<sub>2,s</sub> = G<sub>≤2,s</sub> − G<sub>≤1,s</sub>')
r.p('累计r≤2包含原输入和r1最优，因此Δ₂非负是定义保证。必须双替换的exact shell与允许至多两次的累计oracle分开记录；4个结构性无r2场景不填0混入r2均值。')
r.callout('运行状态','03完成100/100场景记录、96/96双替换；04/05未形成完整r2结果。任务已于10月4日主动暂停并保留断点，原定三seed r2与六方向迁移未完成。')

r.page('17 · Val单seed r2补充','结果：累计改善空间与覆盖','同96场景；ADE与gain单位均为m。',source=source03)
sv=s03['eligible96']
r.table(['指标','均值 [描述性95%区间]'],[[name,cell(sv[key])] for key,name in [('baseline_ADE_m','原Top18输入ADE'),('J_le1_m','累计r≤1 oracle ADE'),('J_le2_m','累计r≤2 oracle ADE'),('G_le1_m','累计r≤1改善G≤1'),('G_le2_m','累计r≤2改善G≤2'),('additional_r2_m','第二次替换增加的改善Δ₂')]], [2.0,2.8],size=9.5)
r.table(['Δ₂覆盖与分布','结果'],[['超过1e-5 m','94 / 96'],['中位数 / 四分位区间','0.023370 m / [0.012215, 0.049716] m'],['超过1 cm / 2 cm','77 / 96；52 / 96'],['超过5 cm / 10 cm','24 / 96；10 / 96']],[1.9,2.9],size=9.2)
r.p('单替换没有穷尽这个模型的局部oracle空间，额外改善分布较广，但均值高于中位数。平均ADE由0.357531降至0.316300 m，均值ADE之比下降11.53%。')
r.callout('严格边界','Δ₂大小和94/96覆盖率不能单独排除更大搜索域的极值效应，也不能证明真实agent价值、非加性协同或可部署选择收益。')

r.page('17 · Val单seed r2补充','结果：随机替换与oracle分开','接近零的是随机期望，不是oracle收益。',source=source03)
r.table(['exact r2指标','均值 [描述性95%区间]'],[[name,cell(sv[key],scale)] for key,name,scale in [('r2_uniform_gain_m','均匀随机双替换gain / m',1),('r2_self_top5_gain_m','自身真实r2 gain选Top-5%收益 / m',1),('r2_self_top5_excess_over_uniform_m','自身oracle Top-5%相对随机 / m',1),('r2_beneficial_action_fraction','逐场景有益动作比例平均 / %',100),('r2_harmful_action_fraction','逐场景有害动作比例平均 / %',100),('G_le1_over_J0','mean(G≤1/J₀) / %',100),('G_le2_over_J0','mean(G≤2/J₀) / %',100),('additional_r2_over_J0','mean(Δ₂/J₀) / %',100)]],[2.35,2.55],size=9.0)
r.p('有益/有害按±1e-5 m划分，剩余为数值平局。随机平均gain≈−0.000411 m且区间跨零；自身oracle Top-5%收益为+0.098232 m。不能把前者说成“双替换oracle均值低于零”。')
r.p('逐场景归一化后平均G≤1/J₀=26.16%、G≤2/J₀=36.75%；两个均值之比分别为22.48%、31.42%。统计量不同，不混写。')
r.callout('结论','存在收益较好的双替换组合，同时随机替换不保证获益。oracle仍使用真实未来；没有建立部署时如何稳定识别这些组合的方法。')

r.page('17 · 一阶近似检查','设计：r1信息能否预测r2响应','复用已完成矩阵；没有新增GPU推理或重新拟合。',source=source03)
r.p('对换出o₁,o₂、换入i₁,i₂，d<sub>ab</sub>表示从同一原输入出发的单替换真实gain。两种匹配到达同一最终双替换集合；固定规范索引后同时报告A、B和对称主参照M，不事后挑较好的匹配。')
r.formula('A = d<sub>11</sub> + d<sub>22</sub>,   B = d<sub>12</sub> + d<sub>21</sub>,<br/>M = (A + B)/2 = (d<sub>11</sub> + d<sub>22</sub> + d<sub>12</sub> + d<sub>21</sub>)/2')
r.formula('H = D<sub>2</sub> − M,<br/>R<super>2</super><sub>P</sub> = 1 − ∑(D<sub>2</sub>−P)<super>2</super> / ∑(D<sub>2</sub>−mean D<sub>2</sub>)<super>2</super>', 'P∈{M,A,B}；未拟合、未校准、未裁剪；常数域指标记NA。')
r.table(['评价','方法与目的'],[
['全域预测','每场景完整r2域计算Pearson、Spearman、RMSE与未拟合R²，包含负gain，不仅看被选Top-5%'],
['选择效果','按P选ceil(5%动作)，用真实D2评价；与均匀随机及真实r2 oracle Top-5%比较'],
['汇总','同96场景，先逐景计算再等权平均；原父日志bootstrap，未校正描述区间'],
['参照身份','r1 gain由真实未来计算；M/A/B是离线oracle近似，不是历史特征selector']],[1,3.9],size=9.2)
r.callout('残差解释边界','H是gain尺度的局部非加性残差。ADE范数本身非线性，尚未回放原始轨迹分离几何与输出响应；不能把H直接解释为物理因果交互。')

r.page('17 · 一阶近似检查','结果：同模型低阶信息较强','仅seed03的同模型结果；不能外推跨seed或训练泛化。',source=source03)
av=a03['additivity_self96']
r.table(['指标','对称M','匹配A','匹配B'],[[lab]+[cell(av[name+'_'+key]) for name in ('M','A','B')] for key,lab in [('spearman','全域Spearman'),('R2','未拟合R²'),('top5_gain_m','选Top-5%真实gain / m')]], [1.15,1.3,1.3,1.3],size=8.6)
r.table(['M补充指标','均值 [描述性95%区间]'],[[lab,cell(av[key],scale)] for key,lab,scale in [('M_pearson','全域Pearson',1),('M_RMSE_m','预测RMSE / m',1),('M_top5_excess_m','所选Top-5%相对随机收益 / m',1),('M_regret_vs_oracle_top5_m','相对真实r2 oracle Top-5%的损失 / m',1),('M_top5_overlap','与真实r2 oracle Top-5%重叠 / %',100)]],[2.2,2.6],size=9.0)
r.p('M所选Top-5%在96/96场景平均gain为正。平均gain=0.093473 m，对真实r2 oracle Top-5%的0.098232 m，两个均值之比约95.16%；不是逐景收益捕获率的平均。')
r.callout('可以说什么','当前seed的r1信息较好预测r2响应；较大额外oracle空间与较强一阶可预测性同时存在。不支持仅凭额外gain推断强非加性交互主导。')
r.p('平均R²=0.8803不是全局方差贡献分解；残差未消失。上述结果仍依赖未来真值，尚未检验其他seed、部署选择或单替换增强训练效果。其余r2已暂停，不把阶段性结果写成完整三seed结论。','small')
