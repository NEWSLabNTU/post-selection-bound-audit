import csv, hashlib, io, json, math, tarfile
from pathlib import Path
import numpy as np

src = Path(r'C:/Users/12254/Downloads/skillformer_r2_results_backup.tar.gz')
out = Path('outputs/r2_analysis')
out.mkdir(parents=True, exist_ok=True)
assert hashlib.sha256(src.read_bytes()).hexdigest() == '8d10d97b7bf38c38d56976409add1dcb6c19450ecfa3e409552abc69610a43b9'
t = tarfile.open(src)
# Read only regular files. Do not extract or execute archive contents.
data = {m.name: t.extractfile(m).read() for m in t.getmembers() if m.isfile()}
def read(name): return json.loads(data[name])
def digest(name): return hashlib.sha256(data[name]).hexdigest()
roots = ['diagnostic_r2_cloud_replay_v1', 'diagnostic_r2_pilot_v1']
manifests = {r: read(r+'/run_manifest.json') for r in roots}
assert manifests[roots[0]] == manifests[roots[1]]
for name, sha in manifests[roots[0]]['code_sha256'].items():
    assert digest(name) == sha, name
ids = read('diagnostic_r2_full_ids.json')
assert len(ids) == len(set(ids)) == 217
poolmeta = {name.rsplit('/',1)[-1][:-5]: read(name) for name in data if name.startswith('diagnostic_pools_val_v1/') and name.endswith('.json')}
assert set(ids) == {sid for sid,m in poolmeta.items() if m['N'] >= m['K']+2}
rows=[]
cross=[]
for sid in ids:
    root=next(r for r in roots if r+'/'+sid+'/result.json' in data)
    base=root+'/'+sid+'/'
    r=read(base+'result.json'); m=poolmeta[sid]
    assert r['status']=='complete' and r['run_signature']==manifests[root]['signature']
    assert r['pool_sha256']==m['npz_sha256']==digest('diagnostic_pools_val_v1/'+sid+'.npz')
    assert digest(base+'gains.npz')==r['gains_sha256']
    assert m['K']==18 and m['baseline_tensor_equal'] and m['baseline_tokens_equal']
    g=np.load(io.BytesIO(data[base+'gains.npz']), allow_pickle=False)
    D=g['D']; assert D.shape==(18,m['N']-18) and np.isfinite(D).all()
    assert g['out_tokens'].tolist()==m['agent_tokens'][:18]
    assert g['in_tokens'].tolist()==m['agent_tokens'][18:]
    ss={s['r']:s for s in r['search'] if s['cutoff']==40}
    assert len(ss)==2
    s1,s2=ss[1],ss[2]; outside=min(m['N'],40)-18
    for depth,s in ss.items():
        assert s['method']=='exact' and s['shell_exact']
        assert s['B']==s['shell_size']==math.comb(18,depth)*math.comb(outside,depth)
        assert s['outside_count']==outside
        assert len(s['best_subset'])==len(set(s['best_subset']))==18
        assert all(0<=i<min(m['N'],40) for i in s['best_subset'])
        assert len(set(s['best_subset'])-set(range(18)))<=depth
        assert abs(s['G']-(r['baseline']['J']-s['J']))<1e-12
    assert abs(max(0,D.max())-r['stats']['G1'])<1e-12
    assert abs(max(0,D[:,:outside].max())-s1['G'])<1e-12
    assert s2['G']>=s1['G']
    metrics={x['method']:x for x in r['selected_metrics']}
    assert metrics['exact_r2_40']['J']==s2['J']
    assert r['baseline']['J']==r['baseline']['minADE']
    assert r['numerical_max_delta']<=1e-6
    rand=[x for x in r['random'] if x['r']==2 and x['cutoff']==40]
    assert len(rand)==1 and rand[0]['B']==s2['B'] and rand[0]['J']==s2['J']
    old=read('diagnostic_r1_val_v1/'+sid+'/result.json')
    oldg=np.load(io.BytesIO(data['diagnostic_r1_val_v1/'+sid+'/gains.npz']),allow_pickle=False)
    assert np.array_equal(oldg['out_tokens'],g['out_tokens']) and np.array_equal(oldg['in_tokens'],g['in_tokens'])
    delta=s2['G']-s1['G']; J0=r['baseline']['J']
    row=dict(scene_id=sid,source=root,N=m['N'],K=18,outside40=outside,r2_subsets=s2['B'],
        baseline_ADE=J0,r1_40_ADE=s1['J'],r1_full_ADE=metrics['exact_r1']['J'],r2_40_ADE=s2['J'],
        G1_40=s1['G'],G1_full=r['stats']['G1'],G2_40=s2['G'],extra_gain=delta,
        extra_over_baseline=delta/J0,extra_over_r1_40=delta/s1['J'],
        r1_cutoff_gap=r['stats']['G1']-s1['G'],r2_vs_r1full=metrics['exact_r1']['J']-s2['J'],
        baseline_FDE=r['baseline']['minFDE'],r1_full_FDE=metrics['exact_r1']['minFDE'],r2_40_FDE=metrics['exact_r2_40']['minFDE'],
        baseline_miss=r['baseline']['miss'],r1_full_miss=metrics['exact_r1']['miss'],r2_40_miss=metrics['exact_r2_40']['miss'],
        selected_swap_count=len(set(s2['best_subset'])-set(range(18))),
        repeated_baseline_delta=r['numerical_max_delta'],
        cross_baseline_abs=abs(old['baseline']['J']-J0),
        cross_G1_abs=abs(old['stats']['G1']-r['stats']['G1']),
        cross_gain_matrix_max_abs=float(np.max(abs(oldg['D']-D))),
        cross_best_r1_equal=old['best_one']==r['best_one'])
    rows.append(row)
