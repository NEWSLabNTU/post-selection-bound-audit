import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[key]='1'
import csv,hashlib,json,sys
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE/'received/skill_future_selector_workspace_v1_1'
CODE=HERE/'received/skill_future_selector_v1_1'
ARMS=('history','cv','skill')

def read(path):return json.loads(Path(path).read_text(encoding='utf-8-sig'))
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True,ensure_ascii=True).encode()).hexdigest()
def arrays(path):
    with np.load(path,allow_pickle=False) as z:return {k:z[k].copy() for k in z.files}
def interval(x,draws):
    x=np.asarray(x,dtype=float)
    q=np.quantile(x[draws].mean(1),[.025,.975])
    return dict(mean=float(x.mean()),ci95=q.tolist(),n=len(x))
def close(a,b):assert np.allclose(a,b,rtol=0,atol=1e-12),(a,b)

c=read(ROOT/'protocol.json')
assert c['signature']==digest({k:v for k,v in c.items() if k!='signature'})
for name,h in c['code_sha256'].items():
    assert sha(CODE/name)==h,name
    assert sha(HERE.parent/'skill_future_selector_v1_1'/name)==h,'Source differs from original local code: '+name
prepared=read(ROOT/'prepared.json')
assert prepared['signature']==c['signature'] and prepared['complete']
entries={e['scene_id']:e for e in c['entries']}
assert len(entries)==len({e['group'] for e in c['entries']})==100
assert set(s['scene_id'] for s in prepared['scenes'])==set(entries)
verified_files=0
for item in prepared['scenes']:
    folder=ROOT/'prepared'/item['scene_id']
    assert item==read(folder/'complete.json') and item['signature']==c['signature']
    for name,h in item['files'].items():assert sha(folder/name)==h;verified_files+=1
actions=read(ROOT/'selected_actions.json');fit=read(ROOT/'fit_complete.json')
assert fit['signature']==c['signature'] and sha(ROOT/'selected_actions.json')==fit['actions_sha256']
assert len(actions)==len({x['scene_id'] for x in actions})==100
motion_elapsed=[];selector_elapsed=[];training_motion_models=0;selector_models=0
for k in range(5):
    folder=ROOT/'folds'/str(k);complete=read(folder/'complete.json');splits=read(folder/'splits.json')
    assert complete['signature']==c['signature']
    for name,h in complete['files'].items():assert sha(folder/name)==h;verified_files+=1
    train=set(splits['outer_train']);test=set(splits['outer_test'])
    assert len(train)==80 and len(test)==20 and not train&test and train|test==set(entries)
    assert {c['folds'][sid] for sid in test}=={k}
    prediction_ids=[]
    for index,split in enumerate(splits['inner']):
        t=set(split['train_ids']);p=set(split['predict_ids'])
        assert len(t)==60 and len(p)==20 and not t&p and t|p==train
        assert not t&test and not p&test
        meta=read(folder/('motion_inner_%d.json'%index))
        assert set(meta['contract']['train_ids'])==t and meta['contract']['signature']==c['signature']
        prediction_ids+=list(p)
    assert len(prediction_ids)==len(set(prediction_ids))==80
    meta=read(folder/'motion_final.json');assert set(meta['contract']['train_ids'])==train
    for file in folder.glob('motion_*.json'):
        m=read(file);motion_elapsed.append(m['elapsed_s']);training_motion_models+=1
    for arm in ARMS:
        m=read(folder/(arm+'.json'));assert set(m['contract']['train_ids'])==train
        selector_elapsed.append(m['elapsed_s']);selector_models+=1
with (ROOT/'tables/selection_per_scene.csv').open(encoding='utf-8-sig') as f:
    stored={r['scene_id']:r for r in csv.DictReader(f)}
