import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[5]
BASE = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(__file__).resolve().parent
def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

ex = read(BASE/'executor_delivery/TIGHT_WIDE_EXCLUSION.json')
rc = read(BASE/'review_results/recomputation.json')
pr = read(BASE/'executor_delivery/PROJECTION_RECEIPT.json')
assert not rc['problems']
assert sha(BASE/'executor_delivery/TIGHT_WIDE_EXCLUSION.json') == '0f84c02e6108065fbd0d2c80cfcc29364a96c47cbb9b4139bf3b1cbc055330ea'
assert sha(BASE/'review_results/recomputation.json') == 'dd71cb5e4ec32ed4c53c2846f7d4ca991fc4879fa566961dab3409022c9ca53e'
stamp = sys.argv[1]
sources = [
 ('C01', BASE/'executor_delivery/TIGHT_WIDE_DELIVERY.json'),
 ('C02', BASE/'executor_delivery/TIGHT_WIDE_EXCLUSION.json'),
 ('C03', BASE/'review_results/recomputation.json'),
 ('C04', BASE/'review_results/REVIEW_TIGHT_WIDE_RESULTS.md'),
 ('C05', BASE/'executor_delivery/PROJECTION_RECEIPT.json'),
 ('C06', BASE/'executor_delivery/P6_after_terminal.json'),
 ('C07', ROOT/'cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md'),
 ('C08', ROOT/'cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md'),
 ('C09', ROOT/'cl943_keyan2_heldout_v1_1_freeze/HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md'),
 ('C10', ROOT/'cl943_keyan2_heldout_v1_1_freeze/HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md'),
 ('C11', ROOT/'cl962_keyan2_handoff_heldout_7b_line/HANDOFF_CL962_HELDOUT_7B_LINE.md'),
 ('C12', ROOT/'cl635_skills_release_active/ENVIRONMENT.md'),
 ('C13', BASE.parent/'terminal_report.json'),
]
for _, p in sources:
    assert p.is_file(), str(p)

head = f'''CL417 tight/wide 结果补记 — {stamp}（台北）
本条替代本日旧记录及 CL962 交接中“tight/wide 待交付”的进度描述，旧记录保留。此次接受已核对的普查、首对剔窗点值及覆盖结果，预定 dev 缺项已补齐。[C01][C04][C07][C11]
沿用 research-core、research-analysis；现行环境为 ENVIRONMENT 所载发布与审查工具 v6，本次只追加研究记录，不改变冻结方法、评分或访问授权。[C12][N01]
'''
scope = pr['scope']
source_text = f'''来源：执行方在 243 按已批准清单只读提取 {pr['queried_anchors']} 个登记历史锚点，其中训练 {scope['train_anchors']}、dev {scope['dev_anchors']}，来自 {scope['databases']} 个 DB；原训练池 m0、实际训练名单 mX、mY 的锚点数依次为 {scope['list_anchor_counts']['m0']}、{scope['list_anchor_counts']['mX']}、{scope['list_anchor_counts']['mY']}。绝对坐标留在 243，回取安全键与汇总；首对已有评分切片按原摘要复用，最终 P6 通过。[C01][C02][C05][C06]
'''
census = ['档位 | 原训练池核实命中 | 核实未命中 | 不可判定（保留） | 剔后共同窗 | 录制 | 有效车日 [C03]']
for band in ['tight','wide']:
    a=rc['recounts'][band]['m0']['all_windows']; cv=rc['coverage'][band]
    census.append(' | '.join(map(str,[band,a['verified_hit'],a['verified_no_hit'],a['undetermined'],sum(v['windows'] for v in cv.values()),sum(v['recordings'] for v in cv.values()),sum(v['valid_days'] for v in cv.values())]))+' [C03]')
points=['指标 | 首对原 e | tight e | tight 相对原值 | wide e | wide 相对原值（均为 mm，全精度） [C02][C03]']
for metric in ['J','H','Hdel']:
    m=ex['metrics'][metric]
    vals=[m['original_points_mm']['e']]
    for b in ['tight','wide']:
        v=m['exclusion'][b]
        assert abs((v['points_mm']['e_X']+v['points_mm']['e_Y'])/2-v['points_mm']['e']) < 1e-12
        assert v['points_mm']['e']-m['original_points_mm']['e']==v['difference_from_original_mm']['e']
        vals += [v['points_mm']['e'],v['difference_from_original_mm']['e']]
    points.append(' | '.join([metric]+[repr(v) for v in vals])+' [C02][C03]')