assert sum(r['r2_subsets'] for r in rows)==5146155
def vec(k): return np.array([r[k] for r in rows])
def desc(x):
    return dict(mean=float(np.mean(x)),median=float(np.median(x)),min=float(np.min(x)),max=float(np.max(x)),q25=float(np.quantile(x,.25)),q75=float(np.quantile(x,.75)),q90=float(np.quantile(x,.9)))
summary={'n':len(rows),'pool_population':len(poolmeta),'source_counts':{root:sum(r['source']==root for r in rows) for root in roots},
    'total_r2_subsets':sum(r['r2_subsets'] for r in rows),'manifest_identical':True,
    'stats':{k:desc(vec(k)) for k in ['baseline_ADE','r1_40_ADE','r1_full_ADE','r2_40_ADE','G1_40','G2_40','extra_gain','extra_over_baseline','extra_over_r1_40','r1_cutoff_gap']},
    'absolute_threshold_counts':{str(e):int(sum(vec('extra_gain')>e)) for e in [0,1e-6,1e-5,1e-4,.001,.01]},
    'relative_baseline_counts':{str(q):int(sum(vec('extra_gain')>np.maximum(1e-6,q*vec('baseline_ADE')))) for q in [.005,.01,.02,.05,.1]},
    'relative_r1_counts':{str(q):int(sum(vec('extra_gain')>np.maximum(1e-6,q*vec('r1_40_ADE')))) for q in [.02,.05,.1]},
    'r1_cutoff_gap_count':int(sum(vec('r1_cutoff_gap')>1e-6)),
    'N_gt40':int(sum(vec('N')>40)),
    'r2_vs_r1full_counts':{label:int(np.sum(test)) for label,test in [('better',vec('r2_vs_r1full')>1e-6),('worse',vec('r2_vs_r1full')< -1e-6),('tie',abs(vec('r2_vs_r1full'))<=1e-6)]},
    'cross_hardware_max':{k:float(vec(k).max()) for k in ['cross_baseline_abs','cross_G1_abs','cross_gain_matrix_max_abs','repeated_baseline_delta']},
    'cross_best_r1_changed':int(sum(~vec('cross_best_r1_equal'))),
    'fde_means':{k:float(vec(k).mean()) for k in ['baseline_FDE','r1_full_FDE','r2_40_FDE']},
    'miss_counts':{k:int(vec(k).sum()) for k in ['baseline_miss','r1_full_miss','r2_40_miss']},
    'r2_fde_vs_fullr1':{'better':int(sum(vec('r2_40_FDE')<vec('r1_full_FDE')-1e-6)),'worse':int(sum(vec('r2_40_FDE')>vec('r1_full_FDE')+1e-6))},
    'top10_gain_share':float(np.sort(vec('extra_gain'))[-10:].sum()/vec('extra_gain').sum()),
    'swap_counts':{str(i):int(sum(vec('selected_swap_count')==i)) for i in range(3)},
    'no_r1_but_r2':sum(r['G1_40']<=1e-6 and r['G2_40']>1e-6 for r in rows)}
