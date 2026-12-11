"""History-only selection probe. No torch, model inference or database writes."""
import argparse
import hashlib
import json
import sqlite3
import re
import shutil
from pathlib import Path
from collections import Counter
from contextlib import closing
import numpy as np

SEED = 20260930
LAMBDA = 0.01
VERSION = '1.2'

def recording_id(logfile):
    name=str(logfile).replace('\\','/').rsplit('/',1)[-1]
    if name.endswith('.db'):name=name[:-3]
    match=re.fullmatch(r'(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+)(?:_\d+_\d+)?',name)
    if not match:raise ValueError(f'Unrecognized recording name; cannot guess grouping: {logfile}')
    return match.group(1)

def assign_recording_folds(scenes):
    for s in scenes:
        s.setdefault('segment_log_id',s['group'])
        s['group']=recording_id(s['logfile'])
    counts=Counter(s['group'] for s in scenes)
    if len(counts)<5:raise ValueError('Fewer than five complete recording groups')
    rng=np.random.default_rng(SEED);gs=sorted(counts);rng.shuffle(gs)
    gs.sort(key=lambda g:-counts[g]);loads=[0]*5;assignment={}
    for g in gs:
        f=int(np.argmin(loads));assignment[g]=f;loads[f]+=counts[g]
    for s in scenes:s['fold']=assignment[s['group']]
    return counts,loads

def regroup(args):
    root=Path(args.prepared);record=read(root/'audit.json');out=Path(args.output)
    if out.exists():raise FileExistsError(out)
    if record.get('tool_version')!='1.1' or record['script_sha256']!='da9ccbb0ad9946503a1e797667f13c980cf9cbea898eb8bc8b23060e33a34c47':
        raise ValueError('Migration requires the reviewed v1.1 audit; do not bypass this check')
    if sha(root/'prepared.npz')!=record['prepared_sha256']:
        raise ValueError('Prepared feature/label checksum mismatch')
    counts,loads=assign_recording_folds(record['scenes'])
    record.update(tool_version=VERSION,script_sha256=sha(__file__),
                  source_audit_sha256=sha(root/'audit.json'),
                  grouping='full timestamp-and-vehicle recording; all DB segments kept together',
                  segment_log_groups=len({s['segment_log_id'] for s in record['scenes']}),
                  log_groups=len(counts),scenes_per_log=dict(counts),scenes_per_fold=loads)
    out.mkdir(parents=True);shutil.copyfile(root/'prepared.npz',out/'prepared.npz')
    if sha(out/'prepared.npz')!=record['prepared_sha256']:raise ValueError('Copy verification failed')
    write(out/'audit.json',record)
    print(json.dumps({k:record[k] for k in ['eligible_scenes','swaps','segment_log_groups','log_groups','scenes_per_fold']},indent=2))
    print('Grouping corrected; prepared features and labels unchanged. No model fitting performed.')

