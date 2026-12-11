"""One fixed-capacity nonlinear control. NumPy only; no tuning or inference."""
import os
for _name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ.setdefault(_name,'4')
import argparse
import hashlib
import json
import re
from pathlib import Path
import numpy as np

SEED=20260930
HIDDEN=128
LAMBDA=.01
OLD_CODE='006985dae74874a2c261f9042d91ab95e31b3d6da186c39ec20fb79b3db0033f'
PROTOCOL=dict(name='fixed_tanh_features_ridge_v1',hidden_features=HIDDEN,
    hidden_weight_distribution='Normal(0,1/d), d=88',hidden_bias_distribution='Normal(0,1)',
    activation='tanh',linear_skip_features=88,trainable_slopes=216,
    seed=SEED,ridge_lambda=LAMBDA,threshold=0.0,
    objective='equal-scene weighted mean squared error + 0.01 * squared slope norm; unpenalized intercept',
    feature_scaling='weighted mean/std fitted only on outer training groups, before and after nonlinear expansion',
    fitting='one closed-form ridge fit per outer fold; no validation-based early stopping or tuning',
    interpretation='Exploratory extension motivated by previously inspected OOF errors; not a fresh independent test.')

def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,x):
    p=Path(p);tmp=p.with_suffix(p.suffix+'.tmp')
    tmp.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8');tmp.replace(p)

def recording(name):
    name=str(name).replace('\\','/').rsplit('/',1)[-1]
    if name.endswith('.db'):name=name[:-3]
    m=re.fullmatch(r'(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+)(?:_\d+_\d+)?',name)
    if not m:raise ValueError('Unknown recording name: '+name)
    return m.group(1)

def normalize_fit(x,w):
    mean=w@x;scale=np.sqrt(w@((x-mean)**2));scale[scale<1e-10]=1
    return mean,scale

def expansion(x,mean,scale,W,bias):
    z=(x-mean)/scale
    return np.column_stack((z,np.tanh(z@W+bias)))

def train(x,y,w):
    if not np.isfinite(x).all() or not np.isfinite(y).all():raise ValueError('Nonfinite training data')
    w=w/w.sum();mean,scale=normalize_fit(x,w)
    rng=np.random.default_rng(SEED)
    W=rng.normal(size=(x.shape[1],HIDDEN))/np.sqrt(x.shape[1]);bias=rng.normal(size=HIDDEN)
    phi=expansion(x,mean,scale,W,bias)
    pm,ps=normalize_fit(phi,w);z=(phi-pm)/ps;center=float(w@y)
    coef=np.linalg.solve(z.T@(w[:,None]*z)+LAMBDA*np.eye(z.shape[1]),z.T@(w*(y-center)))
    return dict(mean=mean,scale=scale,W=W,bias=bias,phi_mean=pm,phi_scale=ps,center=np.array(center),coef=coef)

def predict(model,x):
    phi=expansion(x,model['mean'],model['scale'],model['W'],model['bias'])
    return ((phi-model['phi_mean'])/model['phi_scale'])@model['coef']+model['center']

def choose(pred):
    if not np.isfinite(pred).all():raise ValueError('Nonfinite predictions')
    idx=int(np.argmax(pred));return idx if pred[idx]>0 else None

