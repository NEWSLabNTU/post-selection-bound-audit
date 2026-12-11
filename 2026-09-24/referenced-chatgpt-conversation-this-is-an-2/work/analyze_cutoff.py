import tarfile,json,hashlib,math,csv,io
from pathlib import Path
import numpy as np
src=Path(r'C:/Users/12254/Downloads/skillformer_cutoff_sensitivity_backup.tar.gz')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='ae762e6d256ee1e95d71d9afe049f86033ea32d624f3877424da8a7d8fe0c318'
with tarfile.open(src) as t:
    data={m.name:t.extractfile(m).read() for m in t.getmembers() if m.isfile()}
def read(n):return json.loads(data[n])
def sha(n):return hashlib.sha256(data[n]).hexdigest()
panel=read('cutoff_sensitivity_v1/panel_manifest.json')
ids=read('cutoff_sensitivity_v1/scene_ids.json')
assert len(set(ids))==len(ids)==12
out=Path('outputs/cutoff_analysis');out.mkdir(parents=True,exist_ok=True)
root='diagnostic_r2_cutoff_sensitivity_v1'
manifest=read(root+'/run_manifest.json')
refmanifest=read('diagnostic_r2_cloud_replay_v1/run_manifest.json')
diff={k:[refmanifest.get(k),manifest.get(k)] for k in set(manifest)|set(refmanifest) if refmanifest.get(k)!=manifest.get(k)}
assert set(diff)<= {'signature','options'}
assert manifest['options']==dict(refmanifest['options'],cutoffs=[60,None],exact_limit=500000)
rows=[]
for p in panel['rows']:
    sid=p['scene_id'];base=root+'/'+sid+'/'
    r=read(base+'result.json');old=read(p['reference_40_path'])
    assert sha(p['reference_40_path'])==p['reference_40_sha256']
    assert r['status']=='complete' and r['run_signature']==manifest['signature']
    assert r['pool_sha256']==old['pool_sha256']==p['pool_sha256']
    assert sha(base+'gains.npz')==r['gains_sha256']
    a=np.load(io.BytesIO(data[base+'gains.npz']),allow_pickle=False)
    b=np.load(io.BytesIO(data[p['reference_40_path'].replace('result.json','gains.npz')]),allow_pickle=False)
    assert np.array_equal(a['out_tokens'],b['out_tokens']) and np.array_equal(a['in_tokens'],b['in_tokens'])
    assert a['D'].shape==(18,p['N']-18) and np.isfinite(a['D']).all()
    s={str(x['cutoff']):x for x in r['search'] if x['r']==2}
    s40=next(x for x in old['search'] if x['r']==2 and x['cutoff']==40)
    for c in ['60','full']:
        row=s[c];n=p['N'] if c=='full' else min(p['N'],60)
        assert row['method']=='exact' and row['shell_exact']
        assert row['B']==row['shell_size']==math.comb(18,2)*math.comb(n-18,2)
        assert len(set(row['best_subset']))==len(row['best_subset'])==18
        assert all(0<=x<n for x in row['best_subset'])
        assert abs(row['G']-(r['baseline']['J']-row['J']))<1e-12
    assert s['full']['G']>=s['60']['G']
    assert sum(s[c]['new_forward_calls'] for c in s)==p['r2_full']
    metrics={x['method']:x for x in r['selected_metrics']}
    row=dict(scene_id=sid,N=p['N'],stratum=p['stratum'],reference_source=p['reference_40_path'].split('/')[0],
        baseline_ADE=r['baseline']['J'],G2_40=s40['G'],G2_60=s['60']['G'],G2_full=s['full']['G'],
        J2_40=s40['J'],J2_60=s['60']['J'],J2_full=s['full']['J'],
        gain_60_over40=s['60']['G']-s40['G'],gain_full_over60=s['full']['G']-s['60']['G'],gain_full_over40=s['full']['G']-s40['G'],
        relative_full_over40=(s['full']['G']-s40['G'])/r['baseline']['J'],
        relative_full_over60=(s['full']['G']-s['60']['G'])/r['baseline']['J'],
        cross_baseline_abs=abs(old['baseline']['J']-r['baseline']['J']),
        cross_fullr1_abs=abs(old['stats']['G1']-r['stats']['G1']),
        cross_matrix_abs=float(abs(a['D']-b['D']).max()),
        cross_fullr1_same=old['best_one']==r['best_one'],
        G1_40=next(x['G'] for x in old['search'] if x['r']==1 and x['cutoff']==40),
        G1_60=next(x['G'] for x in r['search'] if x['r']==1 and x['cutoff']==60),
        G1_full=r['stats']['G1'],
        full_best_max_rank=max(s['full']['best_subset'])+1,
        r2_full_shell=s['full']['B'],
        baseline_repeat_delta=r['numerical_max_delta'])
    assert row['gain_60_over40']>=-1e-5
    rows.append(row)