maxval, maxmetric, maxband=rc['maximum_absolute_e_change']
interpret=f'''核对结论：同摘要独立复算记录未发现差异，已核逐窗安全状态、三名单三态计数、命中包含关系、覆盖、块点值的算术及原支持点值对照。三项 e 的最大绝对变化为 {maxval} mm（{maxband}、{maxmetric}）。这里的最大值只指 e。[C03][C04]
科学解释：按冻结的历史锚点邻近定义剔除核实命中窗后，首对 J、H、Hdel 的 e 仍为负，支持首对负点值并非由这批核实邻近窗单独支撑。wide 的命中主要在其余对照块，直接进入 e 的 X/Y 目标块合计仅剔 3 窗，应分别解释 e 与 c，不能用总剔窗数夸大主对比受到的扰动。[C02][C03][C04][N01]
两对主分析终局保持：J、H 未达冻结精度目标；Hdel 达到精度目标但方向未定。首对与第二对的点值异号仍需在论文中解释为跨训练种子的稳定性支持不足；本项只按冻结方法汇总首对剔窗点值与覆盖，没有重算两对主估计及其带。[C04][C07][C13][N01]
不可判定窗按冻结规则保留，科学解释限定于已核实的历史锚点邻近集合。本项不证明已排除全部共同观测，也不单独识别暴露机制；这些解释边界不产生追加实验要求。[C03][C04][C07][N01]
复核边界：本机沿用已完成的同摘要代码/回执审阅与独立计数、算术复核，没有重新读取现场绝对坐标、原始 DB 或真实标签，也没有从服务器原始逐窗评分重做聚合。此次更新直接提取原 JSON 全精度数值并核对差值，不重跑实验。[C02][C03][C04][N01]
'''
nextstep='''下一步（依据已签文件）：CL417 暴露线按冻结安排完成本轮 dev 第一、第二层及 tight/wide 缺项，第三层仍按冻结安排跳过；应把本次结果、既有两对终局与设计/修订来源接入留出登记 7b 凭据清单的第 7 项。[C04][C07][C08][C13][N01]
CL962 已安排“留出线7b”负责留出准备，其既定第一步是核清原有 13 项凭据现状。该会话采用已冻结的留出登记 v1.1（版本页、原 v1.0、位移份额补充），复用已有把关证据，处理实际未完成项；本会话不另建并行派发或扩展 CL417 实验。CL962 中 tight/wide 待交付一条由本记录更新。[C08][C09][C10][C11][N01]
原有 7b 凭据就绪后再呈交既定的一次性批准，之后进入登记的留出评估。这是下一科研阶段；本条不是 7b 批准，也没有逐项重新核实其他线的当前完成状态。[C08][C11][N01]
'''
details=['原点值与剔窗点值全表（mm；e、e_X、e_Y、c 保留 JSON 原精度）[C02]','指标 | 支持 | e | e_X | e_Y | c [C02]']
for metric in ['J','H','Hdel']:
    m=ex['metrics'][metric]
    for band,p in [('original',m['original_points_mm'])]+[(b,m['exclusion'][b]['points_mm']) for b in ['tight','wide']]:
        details.append(' | '.join([metric,band]+[repr(p[k]) for k in ['e','e_X','e_Y','c']])+' [C02]')
details += ['三名单普查（每格为命中/核实未命中/不可判定窗）[C03]']
for band in ['tight','wide']:
    for member in ['m0','mX','mY']:
        a=rc['recounts'][band][member]['all_windows']
        details.append(f"{band} {member}: "+'/'.join(str(a[k]) for k in ['verified_hit','verified_no_hit','undetermined'])+' [C03]')
for band in ['tight','wide']:
    cv=rc['coverage'][band]
    details.append(f'{band} X/Y/其余窗数 '+ '/'.join(str(cv[b]['windows']) for b in ['X','Y','other'])+'；录制 '+ '/'.join(str(cv[b]['recordings']) for b in ['X','Y','other'])+'；有效车日 '+ '/'.join(str(cv[b]['valid_days']) for b in ['X','Y','other'])+'，没有剔空日。[C03]')
details += ['X 块 mX 残余命中两档均为 0，Y 块 mY 两档均为 1；后者为跨日期标签的邻近，不反驳按登记编号/日期执行的删表。[C03][C04]']
refs=['来源原件（路径与 SHA-256 成对；下列均为已有原件）：']
claims=[]
for tag,p in sources:
    refs += [f'[{tag}] {p}\nSHA-256 {sha(p)}']
    claims.append(f'{tag} | sha | T5\\'+str(p.relative_to(ROOT)).replace('/','\\')+' | '+sha(p))
claims.append('N01 | nocode | 研究记录、科学解释及依既有登记确定的下一阶段；不授权新增运行或访问，不报告未读取的现场状态。')
fact={'record_time_taipei':stamp,'sources':{tag:{'path':str(p),'sha256':sha(p)} for tag,p in sources},'scope':scope,'recounts':rc['recounts'],'coverage':rc['coverage'],'metrics':ex['metrics'],'maximum_absolute_e_change':rc['maximum_absolute_e_change']}
(OUT/'NUMERIC_EXTRACT.json').write_text(json.dumps(fact,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for name,extra in [('LEDGER_APPEND',[]),('JOURNAL_APPEND',details)]:
    body='\n\n'.join([head,source_text,'\n'.join(census),'\n'.join(points), '\n'.join(extra),interpret,nextstep,'\n\n'.join(refs)]).strip()+'\n'
    (OUT/(name+'.txt')).write_text('\n'+body+'\n',encoding='utf-8')
    md='# '+body.split('\n',1)[0]+'\nTier 1 - if this is wrong we lose research-record accuracy; recovered by source-bound correction.\nAction: none\n输入：所列已有原件；写入目标：既有假设台账与研究日志；下游用途：科研解释及既有留出准备；无计算/访问消费。\n'+body.split('\n',1)[1]+'\n```claims\n'+'\n'.join(claims)+'\n```\n'
    (OUT/(name+'.md')).write_text(md,encoding='utf-8')
    print(name,sha(OUT/(name+'.md')),len(body))
print('OUT',OUT)