def validate(audit,old_summary,old_actions,z):
    scenes=audit['scenes']
    if audit['tool_version']!='1.2' or audit['script_sha256']!=OLD_CODE:raise ValueError('Requires reviewed v1.2 audit')
    if (len(scenes),audit['swaps'],audit['log_groups'])!=(221,107478,40):raise ValueError('Unexpected cohort')
    if old_summary['protocol']!=audit:raise ValueError('Linear results use a different audit')
    seen=set();folds={};total=0
    for i,s in enumerate(scenes):
        sid=s['scene_id'];g=recording(s['logfile'])
        if sid in seen or s['group']!=g:raise ValueError('Scene/group mismatch')
        seen.add(sid);folds.setdefault(g,set()).add(s['fold'])
        n=s['K']*(s['N']-s['K']);x=z[f's{i}_x'];y=z[f's{i}_y']
        if x.shape!=(n,88) or y.shape!=(n,) or not np.isfinite(x).all() or not np.isfinite(y).all():
            raise ValueError('Prepared shape/nonfinite mismatch')
        total+=n
    if total!=107478 or len(folds)!=40 or any(len(fs)!=1 for fs in folds.values()):raise ValueError('Recording leakage')
    # Reproduce fixed outcome-independent fold allocation.
    counts={g:sum(s['group']==g for s in scenes) for g in folds}
    groups=sorted(counts);np.random.default_rng(SEED).shuffle(groups);groups.sort(key=lambda g:-counts[g])
    loads=[0]*5;assignment={}
    for g in groups:
        f=int(np.argmin(loads));assignment[g]=f;loads[f]+=counts[g]
    if any(s['fold']!=assignment[s['group']] for s in scenes):raise ValueError('Fold assignment changed')
    if len(old_actions)!=442:raise ValueError('Expected two saved linear probes')
    for method in ['history_probe','rank_only_probe']:
        rows=[r for r in old_actions if r['method']==method]
        by_id={r['scene_id']:r for r in rows}
        if len(rows)!=221 or set(by_id)!=seen:raise ValueError('Linear result scene mismatch')
        for i,s in enumerate(scenes):
            r=by_id[s['scene_id']];y=z[f's{i}_y']
            if r['group']!=s['group'] or r['fold']!=s['fold'] or r['J0']!=s['J0']:raise ValueError('Linear alignment mismatch')
            if r['abstained']:
                expected_gain=0.
                if r['out_rank'] is not None or r['in_rank'] is not None:raise ValueError('Invalid abstention')
            else:
                if not (1<=r['out_rank']<=18 and 19<=r['in_rank']<=s['N']):raise ValueError('Invalid linear action')
                idx=(r['out_rank']-1)*(s['N']-18)+(r['in_rank']-19);expected_gain=float(y[idx])
            if abs(expected_gain-r['gain'])>1e-12 or abs(r['ADE']-(s['J0']-r['gain']))>1e-12:raise ValueError('Linear gain mismatch')

def aggregate(rows,linear):
    rows=sorted(rows,key=lambda r:r['scene_id']);by_id={r['scene_id']:r for r in linear if r['method']=='history_probe'}
    gain=np.array([r['gain'] for r in rows]);rand=np.array([r['random_expected_gain'] for r in rows])
    old=np.array([by_id[r['scene_id']]['gain'] for r in rows]);j=np.array([r['J0'] for r in rows])
    groups=sorted({r['group'] for r in rows});idx={g:[i for i,r in enumerate(rows) if r['group']==g] for g in groups}
    draws=[];rng=np.random.default_rng(SEED)
    for _ in range(2000):
        ii=[i for g in rng.choice(groups,len(groups),replace=True) for i in idx[g]]
        draws.append([gain[ii].mean(),(gain-rand)[ii].mean(),(gain-old)[ii].mean()])
    ci=np.quantile(draws,[.025,.975],axis=0)
    return dict(scenes=len(rows),mean_gain=float(gain.mean()),mean_ADE=float((j-gain).mean()),
        relative_mean_ADE_improvement=float(gain.mean()/j.mean()),
        improved=int(sum(gain>1e-5)),worsened=int(sum(gain< -1e-5)),
        abstained=sum(r['abstained'] for r in rows),
        improved_gt2pct=int(sum(gain>np.maximum(1e-5,.02*j))),
        mean_gain_above_random=float((gain-rand).mean()),mean_gain_above_linear=float((gain-old).mean()),
        descriptive_cluster_bootstrap_gain_ci95=ci[:,0].tolist(),
        descriptive_cluster_bootstrap_vs_random_ci95=ci[:,1].tolist(),
        descriptive_paired_cluster_bootstrap_vs_linear_ci95=ci[:,2].tolist(),
        fold_mean_gain={str(f):float(np.mean([r['gain'] for r in rows if r['fold']==f])) for f in range(5)})

