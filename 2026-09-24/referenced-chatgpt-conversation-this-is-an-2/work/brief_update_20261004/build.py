from pathlib import Path
import json, hashlib

ROOT=Path(__file__).resolve().parents[2]
original=Path('C:/Users/12254/Desktop/固定Agent预算研究.pdf')
assert hashlib.sha256(original.read_bytes()).hexdigest()=='a34473ae749c7f1476247124e7fde7a5d86a72b3e235c20d65a3b675ccb03adb'
# Reconstruct only the existing builder's source string, without executing it
# or writing to any original output folder.
source=(ROOT/'work/seed_brief_v3/build_updated.py').read_text(encoding='utf-8')
assert source.count('exec(compile(base,')==1
prefix=source[:source.index('exec(compile(base,')]
env={'__file__':str(__file__)}
exec(compile(prefix,str(__file__),'exec'),env)
base=env['base']
base=base.replace("OUT=ROOT/'outputs/shi_jerry_brief_v3'","OUT=ROOT/'outputs/brief_update_20261004'")
base=base.replace('固定Agent预算研究_完整阶段汇报_20261003_三seed更新.pdf','固定Agent预算研究_20261004_新日志与r2更新.pdf')
base=base.replace('阶段研究汇报 · 2026-10-03 更新','阶段研究汇报 · 2026-10-04 更新')
base=base.replace('截至2026-10-03；补充三seed受控实验','截至2026-10-04；补充新20日志与单seed r2结果')
base=base.replace('旧checkpoint收益未复现；新三seed受控实验出现部分方向收益，但未获得普遍双向稳定迁移。','旧checkpoint收益未复现；受控三seed有有限阳性，新20日志尚未确认优于原输入。')
base=base.replace('50 场景共享面板探索；100 新日志同协议确认','50场景探索；旧模型Val100确认；受控三seed与新20日志复验')
base=base.replace('随后新增三组同条件、不同seed的SkillFormer训练，见第31-38页。','随后新增三组同条件、不同seed训练，并完成新20日志验证与seed03的Val r2诊断。')
base=base.replace('未完成的 r≥3、机制与 legacy 分析在后文单列为“已有设计、尚无完整结果”，不混入已完成证据。','Val r2仅seed03完整完成；其余seed已暂停。r≥3、机制与legacy均没有完整结果。')
base=base.replace('阅读导航：原实验第1-30页；三seed更新第31-38页；综合结论第39页；原附录第40-46页。PDF书签可按实验直接跳转。','阅读导航：原实验1-30页；三seed31-38页；新20日志39-42页；单seed r2及一阶近似43-47页；综合结论48页；附录49-55页。')
# Keep the historical controlled-seed section, but update its final status.
base=base.replace('本轮完成预定第三seed扩展。先共同讨论科学问题与论文定位；不因结果较弱而不断增加seed，不由本轮直接推出需要r=2迁移。若继续检验场景复现性，应固定三个模型与全部六方向，再核验未用于面板的新日志资格并盲选。','三seed r1扩展已完成，随后固定三个模型在新20父日志复验（39-42页）。Val r2仅03完整完成，其余seed已暂停；不能把阶段性分析写成三seed r2迁移已完成。下一步研究优先级需共同讨论。')
overview=r'''
# 02
r.page('01 · 证据总览','实验链与样本范围','改善空间、历史选择、跨实例复验和响应结构分别评价。',source='原报告来源；新20日志summary；单seed r2备份及复核分析。')
r.table(['实验','数据范围 / 分母','核心比较与状态'],[
['完整r1与数值校验','NuPlan-mini-v1.1；221场景','107,478单替换；重复与固定membership排列校验'],
['完整r2与cutoff','NuPlan-mini-v1.1；217场景','12 pilot到106补全；full r2共18,810,126动作'],
['历史选择探针','NuPlan-mini-v1.1；221场景 / 40父日志','线性与固定非线性；Top-K、随机及误选对照'],
['数据与builder核查','NuPlan-mini-v1.1；缓存与9候选日志','数据来源、日志交集、原生候选与goal过滤'],
['P1/P2及结构探索','NuPlan-mini-v1.1；50场景 / 40父日志','旧模型同架构/跨架构；Top1与Top-5%分列'],
['旧checkpoint确认','NuPlan-Val-v1.1；100场景 / 100新父日志','旧v3→v2/direct；固定Top-5%协议'],
['受控三seed r1','同一已观察Val100；mini缓存训练','相同规则、不同seed；全部六方向，补充探索'],
['新20日志验证','NuPlan-Val-v1.1；20场景 / 20新父日志','固定三个受控模型；每模型6,246动作；已完成'],
['Val单seed r2','已观察Val100；96合法 / 4无双替换','仅03完成4,620,141动作；其余seed已暂停'],
['一阶近似r2检查','同seed03、同96场景、完整r2域','固定M/A/B、全域排序与Top-5%；CPU复用矩阵']],[1.15,1.95,2.3],size=8.6)
r.h('分母与证据身份')
r.p('265是已有mini场景缓存规模，不是训练样本数。221可单替换，217可双替换。Val100与新20分开报告、不合并重写确认；Val r2及一阶近似属于已观察面板上的单实例补充描述。','small')
'''
start=base.index('# 02\nr.page');end=base.index('# 03\nr.page',start)
base=base[:start]+overview+'\n'+base[end:]
extra=(Path(__file__).parent/'sections.py').read_text(encoding='utf-8')
base=base.replace('# 29\nr.page',extra+'\n# 29\nr.page',1)
base=base.replace("r.page('16 · 综合结论'","r.page('18 · 综合结论'")
base=base.replace("['同架构迁移','旧checkpoint探索收益未复现；新三seed有部分方向收益与实例依赖','普遍稳定双向迁移；可靠部署selector'],","['同架构迁移','Val100有部分方向U/E阳性；新20全部U跨零、部分E为正','效应消失；普遍稳定迁移；可部署selector'],\n['低阶响应信息','seed03的r1构造M较好预测r2；平均R²=0.8803','跨seed有效；训练泛化；物理因果交互'],")
base=base.replace('已有材料可以支持讨论这条证据链的科学价值、论文问题定位，以及是否继续算法改进。当前报告不将诊断论文作为已拍板方向，也不将有限方法的未确认结果当作改方向的必然依据。','Val r2其余seed已暂停，完整结果和行断点保留；原三seed r2协议未完成。新增oracle描述尚不能解决部署选择的信息来源问题。科学问题、论文定位及是否开展训练干预，需进一步共同讨论。')
base=base.replace('前者被较完整描述；受控重训扩展了部分方向的迁移证据，但历史可利用性、普遍双向迁移及部署收益仍未确立。','oracle空间被较完整描述；探针和迁移有有限信号。seed03低阶响应信息较强，但可靠部署利用仍未确立。')
base=base.replace("['三seed补充','controlled_seed_extension_results_v1；300矩阵、100,872动作、全部六方向重算一致']","['三seed补充','controlled_seed_extension_results_v1；300矩阵、100,872动作、全部六方向重算一致'],\n['新20日志验证','new_log_seed_confirmation_results_v1；60矩阵、18,738动作；全部六方向独立新日志'],\n['Val单seed r2','seed03提前备份；624文件、100记录、96矩阵、4,620,141动作；其余seed暂停'],\n['一阶近似分析','verified_analysis.json；同96场景M/A/B全域指标与自身Top-5%选择']")
base=base.replace('分别标注221 / 217 / 106 / 47 / 50 / 100；','分别标注221 / 217 / 106 / 47 / 50 / 100 / 20 / 96；')
base=base.replace('已完成、探索、独立确认及尚未完成不混用。','已完成、探索、新日志验证、单实例补充与暂停未完成不混用。')
(Path(__file__).parent/'assembled.py').write_text(base,encoding='utf-8')
exec(compile(base,str(__file__),'exec'),{'__file__':str(__file__)})
