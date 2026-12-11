import tarfile, json, hashlib, math, io
from pathlib import Path
import numpy as np

src=Path(r'C:/Users/12254/Downloads/skillformer_cutoff_full106_backup.tar.gz')
digest=hashlib.sha256(src.read_bytes()).hexdigest()
assert digest=='ab6ac333495f7fa1897a2e914aa9313bd215a4ae9ab46db3539a500f61f559d1'
with tarfile.open(src) as t:
    data={m.name:t.extractfile(m).read() for m in t.getmembers() if m.isfile()}
def read(n): return json.loads(data[n])
def sha(n): return hashlib.sha256(data[n]).hexdigest()
def row_at(r,depth,cutoff):
    xs=[x for x in r['search'] if x['r']==depth and str(x['cutoff'])==str(cutoff)]
    assert len(xs)==1
    return xs[0]
def check(folder,sid):
    r=read(f'{folder}/{sid}/result.json')
    m=read(folder+'/run_manifest.json')
    assert r['scene_id']==sid and r['status']=='complete' and r['run_signature']==m['signature']
    assert sha(f'{folder}/{sid}/gains.npz')==r['gains_sha256']
    a=np.load(io.BytesIO(data[f'{folder}/{sid}/gains.npz']),allow_pickle=False)
    assert np.isfinite(a['D']).all()
    return r,a
def exact_check(x,r,n):
    assert x['method']=='exact' and x['shell_exact']
    assert x['B']==x['shell_size']==math.comb(18,2)*math.comb(n-18,2)
    assert len(set(x['best_subset']))==18 and all(0<=v<n for v in x['best_subset'])
    assert math.isfinite(x['J']) and abs(x['G']-(r['baseline']['J']-x['J']))<1e-12

design=read('cutoff_full106_v1/manifest.json')
folder='diagnostic_r2_cutoff_sensitivity_v1'
manifest=read(folder+'/run_manifest.json')
assert manifest==design['run_manifest']
oldmanifest=read('diagnostic_r2_cloud_replay_v1/run_manifest.json')
diff={k:[oldmanifest.get(k),manifest.get(k)] for k in set(oldmanifest)|set(manifest) if oldmanifest.get(k)!=manifest.get(k)}
assert set(diff)<= {'options','signature'}
assert manifest['options']==dict(oldmanifest['options'],cutoffs=[60,None],exact_limit=500000)
refs={}
for f in ['diagnostic_r2_pilot_v1','diagnostic_r2_cloud_replay_v1']:
    for name in data:
        if name.startswith(f+'/') and name.endswith('/result.json'):
            sid=name.split('/')[1]
            r,a=check(f,sid)
            n=a['D'].shape[1]+18
            exact_check(row_at(r,2,40),r,min(n,40))
            assert a['D'].shape==(18,n-18)
            refs[sid]=(f,r,a,n)