def summary(rs):
    def v(k):return np.array([x[k] for x in rs])
    return dict(n=len(rs),means={k:float(v(k).mean()) for k in ['baseline_ADE','J2_40','J2_60','J2_full','gain_60_over40','gain_full_over60','gain_full_over40']},
        medians={k:float(np.median(v(k))) for k in ['gain_60_over40','gain_full_over60','gain_full_over40','relative_full_over40']},
        positive_counts={k:{str(e):int(sum(v(k)>e)) for e in [1e-6,1e-5]} for k in ['gain_60_over40','gain_full_over60','gain_full_over40']},
        above_2pct_baseline={k:int(sum(v(k)>np.maximum(1e-5,.02*v('baseline_ADE')))) for k in ['gain_60_over40','gain_full_over60','gain_full_over40']},
        relative_mean_ADE_reduction_full_vs40=float(1-v('J2_full').mean()/v('J2_40').mean()))
stats={'panel':summary(rows),'strata':{g:summary([r for r in rows if r['stratum']==g]) for g in panel['population_counts']},
    'N_gt60':summary([r for r in rows if r['N']>60]),
    'max_cross_deltas':{k:max(r[k] for r in rows) for k in ['cross_baseline_abs','cross_fullr1_abs','cross_matrix_abs','baseline_repeat_delta']},
    'cross_best_r1_changed':sum(not r['cross_fullr1_same'] for r in rows),
    'manifest_differences':diff,'unique_r2_calls':sum(r['r2_full_shell'] for r in rows)}
stats['weighted_N_gt40_mean_gaps']={k:sum(stats['strata'][g]['means'][k]*pop/106 for g,pop in panel['population_counts'].items()) for k in ['gain_60_over40','gain_full_over60','gain_full_over40']}
with (out/'cutoff_scene_analysis.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
(out/'cutoff_summary.json').write_text(json.dumps(stats,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:v for k,v in stats.items() if k!='manifest_differences'},indent=2))
for r in rows: print(r['scene_id'],r['N'],*[round(r[k],9) for k in ['G2_40','G2_60','G2_full','gain_full_over40','relative_full_over40']],r['full_best_max_rank'])