def read(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def write(p, x):
    Path(p).write_text(json.dumps(x, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')

def agent_features(pool):
    """Missing rows are ones in this audited pipeline; valid types are one-hot.

    Column 4 (first-seen identity) is deliberately never read as a feature.
    """
    result=[]
    for a in pool:
        typ=a[:,5:8]
        valid=np.all((typ==0)|(typ==1),axis=1)&(typ.sum(axis=1)==1)
        if valid.sum()<2:
            raise ValueError('Insufficient valid history; do not silently impute')
        a=a[valid]
        if not np.all(np.diff(a[:,8])>0):
            raise ValueError('History timestamps not strictly increasing')
        xy=a[:,:2]; t=a[:,8]; dist=np.linalg.norm(xy,axis=1)
        vel=(xy[-1]-xy[0])/(t[-1]-t[0])
        result.append([*xy[-1],*vel,dist[-1],dist.min(),dist.mean(),
                       *a[-1,5:8],a[-1,3],a[:,3].mean(),
                       np.sin(a[-1,2]),np.cos(a[-1,2]),
                       valid.mean(),t[-1]-t[0]])
    return np.asarray(result,dtype=float)

def features(pool,ego,k):
    n=len(pool);a=agent_features(pool)
    oo,ii=np.meshgrid(np.arange(k),np.arange(k,n),indexing='ij')
    o=oo.ravel();i=ii.ravel()
    rank=np.column_stack([(o+1)/k,(i+1)/n,(i-o)/n,
                          np.full(len(o),n/100),np.full(len(o),(n-k)/100)])
    # Both outgoing/incoming agents and pair differences; no future or identity.
    pair=np.column_stack([a[o],a[i],a[i]-a[o],np.abs(a[i]-a[o])])
    context=np.r_[a[:k].mean(axis=0),ego[-1,3],ego[-1,4],ego[-1,6]]
    full=np.column_stack([rank,pair,np.tile(context,(len(o),1))])
    if not np.isfinite(full).all():
        raise ValueError('Nonfinite historical features')
    return full,rank

def map_logs(dbroot,metadata):
    """Read-only indexed token lookups. nuPlan DBs must contain one log each."""
    files=sorted(Path(dbroot).rglob('*.db'))
    if not files:
        raise ValueError('No .db files under data root')
    matches={}; inventory=[]
    wanted={m['scenario_token']:m for m in metadata}
    if len(wanted)!=len(metadata):
        raise ValueError('Duplicate scenario tokens; this protocol expects one iteration per scenario')
    for db in files:
        print('Read-only DB scan:',db.name,flush=True)
        with closing(sqlite3.connect(db.resolve().as_uri()+'?mode=ro',uri=True)) as conn:
            conn.execute('PRAGMA query_only=ON')
            tables={x[0] for x in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            if not {'lidar_pc','log'}<=tables:
                raise ValueError(f'Unexpected nuPlan schema: {db}')
            columns={x[1] for x in conn.execute('PRAGMA table_info(lidar_pc)')}
            if not {'token','timestamp','lidar_token'}<=columns:
                raise ValueError(f'Cannot verify same LiDAR stream with this schema: {db}')
            logs=list(conn.execute('SELECT token, logfile FROM log'))
            if len(logs)!=1:
                raise ValueError(f'Expected one log per DB, got {len(logs)}: {db}')
            token,logfile=logs[0]
            log_id=bytes(token).hex() if isinstance(token,(bytes,memoryview)) else str(token)
            keys=list(wanted)
            count=0
            for start in range(0,len(keys),400):
                batch=keys[start:start+400]
                query='SELECT token, timestamp, lidar_token FROM lidar_pc WHERE token IN ('+','.join('?' for _ in batch)+')'
                for tok,stamp,lidar_token in conn.execute(query,[bytes.fromhex(s) for s in batch]):
                    st=bytes(tok).hex();m=wanted[st]
                    if m['iteration']!=0:
                        raise ValueError(f'Only the declared iteration=0 cohort is supported: {st}')
                    # scenario_token identifies the extraction seed, not necessarily
                    # _lidarpc_tokens[0]. Validate the saved iteration anchor separately.
                    anchor_stamp=int(m['timestamp_us'])
                    anchors=list(conn.execute(
                        'SELECT token FROM lidar_pc WHERE timestamp = ? AND lidar_token = ?',
                        (anchor_stamp,lidar_token)))
                    if len(anchors)!=1:
                        raise ValueError(f'Expected exactly one saved anchor in same log/LiDAR stream: '
                                         f'{st}, seed_timestamp={stamp}, saved_timestamp={anchor_stamp}, '
                                         f'matches={len(anchors)}')
                    entry=dict(log_id=log_id,logfile=str(logfile),timestamp_us=anchor_stamp,
                               scenario_token=st,scenario_token_timestamp_us=int(stamp),
                               iteration_anchor_token=bytes(anchors[0][0]).hex(),
                               anchor_minus_scenario_us=anchor_stamp-int(stamp),
                               anchor_validation='exact timestamp match in same single-log DB and same LiDAR stream')
                    if st in matches and matches[st]!=entry:
                        raise ValueError(f'Ambiguous DB mapping: {st}')
                    matches[st]=entry;count+=1
            inventory.append(dict(database=db.name,log_id=log_id,matched=count))
    missing=sorted(set(wanted)-set(matches))
    if missing:
        raise ValueError(f'{len(missing)} requested scenes missing from DBs: {missing[:12]}')
    return matches,inventory

def audit(args):
    out=Path(args.output)
    if out.exists():
        raise FileExistsError(f'Output already exists, preserve it: {out}')
    pools=Path(args.pools);results=Path(args.results)
    manifest=read(results/'run_manifest.json')
    metas=[read(p) for p in sorted(pools.glob('*.json'))]
    if len(metas)!=265:
        raise ValueError(f'Expected declared 265 scenes, got {len(metas)}')
    groups,inventory=map_logs(args.data_root,metas)
    scenes=[];arrays={};pop=Counter();swaps=0
    for m in metas:
        sid=m['scene_id'];n=m['N'];k=m['K'];pop['N>K' if n>k else 'N=K' if n==k else 'N<K']+=1
        if k!=18:
            raise ValueError('Unexpected neighbor budget')
        npz=pools/(sid+'.npz')
        if sha(npz)!=m['npz_sha256']:
            raise ValueError(f'Pool checksum mismatch: {sid}')
        if n<=k:
            continue
        rp=results/sid/'result.json';r=read(rp);gp=results/sid/'gains.npz'
        if not (r['status']=='complete' and r['scene_id']==sid and
                r['run_signature']==manifest['signature'] and r['pool_sha256']==sha(npz) and
                sha(gp)==r['gains_sha256']):
            raise ValueError(f'Result provenance mismatch: {sid}')
        with np.load(gp,allow_pickle=False) as g:
            d=g['D'].copy()
            if list(g['out_tokens'])!=m['agent_tokens'][:k] or list(g['in_tokens'])!=m['agent_tokens'][k:]:
                raise ValueError(f'Gain tokens misaligned: {sid}')
        if d.shape!=(k,n-k) or not np.isfinite(d).all():
            raise ValueError('Gain shape/nonfinite mismatch')
        # Read only historical keys; labels, matrix and future-derived files unused.
        with np.load(npz,allow_pickle=False) as p:
            x,rank=features(p['pool'],p['ego'],k)
        if len(x)!=d.size or not np.isfinite(r['baseline']['J']):
            raise ValueError('Feature/label cardinality or baseline mismatch')
        idx=len(scenes);prefix=f's{idx}_'
        arrays[prefix+'x']=x;arrays[prefix+'rank']=rank;arrays[prefix+'y']=d.ravel()
        scenes.append(dict(scene_id=sid,N=n,K=k,group=groups[m['scenario_token']]['log_id'],
                           logfile=groups[m['scenario_token']]['logfile'],
                           J0=float(r['baseline']['J']),pool_sha256=sha(npz),result_sha256=sha(rp)))
        swaps+=d.size
    if len(scenes)!=221 or swaps!=107478:
        raise ValueError(f'Unexpected r1 population: {len(scenes)} scenes / {swaps} swaps')
    counts,loads=assign_recording_folds(scenes)
    out.mkdir(parents=True)
    np.savez_compressed(out/'prepared.npz',**arrays)
    record=dict(protocol='history_probe_v1',seed=SEED,ridge_lambda=LAMBDA,threshold=0.0,
                weighting='equal scene total weight; all swaps within scene equally weighted',
                population=dict(pop),eligible_scenes=len(scenes),swaps=swaps,
                tool_version=VERSION,log_groups=len(counts),scenes_per_fold=loads,
                segment_log_groups=len({s['segment_log_id'] for s in scenes}),
                grouping='full timestamp-and-vehicle recording; all DB segments kept together',
                scene_log_mapping=groups,
                shifted_anchor_scenes=sum(x['anchor_minus_scenario_us']!=0 for x in groups.values()),
                scenes_per_log=dict(counts),database_inventory=inventory,scenes=scenes,
                prepared_sha256=sha(out/'prepared.npz'),script_sha256=sha(__file__),
                r1_manifest=manifest,
                limitation='Exploratory grouped cross-validation; forecaster training overlap is not established.')
    write(out/'audit.json',record)
    print(json.dumps({k:record[k] for k in ['tool_version','eligible_scenes','swaps','log_groups','scenes_per_fold','population','shifted_anchor_scenes']},ensure_ascii=False,indent=2))
    print('Audit saved:',out/'audit.json')
    print('No probe fitting or model inference performed. Review log coverage before fit.')

def fit_ridge(x,y,w):
    w=w/w.sum();mean=w@x;std=np.sqrt(w@((x-mean)**2));std[std<1e-10]=1
    z=(x-mean)/std;center=float(w@y)
    coef=np.linalg.solve(z.T@(w[:,None]*z)+LAMBDA*np.eye(z.shape[1]),z.T@(w*(y-center)))
    return mean,std,center,coef

def choose(pred):
    j=int(np.argmax(pred))
    return j if pred[j]>0 else None

def fit(args):
    root=Path(args.prepared);record=read(root/'audit.json')
    if sha(root/'prepared.npz')!=record['prepared_sha256'] or sha(__file__)!=record['script_sha256']:
        raise ValueError('Prepared data or protocol code changed since audit')
    out=Path(args.output)
    if out.exists():raise FileExistsError(out)
    scenes=record['scenes'];rows=[];models={}
    expected=[dict(s) for s in scenes];assign_recording_folds(expected)
    if any(s['fold']!=e['fold'] or s['group']!=e['group'] for s,e in zip(scenes,expected)):
        raise ValueError('Recording groups or fixed fold assignments were modified')
    with np.load(root/'prepared.npz',allow_pickle=False) as z:
        for fold in range(5):
            train=[i for i,s in enumerate(scenes) if s['fold']!=fold]
            test=[i for i,s in enumerate(scenes) if s['fold']==fold]
            assert {scenes[i]['group'] for i in train}.isdisjoint({scenes[i]['group'] for i in test})
            for kind in ['rank','x']:
                x=np.concatenate([z[f's{i}_{kind}'] for i in train])
                y=np.concatenate([z[f's{i}_y'] for i in train])
                w=np.concatenate([np.full(len(z[f's{i}_y']),1/len(z[f's{i}_y'])) for i in train])
                mean,std,center,coef=fit_ridge(x,y,w)
                for key,val in [('mean',mean),('std',std),('center',np.array(center)),('coef',coef)]:
                    models[f'{kind}_fold{fold}_{key}']=val
                for i in test:
                    s=scenes[i];pred=(z[f's{i}_{kind}']-mean)/std@coef+center
                    action=choose(pred)  # No evaluation labels used above this line.
                    gains=z[f's{i}_y'];gain=0. if action is None else float(gains[action])
                    rows.append(dict(scene_id=s['scene_id'],group=s['group'],fold=fold,
                        method='history_probe' if kind=='x' else 'rank_only_probe',
                        J0=s['J0'],gain=gain,ADE=s['J0']-gain,abstained=action is None,
                        out_rank=None if action is None else action//(s['N']-s['K'])+1,
                        in_rank=None if action is None else action%(s['N']-s['K'])+s['K']+1,
                        predicted_gain=float(pred.max()),random_expected_gain=float(gains.mean()),
                        oracle_gain=max(0.,float(gains.max()))))
            print('Completed fold',fold,flush=True)
    summaries={};rng=np.random.default_rng(SEED)
    for method in ['history_probe','rank_only_probe']:
        rs=[r for r in rows if r['method']==method]
        gain=np.array([r['gain'] for r in rs]);random=np.array([r['random_expected_gain'] for r in rs])
        groups=sorted({r['group'] for r in rs});idx={g:[i for i,r in enumerate(rs) if r['group']==g] for g in groups}
        draws=[]
        for _ in range(2000):
            ids=[i for g in rng.choice(groups,len(groups),replace=True) for i in idx[g]]
            draws.append([gain[ids].mean(),(gain-random)[ids].mean()])
        ci=np.quantile(draws,[.025,.975],axis=0)
        summaries[method]=dict(scenes=len(rs),mean_gain=float(gain.mean()),mean_ADE=float(np.mean([r['ADE'] for r in rs])),
            mean_random_expected_gain=float(random.mean()),mean_gain_above_random=float((gain-random).mean()),
            improved=int(sum(gain>1e-5)),worsened=int(sum(gain< -1e-5)),
            improved_gt2pct=int(sum(gain>np.maximum(1e-5,.02*np.array([r['J0'] for r in rs])))),
            abstained=sum(r['abstained'] for r in rs),
            descriptive_cluster_bootstrap_gain_ci95=ci[:,0].tolist(),
            descriptive_cluster_bootstrap_advantage_vs_random_ci95=ci[:,1].tolist())
    out.mkdir(parents=True);write(out/'selected_actions.json',rows)
    write(out/'summary.json',dict(methods=summaries,
        note='Exploratory log-grouped OOF results. Cluster bootstrap resamples fixed OOF decisions; it does not refit models or account for all training uncertainty.',
        protocol=record,prepared_audit_sha256=sha(root/'audit.json')))
    np.savez_compressed(out/'fold_models.npz',**models)
    print(json.dumps(summaries,ensure_ascii=False,indent=2))

def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='command',required=True)
    a=s.add_parser('audit');a.add_argument('--pools',required=True);a.add_argument('--results',required=True)
    a.add_argument('--data-root',required=True);a.add_argument('--output',required=True)
    f=s.add_parser('fit');f.add_argument('--prepared',required=True);f.add_argument('--output',required=True)
    g=s.add_parser('regroup');g.add_argument('--prepared',required=True);g.add_argument('--output',required=True)
    a=p.parse_args();{'audit':audit,'fit':fit,'regroup':regroup}[a.command](a)

if __name__=='__main__':main()