assert len(refs)==217
ds={x['scene_id']:x for x in design['scenes']}
assert len(ds)==106
assert set(ds)=={sid for sid,(_,_,_,n) in refs.items() if n>40}
actual={name.split('/')[1] for name in data if name.startswith(folder+'/') and name.endswith('/result.json')}
assert actual==set(ds)
rows=[]
for sid,(source,old,b,n) in sorted(refs.items()):
    s40=row_at(old,2,40)
    x=dict(scene_id=sid,N=n,source40=source,J0=old['baseline']['J'],
           J1full=old['baseline']['J']-old['stats']['G1'],J2_40=s40['J'],
           G2_40=s40['G'],G1full=old['stats']['G1'],
           G1_40=row_at(old,1,40)['G'])
    if sid in ds:
        d=ds[sid];r,a=check(folder,sid)
        assert r['pool_sha256']==old['pool_sha256']==d['pool_sha256']
        if d['completed_reference_sha256']:
            assert sha(f'{folder}/{sid}/result.json')==d['completed_reference_sha256']
        assert a['D'].shape==b['D'].shape==(18,n-18)
        assert np.array_equal(a['in_tokens'],b['in_tokens']) and np.array_equal(a['out_tokens'],b['out_tokens'])
        s60=row_at(r,2,60);sf=row_at(r,2,'full')
        exact_check(s60,r,min(n,60));exact_check(sf,r,n)
        assert sf['G']>=s60['G']-1e-12
        assert s60['G']>=s40['G']-1e-5
        assert sum(q['new_forward_calls'] for q in [s60,sf])==d['r2_full']
        x.update(J0=r['baseline']['J'],J1full=r['baseline']['J']-r['stats']['G1'],
                 G1full=r['stats']['G1'],G2_60=s60['G'],G2_full=sf['G'],
                 J2_60=s60['J'],J2_full=sf['J'],max_rank_full=max(sf['best_subset'])+1,
                 cross_baseline=abs(r['baseline']['J']-old['baseline']['J']),
                 cross_g1=abs(r['stats']['G1']-old['stats']['G1']),
                 cross_matrix=float(np.max(np.abs(a['D']-b['D']))),
                 same_best1=r['best_one']==old['best_one'],repeat_delta=r['numerical_max_delta'],
                 full_shell=sf['B'],g1_60=row_at(r,1,60)['G'])
    else:
        x.update(G2_60=s40['G'],G2_full=s40['G'],J2_60=s40['J'],J2_full=s40['J'],
                 full_shell=s40['B'],max_rank_full=max(s40['best_subset'])+1)
    for name,lo,hi in [('60_40','40','60'),('full_60','60','full'),('full_40','40','full')]:
        x['gap_'+name]=x['G2_'+hi]-x['G2_'+lo]
        x['ADEgap_'+name]=x['J2_'+lo]-x['J2_'+hi]
    x['extra_r2_over_r1_full']=x['G2_full']-x['G1full']
    rows.append(x)
def stats(rs):
    def v(k):return np.array([x[k] for x in rs])
    gaps=['gap_60_40','gap_full_60','gap_full_40','extra_r2_over_r1_full']
    return dict(n=len(rs),means={k:float(v(k).mean()) for k in ['J0','J1full','J2_40','J2_60','J2_full']+gaps},
                medians={k:float(np.median(v(k))) for k in gaps},
                counts={k:{'gt1e-6':int(sum(v(k)>1e-6)),'gt1e-5':int(sum(v(k)>1e-5)),
                           'gt2pctJ0':int(sum(v(k)>np.maximum(1e-5,.02*v('J0')))),
                           'gt1cm':int(sum(v(k)>.01))} for k in gaps},
                full_vs40_meanADE_reduction=float(1-v('J2_full').mean()/v('J2_40').mean()),
                full_vs60_meanADE_reduction=float(1-v('J2_full').mean()/v('J2_60').mean()),
                full_vsbaseline_meanADE_reduction=float(1-v('J2_full').mean()/v('J0').mean()),
                full_vs_r1_meanADE_reduction=float(1-v('J2_full').mean()/v('J1full').mean()))
panel=[r for r in rows if r['N']>40]
summary=dict(source_sha256=digest,all217=stats(rows),Ngt40=stats(panel),Ngt60=stats([r for r in rows if r['N']>60]),
             strata={label:stats([r for r in rows if lo<r['N']<=hi]) for label,lo,hi in [('41-60',40,60),('61-80',60,80),('81+',80,100)]},
             full_shell_total106=sum(r['full_shell'] for r in panel),full_shell_total217=sum(r['full_shell'] for r in rows),
             cross_max={k:max(r[k] for r in panel) for k in ['cross_baseline','cross_g1','cross_matrix','repeat_delta']},
             best_r1_changed=sum(not r['same_best1'] for r in panel),
             gain_vs_loss_gap_max=max(abs(r['gap_full_40']-r['ADEgap_full_40']) for r in rows),manifest_diff=diff)
out=Path('outputs/cutoff_full106_analysis');out.mkdir(parents=True,exist_ok=True)
(out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
(out/'scene_results.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in summary.items() if k!='manifest_diff'},ensure_ascii=False,indent=2))
print('TOP FULL-40',[(r['scene_id'],r['N'],r['gap_full_40']) for r in sorted(panel,key=lambda r:-r['gap_full_40'])[:5]])