for label,a,b in [('r1_vs_base','baseline_ADE','r1_40_ADE'),('r2_vs_base','baseline_ADE','r2_40_ADE'),('r2_vs_r1','r1_40_ADE','r2_40_ADE')]:
    summary[label+'_relative_mean_reduction']=float(1-vec(b).mean()/vec(a).mean())
summary['top_examples']=sorted(rows,key=lambda r:r['extra_gain'],reverse=True)[:5]
with (out/'r2_scene_analysis.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
(out/'r2_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:v for k,v in summary.items() if k!='top_examples'},indent=2))

def pct(n): return f'{100*n/len(rows):.2f}%'
report=f'''# SkillFormer 固定预算选择空间：Level 2 结果分析

## 核心结论

在 217 个具备双替换条件的场景中，固定 18 个邻车位置（另加固定 ego），并将候选邻车限制在原距离排序的前 40 名时，允许至多两次替换，相比至多一次替换仍有普遍的额外收益。

213/217（{pct(213)}）场景的额外 ADE 收益超过 1e-6；将描述性阈值提高到 1e-5，数量仍为 213。平均 ADE 从 0.184811 降至 0.152937，相比同范围的单替换结果降低 17.25%。这支持“单替换尚未耗尽当前 frozen 模型下的固定预算选择空间”。

## 数据与核验

- 来源：用户提供的 skillformer_r2_results_backup.tar.gz。
- SHA256：8d10d97b7bf38c38d56976409add1dcb6c19450ecfa3e409552abc69610a43b9。
- 265 个原始缓存场景中，217 个满足 N≥K+2；其余 48 个不纳入本轮 r=2 可行场景均值，不能混用分母。
- 去重后使用云端 209 个、本地 8 个结果；重复试跑场景优先用云端记录。
- 217 个场景均为 exact，二替换 shell 合计 5,146,155 个组合。
- 已核验每个结果的 run signature、候选池和 gain matrix 哈希、矩阵行列 token、预算与 subset 合法性、枚举数量、累计收益及随机对照输出。
- 两个 r=2 目录的 manifest 完全一致，包内诊断与模型 Python 源文件哈希匹配 manifest。GPU 型号不在原 manifest 中，硬件来源依据目录及运行记录保留。
- 未重新执行模型推理。本包不包含 checkpoint 本体，因此权重一致性依据运行 manifest 中的哈希记录核对。

## 统计定义

J0 为原距离 Top-K baseline 的 ego ADE。

J1(40) 为 rank≤40 内至多一次替换的最佳 ADE，包含保留 baseline 的选择。

J2(40) 为同一候选范围内至多两次替换的最佳 ADE，包含 baseline 和 r=1 最优解。

G1(40)=J0−J1(40)，G2(40)=J0−J2(40)。

额外收益 Δ2=G2(40)−G1(40)=J1(40)−J2(40)。因此 Δ2≥0 是累计搜索定义保证的；有意义的是严格正收益的大小和覆盖范围。

当前适配器实际使用单模态 ego 轨迹 ADE 作为搜索目标，不是 NLL。字段虽名为 minADE/minFDE，但每个 subset 只预测一条轨迹。

## 同一批 217 个场景的 ADE

| 方法 | 平均 ADE（m） | 相对 baseline 平均 ADE 降幅 |
|---|---:|---:|
| 原距离 Top-K | 0.272252 | — |
| rank≤40，至多一次替换 | 0.184811 | 32.12% |
| rank≤40，至多两次替换 | 0.152937 | 43.83% |

均值降幅为均值之比，不是逐场景相对降幅的平均值。r=2 相对 r=1 的平均 ADE 降幅为 17.25%；逐场景相对 r=1 降幅的中位数为 13.79%。

| Δ2 统计 | 数值 |
|---|---:|
| 平均值 | 0.031874 m |
| 中位数 | 0.014766 m |
| 第 25 / 75 分位数 | 0.003439 / 0.043704 m |
| 第 90 分位数 | 0.084004 m |
| 最大值 | 0.268124 m |
| Δ2 > 1e-6 | 213/217（{pct(213)}） |
| Δ2 > 1e-5（数值阈值敏感性） | 213/217（{pct(213)}） |
| Δ2 > 1 cm | 122/217（{pct(122)}） |
| Δ2 > max(1e-6, 2%×J0) | 197/217（{pct(197)}） |
| Δ2 > max(1e-6, 5%×J0) | 168/217（{pct(168)}） |

4 个场景保留单替换最优解，213 个最终选择双替换解。额外收益最大的 10 个场景贡献总额外收益的 28.46%；结合正收益覆盖率与中位数，改善并非只出现在少数离群场景，但收益幅度存在明显差异。

## cutoff 边界

217 个场景中有 106 个 N>40；111 个 N≤40 的场景，cutoff=40 已覆盖其全部 eligible 候选池。

完整池的 r=1 平均 ADE 为 0.180593。48/217 个场景中，完整池 r=1 优于 rank≤40 的 r=1（差异>1e-6）。因此不能预先声称 rank≤40 已饱和。

将 r=2(40) 与 r=1(full) 比较：200 个改善、13 个变差、4 个差异在 ±1e-6 内。这里候选范围不同，13 个变差不违反累计搜索的单调性，也不能解释成“双替换损害性能”。

下一步应按原设计对 N>40 场景开展 40/60/full cutoff sensitivity。代表性面板应事先按 N 分层或固定随机抽样；可以另外标记上述 13 个场景作定向诊断，但不能只选它们并作为代表性总体。为分离 cutoff 与搜索误差，应优先保持面板上的 exact r=2；若使用 beam，须单独说明近似误差。已有 40 结果可复用。

## 辅助轨迹指标

| 方法（均为 217 个场景） | 平均 FDE（m） | FDE>2m 的场景数 |
|---|---:|---:|
| Baseline | 0.768735 | 17 |
| r=1(full) 的 ADE 最优 subset | 0.502809 | 12 |
| r=2(40) 的 ADE 最优 subset | 0.425701 | 8 |

这些是 ADE 所选 subset 的附带指标，没有针对 FDE/Miss 另做 oracle。r=2(40) 相比 r=1(full) 的 FDE 在 177 个场景改善、36 个变差、4 个变化在 ±1e-6 内。不能宣称每个场景的所有指标均改善。包内未单独保存 r=1(40) 最优 subset 的完整 FDE 指标，因此不以 r=1(full) 的 FDE 冒充同域 r=1(40) 对照。

## 数值与随机对照

将本轮结果内的 full r=1 与先前 full r=1 对齐全部 217 个场景：baseline 最大差异 3.49e-6，G1 最大差异 4.14e-6，gain matrix 最大逐项差异 8.23e-6；1 个场景的最佳 r=1 subset 改变。本轮每个场景内部 baseline 重复差异均为零。

主分析使用每个场景同一次运行的 J1(40) 与 J2(40)，避免拿不同设备的指标直接相减。额外收益按 1e-5 阈值计数仍为 213；这是一项描述性的稳健性检查，不是未来所有硬件的误差上界，也没有修改原实验 epsilon。

本轮 matched random 的预算等于完整 r=2 shell 大小，且无放回抽样，故同样覆盖整个 shell。217 个场景的随机对照最佳值都等于 exact 最佳值，这是设计的必然结果，不能据此宣称搜索算法优于随机搜索。后续 beam 情况下的 matched-budget random 才能比较有限搜索预算下的效率。

## 对原始目的的作用与结论范围

Level 1 已提供固定预算下更换 agent composition 可以改善预测的证据。此次 Level 2 进一步显示，同域单替换最优解通常仍留下可由双替换获得的改善空间。

这测量的是既定 eligible pool、当前 frozen SkillFormer、固定 ego 目标下，用真实未来轨迹评分得到的 oracle selection headroom；它不等于可部署 selector 的收益，也不是模型无关 importance 或全局 K-subset 最优上限。

更大的搜索空间本身就允许更好的最优值，两个各自有益的修改也可能带来额外收益。因此本轮结果不能单独证明不可分解的 joint-agent interaction。本轮 217 个场景的 G1(40) 全部为正，也没有“所有单替换都无效、只有双替换才有效”的场景级证据。

所有总体统计限定在本次 217 个 r=2 可行缓存场景；未以这些经过搜索的最优值做无校正的显著性检验，也不直接外推到全部 nuPlan 场景。
'''
(out/'r2_analysis_report.md').write_text(report,encoding='utf-8')