lines=['# Rank cutoff sensitivity：12 场景结果分析','',
'来源：skillformer_cutoff_sensitivity_backup.tar.gz；SHA256：ae762e6d256ee1e95d71d9afe049f86033ea32d624f3877424da8a7d8fe0c318。',
'本报告读取保存的结果和元数据，没有重新执行模型推理。','',
'## 结论','',
'在预先按候选池大小分层抽取的 12 个 N>40 场景中，11 个场景的 full-pool exact r=2 比 cutoff=40 有额外收益。平均 ADE 从 0.126627 m 降至 0.111761 m，降低 11.74%。这说明在本面板中，rank≤40 会低估 r≤2 的 model-conditioned selection headroom。',
'cutoff=60 改善了多数受检场景的结果，但 8 个 N>60 场景中仍有 4 个在 full 下继续改善。因此不能把 40 或 60 作为已验证饱和的默认候选范围。','',
'## 设计及完整性','',
'模型冻结、固定 K=18 邻车加 ego、ego 单模态 ADE 搜索目标；r=2 为至多两次替换的累计最优解，包含 baseline 与 r=1。全候选池仍是原预处理后的 eligible pool，不是所有原始 actor。',
'从 106 个 N>40 场景中按 N=41–60、61–80、>80 分层，各随机抽取 4 个；总体层大小分别为 59、24、23。固定种子 20260926，抽样只使用 N 和场景 ID。',
'12 个场景均完成且为 exact。新增 cutoff60/full 合计 2,513,178 次唯一 r=2 前向计算，缓存复用数量与组合计数一致。',
'新旧运行 manifest 的差异仅为预期的 cutoffs、exact_limit 和对应签名；模型/VAE/source 哈希记录一致。逐场景候选池哈希记录、gain matrix 文件哈希及行列 tokens 对齐；旧 cutoff40 参考文件与预先固定的面板哈希一致。',
'本次参考包括 11 个云端和 1 个本地记录。跨次运行 baseline 最大差异 1.7583e-6，full r=1 收益最大差异 7.1526e-7，r=1 gain matrix 最大差异 4.7982e-6；full r=1 最佳 subset 全部一致。每次运行内 baseline 重复差异为零。数值对齐不是对全部 r=2 组合逐项重放。',
'正收益场景按 1e-6 或 1e-5 阈值计数相同；主要观察不依赖临界数值差异。1e-5 只是额外的描述性检查，不替换原实验 epsilon，也不是硬件误差的全局保证。','',
'## 12 场景面板总体结果','',
'| cutoff | 平均 ADE（m） |', '|---|---:|','| 40 | 0.126627 |','| 60 | 0.114918 |','| full | 0.111761 |','',
'| 收益差 | 平均值（m） | 中位数（m） | >1e-5 | >max(1e-5, 2%×J0) |',
'|---|---:|---:|---:|---:|',
'| G2(60)−G2(40) | 0.011709 | 0.007112 | 11/12 | 8/12 |',
'| G2(full)−G2(60) | 0.003157 | 0 | 4/12 | 2/12 |',
'| G2(full)−G2(40) | 0.014866 | 0.007232 | 11/12 | 8/12 |','',
'上表为等量分层面板的未加权描述，不能当作全部 106 个场景的总体均值。特别是 4 个 N≤60 场景的 60/full 相等是候选池完全相同导致的；真正检验 rank>60 的是另外 8 个，其中 4 个继续改善，2 个收益超过 2%×J0。',
'若按原总体层比例 59/106、24/106、23/106 加权，full−40 的平均收益估计为 0.017449 m；每层仅 4 个，估计精度有限，本报告不把它作为已测得的全量结果，也不据此宣称总体饱和或统计显著。','',
'## 逐场景数据','',
'| 场景 | N | G2(40) | G2(60) | G2(full) | full−40 | full 最优集合的最大 rank |',
'|---|---:|---:|---:|---:|---:|---:|']
for r in rows:
    lines.append(f"| {r['scene_id']} | {r['N']} | {r['G2_40']:.6f} | {r['G2_60']:.6f} | {r['G2_full']:.6f} | {r['gain_full_over40']:.6f} | {r['full_best_max_rank']} |")
lines += ['', '所有收益单位为米；rank 是按原历史距离排序、从 1 开始的邻车 rank，不包括 ego。这里的最大 rank 仅描述保存的最优集合，不能解释为该 agent 的独立重要性或因果作用。','',
'## 对原问题的贡献','',
'r=1 已表明距离 Top-K 存在固定预算改善空间；r=2(40) 表明同域单替换之后仍有额外空间；此次 sensitivity 表明，仅截取前 40 个候选还会遗漏可用的双替换组合。三者共同支持对选择过程进行研究，但不能把 oracle 收益解释为可部署 selector 的实际收益。',
'搜索域扩大时最优值不变差由定义保证；有意义的是超过数值误差的收益大小、覆盖率和原 baseline 相对幅度。本面板未做无校正的最优值显著性检验。','',
'## 后续决策','',
'建议后续 r≥3 主分析采用 full eligible pool，保留明确的 beam 近似和预算匹配随机对照。使用 full pool 消除任意 rank 截断，不代表 beam 已找到全局最优；必须与同域已知 r≤2 最优值比较，并检查实现是否保留已有最优解。不要以 r3(40) 与 r2(full) 比较解释“多替换增益”。',
'若按此前讨论继续补齐 N>40 的 106 个场景，则只补余下 94 个，保留本次 12 个结果；N≤40 的 111 个场景已有 full-r2 结果。这样可形成 217 场景的同域 full-r2 基线。它提高覆盖完整性，但不是维持当前 12 场景结论所必需，也不能替代跨模型/跨数据集验证。',
'本报告不把余下 94 个或 r≥3 描述为已完成。本次没有启动任何新的服务器任务。']
(out/'cutoff_analysis_report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