def run(args):
    root=Path(args.prepared);old=Path(args.linear_results);out=Path(args.output)
    if out.exists():raise FileExistsError(f'Preserving existing output: {out}')
    a=read(root/'audit.json');old_summary=read(old/'summary.json');old_rows=read(old/'selected_actions.json')
    if sha(root/'prepared.npz')!=a['prepared_sha256']:raise ValueError('Prepared file checksum mismatch')
    if sha(root/'audit.json')!=old_summary['prepared_audit_sha256']:raise ValueError('Audit differs from linear run')
    allrows=[]
    with np.load(root/'prepared.npz',allow_pickle=False) as z:
        validate(a,old_summary,old_rows,z)
        out.mkdir(parents=True)
        write(out/'run_manifest.json',dict(protocol=PROTOCOL,numpy_version=np.__version__,
              script_sha256=sha(__file__),audit_sha256=sha(root/'audit.json'),
              prepared_sha256=sha(root/'prepared.npz'),linear_actions_sha256=sha(old/'selected_actions.json'),
              linear_summary_sha256=sha(old/'summary.json')))
        print('Preflight passed: 221 scenes, 40 recording groups, unchanged 88 features and labels.',flush=True)
        print('Fixed protocol: 128 tanh units + 88 linear features; lambda=0.01; threshold=0.',flush=True)
        for fold in range(5):
            scenes=a['scenes'];tr=[i for i,s in enumerate(scenes) if s['fold']!=fold];te=[i for i,s in enumerate(scenes) if s['fold']==fold]
            if not {scenes[i]['group'] for i in tr}.isdisjoint({scenes[i]['group'] for i in te}):raise ValueError('Leakage')
            x=np.concatenate([z[f's{i}_x'] for i in tr]);y=np.concatenate([z[f's{i}_y'] for i in tr])
            w=np.concatenate([np.full(len(z[f's{i}_y']),1/len(z[f's{i}_y'])) for i in tr])
            print(f'Fold {fold+1}/5: fitting {len(tr)} training scenes; evaluating {len(te)} held-out scenes.',flush=True)
            m=train(x,y,w);np.savez_compressed(out/f'fold_{fold}_model.npz',**m)
            rows=[];predictions={}
            for i in te:
                s=scenes[i];pred=predict(m,z[f's{i}_x']);action=choose(pred)
                predictions[s['scene_id']]=pred
                gains=z[f's{i}_y'];gain=0. if action is None else float(gains[action])
                rows.append(dict(scene_id=s['scene_id'],group=s['group'],fold=fold,method='fixed_nonlinear_probe',
                    J0=s['J0'],gain=gain,ADE=s['J0']-gain,abstained=action is None,
                    out_rank=None if action is None else action//(s['N']-18)+1,
                    in_rank=None if action is None else action%(s['N']-18)+19,
                    predicted_gain=float(pred.max()),random_expected_gain=float(gains.mean()),
                    oracle_gain=max(0.,float(gains.max()))))
            np.savez_compressed(out/f'fold_{fold}_predictions.npz',**predictions)
            write(out/f'fold_{fold}_actions.json',rows);allrows.extend(rows)
            del x,y,w,m
            print(f'Completed fold {fold+1}/5',flush=True)
    stats=aggregate(allrows,old_rows)
    write(out/'selected_actions.json',allrows)
    write(out/'summary.json',dict(status='complete',methods={'fixed_nonlinear_probe':stats},
          linear_reference=old_summary['methods'],protocol=PROTOCOL,prepared_audit_sha256=sha(root/'audit.json'),
          artifacts_sha256={p.name:sha(p) for p in sorted(out.iterdir()) if p.is_file()},
          note='Exploratory paired comparison; bootstrap resamples fixed OOF decisions without refitting. Same data informed this follow-up hypothesis.'))
    print(json.dumps(stats,ensure_ascii=False,indent=2));print('Complete. Original linear results unchanged.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--prepared',required=True);p.add_argument('--linear-results',required=True);p.add_argument('--output',required=True)
    run(p.parse_args())
