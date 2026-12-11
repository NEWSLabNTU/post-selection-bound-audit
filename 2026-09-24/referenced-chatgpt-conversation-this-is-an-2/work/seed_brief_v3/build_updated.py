from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[2]
base=(ROOT/'work/expanded_brief_v2/build_report.py').read_text(encoding='utf-8')
base=base.replace("OUT=ROOT/'outputs/shi_jerry_brief_v2'", "OUT=ROOT/'outputs/shi_jerry_brief_v3'")
base=base.replace('固定Agent预算研究_完整阶段汇报_20261002.pdf','固定Agent预算研究_完整阶段汇报_20261003_三seed更新.pdf')
base=base.replace('截至2026-10-02','截至2026-10-03；补充三seed受控实验')
base=base.replace('阶段研究汇报 · 2026-10-02','阶段研究汇报 · 2026-10-03 更新')
base=base.replace('同架构的 Top-5% 正向实际收益未复现；弱排序关联保留。跨架构收益未确认。','旧checkpoint收益未复现；新三seed受控实验出现部分方向收益，但未获得普遍双向稳定迁移。')
base=base.replace('三个预测 checkpoint 和 VAE 按用户确认均为 mini-only 训练；确认阶段没有重新训练模型。','旧三个预测 checkpoint 和 VAE 按用户确认均为 mini-only 训练；原确认阶段没有重训。随后新增三组同条件、不同seed的SkillFormer训练，见第31-38页。')
base=base.replace('阅读导航：正文第1–31页；附录第32–38页。PDF书签可按实验直接跳转。','阅读导航：原实验第1-30页；三seed更新第31-38页；综合结论第39页；原附录第40-46页。PDF书签可按实验直接跳转。')
base=base.replace("['同架构迁移','探索Top-5%米制收益未复现；弱ρ两轮保留','可靠部署净收益；模型无关的共同最优组成'],", "['同架构迁移','旧checkpoint探索收益未复现；新三seed有部分方向收益与实例依赖','普遍稳定双向迁移；可靠部署selector'],")
base=base.replace('前者被较完整描述，后两者尚未形成可靠、可部署的收益证据；仍应限定在现有数据和具体 checkpoint。','前者被较完整描述；受控重训扩展了部分方向的迁移证据，但历史可利用性、普遍双向迁移及部署收益仍未确立。')
base=base.replace("['独立确认','confirmation_received_v1/tables；300逐场景结果、动作轴、池哈希与bootstrap重算一致']", "['独立确认','confirmation_received_v1/tables；300逐场景结果、动作轴、池哈希与bootstrap重算一致'],\n['三seed补充','controlled_seed_extension_results_v1；300矩阵、100,872动作、全部六方向重算一致']")
extension=r'''
# Supplement: fixed third-seed controlled extension.
ext=load('work/controlled_seed_extension_received_v1/controlled_seed_extension_workspace_v1/tables/summary.json')
audit=load('outputs/controlled_seed_extension_analysis_v1/audit_and_distribution.json')
ids=ext['models']
order=[ids[0]+'->'+ids[1],ids[1]+'->'+ids[0],ids[0]+'->'+ids[2],ids[1]+'->'+ids[2],ids[2]+'->'+ids[0],ids[2]+'->'+ids[1]]
def short(mid):return mid.rsplit('_',1)[-1][-2:]
def label(direction):
    a,b=direction.split('->');return short(a)+'→'+short(b)
def cell(v,scale=1,n=4):
    a,b=v['descriptive_recording_bootstrap_ci95']
    return f"{v['mean']*scale:+.{n}f}<br/>[{a*scale:+.{n}f}, {b*scale:+.{n}f}]"
source='controlled_seed_extension_results_v1；六方向summary、原始gain矩阵及training完成记录；本地重算核验。'
r.page('16 · 受控重训 / 三seed补充','目的：收益是否依赖训练实例','新增20261005；同时保留20261003/20261004的原结果。',source=source)
r.h('为什么补这一轮')
r.p('旧v3/v2的训练条件与样本来源不能完全恢复，因此旧checkpoint之间的差异不能直接解释为随机seed效应。新实验从相同训练条件出发，先训练03/04，再预先固定05，检验正向迁移是否仅存在于第一对实例。')
r.table(['阶段','保持或改变的内容','回答的问题'],[
['原历史迁移','冻结旧v3/v2/direct；新100日志确认','旧探索信号是否跨日志复现？'],
['受控03/04','同样本、同规则，两个新初始化seed','同条件实例之间是否存在迁移收益？'],
['增加05','固定第三seed，不调参；报告全部六方向','前一对结果是否延续到第三实例？']],[1.05,2,1.85])
r.h('面板与证据范围')
r.p('沿用NuPlan-Val-v1.1：100场景 / 100父日志，均在预测器训练和开发之外。但这些场景的旧结果已经观察过，本轮不是新的未观察日志确认，而是补充探索。')
r.callout('本轮检验的对象','同架构、同训练规则、共享冻结VAE条件下，oracle单替换响应和Top-5%动作能否在三个指定训练实例间迁移。没有训练新的selector，也没有进行V2X实验。')
r.p('原两组不重训、不重推理；第三组新增70轮训练和33,624次完整r=1替换。三模型共100,872个唯一替换。Seed同时影响初始化、shuffle与dropout，不分离各来源。','small')

r.page('16 · 受控重训 / 三seed补充','训练设计：只改变随机seed','最终第70轮checkpoint；不按新100场景或开发表现选择最好epoch。',source=source)
r.table(['控制项','实际固定内容'],[
['训练样本与划分','1,195个核验缓存样本 / 42 mini父日志；888训练 / 33父日志；307开发 / 9父日志'],
['输入预算与原生实现','ego + 18邻车；原缓存前19行；训练缓存不事后按身份重排；历史20帧、预测30帧'],
['冻结共享资产','同一VAE与z标准化资产；预测器从新初始化训练，不继承旧v2/v3权重'],
['损失','标准化latent MSE + 2 × XY SmoothL1（beta=1）'],
['优化器','AdamW：lr=3×10⁻⁴，weight decay=10⁻⁴，eps=10⁻⁴；梯度裁剪5'],
['调度与训练预算','原epoch-stepped OneCycle；max lr=6×10⁻⁴；batch=16；70轮 / 3,920更新'],
['运行与随机性','FP32、TF32关闭、确定性模式；seed=20261003/04/05；同一4090与软件版本'],
['选择与防泄漏','最终epoch70；100 Val父日志不进训练/开发；不依赖迁移收益选seed或超参数']],[1.25,3.8],size=9.0)
r.h('执行门控')
r.p('训练样本数值与父日志重叠核验；同seed初始化一致、不同seed不同；05实现重建03的初始参数哈希与原记录一致；冻结VAE/z不变；checkpoint推理回放与断点恢复下一步更新核验。')
r.p('05完成70/70轮、3920/3920更新，训练约12.56分钟；冻结checkpoint原生回放最大误差0。共享VAE可能接触mini开发轨迹，因此这是预测器划分，不能称整条系统严格开发集隔离。','small')

r.page('16 · 受控重训 / 三seed补充','诊断设计：全r=1与六方向','保持相同动作域、Top-5%规则、ties与bootstrap；不选最好seed对。',source=source)
r.formula('D<sub>m,s</sub>(a) = J<sub>m,s</sub>(S<sub>0</sub>) − J<sub>m,s</sub>(S<sub>a</sub>),<br/>|𝒜<sub>s</sub>| = 18(N<sub>s</sub>−18)', 'a=(out,in)：从距离Top-K换出一个邻车，从outside换入一个；评价原30步ego局部XY ADE。')
r.formula('Q<sub>A,s</sub> = Top⌈0.05|𝒜<sub>s</sub>|⌉(D<sub>A,s</sub>),<br/>U<sub>A→B,s</sub> = mean<sub>a∈Q</sub>D<sub>B,s</sub>(a),<br/>R<sub>B,s</sub> = mean<sub>a∈𝒜</sub>D<sub>B,s</sub>(a),   E<sub>A→B,s</sub> = U<sub>A→B,s</sub> − R<sub>B,s</sub>')
r.p('源模型使用未来真值排序；目标只评价同一动作，不参与选择。Top-5%取ceil数量、ties按固定rank解决；源收益负值也不事后弃权。每个模型完整33,624动作，旧两模型矩阵只读复用。')
r.table(['必须一起报告','目的'],[
['U、E：场景等权米制均值','分别对比原输入与完整合法域随机替换'],
['mean(U/J₀)、mean(E/J₀)','按目标每场景baseline先归一化；不是均值之比'],
['Spearman、改善/恶化、中位数','分开全域排序、尾部收益与覆盖范围'],
['全部六方向、原2000父日志bootstrap','保持抽样计划；未校正描述区间；共享数据非独立重复']],[1.75,3.05],size=9.1)
r.callout('检验边界','源oracle动作依赖未来真值，不能部署。该设计不回答r=2迁移、全局K-subset最优或跨架构机制；不以总体六方向均值掩盖方向差异。')

r.page('16 · 受控重训 / 三seed补充','结果：绝对收益与随机对照','U、E单位为m；括号内为描述性95%父日志bootstrap区间。',source=source)
rows=[]
for k in order:
    d=ext['directions'][k];m=d['measures']
    rows.append([label(k),cell(m['top5_gain_m']),cell(m['top5_excess_over_uniform_m']),f"{d['top5_beneficial_scenes']} / {d['top5_harmful_scenes']} / {d['top5_numerical_tie_scenes']}"])
r.table(['源→目标','实际收益 U / m','随机额外收益 E / m','改善/恶化/近零'],rows,[.8,1.75,1.75,1.15],size=9.2)
r.h('新增四方向验证了什么')
r.p('<b>05→03、05→04：</b>U与E描述区间均在零以上，将部分方向的绝对迁移收益证据扩展到第三个训练实例。')
r.p('<b>03→05、04→05：</b>U与E区间均跨零，未确认正向收益；不能说效应为零，也不能仅凭正点估计称成功。')
r.callout('更新后的判断','不能概括成“跨seed全部失败”，也不能概括成“同条件下稳定双向迁移”。四个方向有正向绝对结果，另外两个方向未确认；四个方向共享模型和场景，不是四次独立复现。')
r.p('05→04有49/100场景恶化，05→03有39/100恶化。正平均收益不意味着场景级普遍获益；原03↔04两方向结果保持不变。','small')

r.page('16 · 受控重训 / 三seed补充','结果：相对收益与覆盖','逐场景先除以目标baseline，再等权平均；单位为%。',source=source)
r.table(['源→目标','mean(U/J₀) / %','mean(E/J₀) / %','U中位 / m'],[[label(k),cell(ext['directions'][k]['measures']['top5_gain_over_J0'],100,2),cell(ext['directions'][k]['measures']['top5_excess_over_uniform_over_J0'],100,2),f"{audit['posthoc_distribution'][k]['top5_gain_m']['median']:+.5f}"] for k in order],[.8,1.8,1.8,1],size=9.2)
r.h('为何正的米制均值不能替代相对口径')
r.p('03→05平均U/J₀=−10.16%，描述区间完全在零以下；04→05=−8.41%，区间跨零。相对口径对原误差较小场景中的比例损失更敏感，因此绝对和相对均值可不同，不是数据矛盾。')
r.p('其余四方向的mean(E/J₀)区间为正，但mean(U/J₀)区间均跨零。相对随机有优势，不等于已经确认优于原Top-K；两个比较基准必须同时保留。')
r.callout('可支持的结论','当前没有得到六方向普遍稳定的平均相对实际改善。负向和跨零口径都保留；未校正多重比较的描述区间不能成为事后挑选唯一显著结论的依据。')

r.page('16 · 受控重训 / 三seed补充','结果：自身空间与排序关联','自身oracle空间、跨模型排序与迁移收益分别评价。',source=source)
r.table(['Seed','baseline ADE / m','自身 G₁ / m','mean(G₁/J₀) / %'],[[short(mid),f"{ext['model_sensitivity'][mid]['baseline_ADE_m']['mean']:.4f}",cell(ext['model_sensitivity'][mid]['G1_m']),cell(ext['model_sensitivity'][mid]['G1_over_J0'],100,2)] for mid in ids],[.65,1.15,1.65,1.65],size=9.1)
r.table(['模型对','全域Spearman均值 [95%区间]','对应Top-5%结果'],[
['03 ↔ 04',cell(ext['directions'][order[0]]['measures']['spearman']),'双向绝对U/E为正'],
['03 ↔ 05',cell(ext['directions'][order[2]]['measures']['spearman']),'05→03为正；03→05未确认'],
['04 ↔ 05',cell(ext['directions'][order[3]]['measures']['spearman']),'05→04为正；04→05未确认']],[1,1.9,1.8],size=9.2)
r.p('03↔05排序相关区间为正，却不保证两个方向的Top-5%尾部收益。04↔05排序区间跨零，仍可出现05→04的正向绝对收益。全域排序和尾部收益不是同一终点。')
r.p('三模型平均基础ADE接近，但逐场景误差、敏感性和收敛状态并未因此匹配。不能只靠整体精度解释方向差异，也不能据此归因于skill-latent机制。')
r.callout('oracle空间的边界','自身G₁来自大量动作中的最优值。它描述模型条件下的事后改善空间，不证明真实agent价值、可预测性或部署selector可行。反向Spearman相同，不算额外独立复现。')

r.page('16 · 受控重训 / 三seed补充','分布补充：均值来自哪些场景','事后描述，不删除场景改写主结果，不用尾部分析挑显著项。',source=source)
tails=[]
for k in order:
    x=audit['posthoc_distribution'][k]['top5_gain_m'];a,b=x['leave_one_out_range']
    tails.append([label(k),f'[{a:+.5f}, {b:+.5f}]',f"{x['remove_largest_5_mean']:+.5f}",f"{x['largest_5_fraction_of_net']*100:.1f}%"])
r.table(['源→目标','留一场景 U均值 / m','去最大5个后均值 / m','最大5个 / 净总收益'],tails,[.8,1.65,1.4,1.4],size=8.9)
r.p('05→03和05→04最大五个收益占净总收益80.5%与88.1%；05→04中位数仅0.00040m，改善/恶化为51/49。平均正结果集中在少数较大改善场景，不能解释为每场景都能利用。')
r.p('四个绝对U区间为正的方向，删除任意一个场景后均值仍为正。因此不能简单称“只由一个异常点造成”。但留一均值为正不是重做置信区间，也不证明删除更多场景后仍显著。')
r.p('03→05和04→05最大五项占净收益超过100%，表示正负抵消后净总量很小，不是百分比计算错误。删除最大五项后米制均值为负，只作描述，不作为新的主要估计量。')
r.callout('没有证据支持的解释','没有证明哪个seed更“好”、哪个模型有真实重要agent、某种机制导致迁移差异。也不能用这些事后分布指标挑选目标或场景训练selector。')

r.page('16 · 受控重训 / 三seed补充','更新结论与核验边界','将原历史checkpoint结论与新受控训练实例分开。',source=source)
r.table(['证据层','现在可以说','仍不能说'],[
['旧checkpoint确认','旧v3→v2探索收益在新日志未复现；跨架构未确认','任何跨模型迁移都不存在'],
['新三seed受控实验','四方向绝对U/E为正；两方向未确认；部分排序关联','普遍稳定双向迁移；六次独立复现'],
['实际利用','部分oracle动作可跨指定实例产生平均绝对收益','源排序可部署；历史selector已经成立'],
['范围与机制','同架构、mini样本、共享VAE、已观察100Val日志','跨数据集/跨架构泛化；旧失败的因果解释']],[1.05,2.15,1.9],size=9)
r.callout('本轮最准确的研究结论','三个受控训练实例中存在部分跨实例oracle迁移收益，但收益具有方向与实例依赖；尚未确认普遍稳定的双向迁移，也未确认对原输入的普遍平均相对改善。')
r.h('结果核验')
r.p('300矩阵 / 100,872替换；候选池、原两组文件、第三组结果及代码哈希核验；六方向CSV/summary重算在10⁻¹²内一致；原2000bootstrap抽样与原两方向保持一致。训练05完成记录与checkpoint绑定指纹一致。')
r.p('包内没有checkpoint二进制，未在本地重新加载或重算权重哈希。结果包SHA256：<br/><font size="7.8">4a2e3e26e0ca9246ac78e3d4a3b92d63e491fb77f6ea0e2ea95388a3c96184ac</font>','small')
r.h('下一步需要进一步讨论')
r.p('本轮完成预定第三seed扩展。先共同讨论科学问题与论文定位；不因结果较弱而不断增加seed，不由本轮直接推出需要r=2迁移。若继续检验场景复现性，应固定三个模型与全部六方向，再核验未用于面板的新日志资格并盲选。','small')
'''
assert '# 29\nr.page' in base
extension=extension.replace('16 · 受控重训 / 三seed补充','15 · 受控重训 / 三seed补充').replace('，也没有进行V2X实验','')
base=base.replace("r.page('15 · 综合结论'", "r.page('16 · 综合结论'")
base=base.replace('# 29\nr.page',extension+'\n# 29\nr.page',1)
exec(compile(base,str(__file__),'exec'),{'__file__':str(__file__)})