rows=[];all_gains={}
for action in actions:
    sid=action['scene_id'];e=entries[sid];folder=ROOT/'prepared'/sid
    g=arrays(folder/'gains.npz');D=g['D'];j=float(g['J0'])
    assert D.shape==(18,e['N']-18) and np.isfinite(D).all() and j>0
    assert action['group']==e['group'] and action['fold']==c['folds'][sid]
    row=dict(scene_id=sid,group=e['group'],fold=action['fold'],baseline=j,oracle=max(0,float(D.max())))
    all_gains[sid]=D
    for arm in ARMS:
        scores=arrays(ROOT/'folds'/str(action['fold'])/'heldout_scores'/arm/(sid+'.npz'))['predicted_gain'].ravel()
        assert scores.size==D.size and np.isfinite(scores).all()
        ix=int(scores.argmax()) if scores.max()>0 else None
        a=action['arms'][arm];assert a['action_index']==ix
        subset=tuple(range(18)) if ix is None else tuple(sorted(set(range(18))-{ix//(e['N']-18)}|{18+ix%(e['N']-18)}))
        assert tuple(a['subset'])==subset
        gain=0. if ix is None else float(D.ravel()[ix])
        estimate=0. if ix is None else float(scores.max())
        close(a['predicted_gain_m'],estimate)
        row[arm+'_U']=gain;row[arm+'_E']=gain-(0 if ix is None else float(D.mean()))
        row[arm+'_relative_U']=gain/j;row[arm+'_prediction']=estimate;row[arm+'_abstained']=ix is None
        close(float(stored[sid][arm+'_U']),gain)
        close(float(stored[sid][arm+'_E_matched_swap_rate']),row[arm+'_E'])
    rows.append(row)
assert list(stored)==[x['scene_id'] for x in rows],'Bootstrap row order differs'
draws=arrays(ROOT/'tables/bootstrap_plan.npz')['draws']
assert draws.shape==(2000,100) and np.array_equal(draws,np.random.default_rng(20261005).integers(0,100,(2000,100)))
summary=read(ROOT/'tables/summary.json')
stats={};distributions={}
for arm in ARMS:
    U=np.array([r[arm+'_U'] for r in rows]);j=np.array([r['baseline'] for r in rows])
    stats[arm]=dict(U=interval(U,draws),E=interval([r[arm+'_E'] for r in rows],draws),
                   mean_relative_U=interval(U/j,draws),mean_ADE=float((j-U).mean()))
    s=summary['arms'][arm];close(stats[arm]['U']['mean'],s['U_m']['mean'])
    close(stats[arm]['U']['ci95'],s['U_m']['descriptive_ci95'])
    close(stats[arm]['E']['mean'],s['E_matched_swap_rate_m']['mean'])
    close(stats[arm]['E']['ci95'],s['E_matched_swap_rate_m']['descriptive_ci95'])
    close(stats[arm]['mean_relative_U']['mean'],s['mean_scene_relative_gain']['mean'])
    close(stats[arm]['mean_relative_U']['ci95'],s['mean_scene_relative_gain']['descriptive_ci95'])
    close(stats[arm]['mean_ADE'],s['mean_ADE'])
    distributions[arm]=dict(median=float(np.median(U)),q25=float(np.quantile(U,.25)),
        q75=float(np.quantile(U,.75)),worst=float(U.min()),best=float(U.max()),
        mean_after_excluding_largest_five=float(np.sort(U)[:-5].mean()),
        leave_one_out_mean_range=[float((U.sum()-U.max())/99),float((U.sum()-U.min())/99)],
        folds={str(k):float(U[[r['fold']==k for r in rows]].mean()) for k in range(5)},
        prediction_minus_actual_mean=float(np.mean([r[arm+'_prediction']-r[arm+'_U'] for r in rows])))
paired={}
for a,b in [('cv','history'),('skill','history'),('skill','cv')]:
    x=np.array([r[a+'_U']-r[b+'_U'] for r in rows]);rec=interval(x,draws)
    rec.update(better=int((x>1e-5).sum()),worse=int((x< -1e-5).sum()),ties=int((abs(x)<=1e-5).sum()),
               mean_scene_relative_difference=interval(x/np.array([r['baseline'] for r in rows]),draws),
               fold_mean_difference={str(k):float(x[[r['fold']==k for r in rows]].mean()) for k in range(5)})
    paired[a+'_minus_'+b]=rec
    if a=='skill':
        close(rec['mean'],summary['paired'][a+'_minus_'+b]['mean'])
        close(rec['ci95'],summary['paired'][a+'_minus_'+b]['descriptive_ci95'])
replay=read(ROOT/'tables/replay_latency.json')
assert replay['signature']==c['signature'] and replay['runtime']==fit['runtime']
assert replay['replayed_scenes']==100 and replay['maximum_error_m']<=1e-5
assert (ROOT/'logs/run.exitcode').read_text().strip()=='0'
timings=[]
for t in replay['timings']:
    b=np.array(t['baseline_samples_ms']);p=np.array(t['pipeline_samples_ms'])
    assert len(b)==len(p)==30 and np.isfinite(b).all() and np.isfinite(p).all()
    close(float(np.quantile(b,.95)),t['baseline_p95_ms'])
    close(float(np.quantile(p,.95)),t['skill_pipeline_p95_ms'])
    close(float(np.quantile(p,.95)/np.quantile(b,.95)-1),t['p95_relative_overhead'])
    timings.append(dict(scene_id=t['scene_id'],N=t['N'],baseline_p50=float(np.median(b)),
        pipeline_p50=float(np.median(p)),baseline_p95=t['baseline_p95_ms'],pipeline_p95=t['skill_pipeline_p95_ms'],
        p95_overhead=t['p95_relative_overhead'],mean_paired_added_ms=float((p-b).mean())))
result=dict(source_archive_sha256=sha(Path('C:/Users/12254/Downloads/skill_future_selector_results_v1_1.tar.gz')),
            selector_protocol_signature=c['signature'],hash_records_verified=verified_files,
            scenes=100,parents=100,verified_full_r1_actions=sum(g.size for g in all_gains.values()),
            verified_action_decisions=300,verified_outer_folds=5,
            motion_models=training_motion_models,selector_models=selector_models,
            summed_motion_training_seconds=sum(motion_elapsed),summed_selector_training_seconds=sum(selector_elapsed),
            original_summary_recomputed=True,arms=stats,paired=paired,distribution=distributions,timings=timings)
(HERE/'verified_analysis.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
