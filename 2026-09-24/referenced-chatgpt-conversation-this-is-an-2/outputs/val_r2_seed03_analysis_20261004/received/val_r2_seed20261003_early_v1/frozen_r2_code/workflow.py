import copy
import itertools
import math
import platform
import shutil
import subprocess
import sys
import tarfile
import time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from .common import checked,code_hashes,load,require,save,sha,signed,relative_path
from ._engine.common import load_pool,validate_panel,write_csv
from .result_checks import load_manifest,load_result
from .statistics import top_actions,scene_metrics,direction_summary,cluster_mean
from .domain import pairs,subset,open_journal,commit_row

IDS=['skillformer_seed_20261003','skillformer_seed_20261004','skillformer_seed_20261005']
PROTOCOL='exact_full_pool_r2_three_fixed_seeds_observed_val100_v1'


def export(a):
    from controlled_seed_extension_v1.workflow import model_config,result_roots
    plan,c,gate,panel,r,models=model_config(a.extension)
    roots=result_roots(a.extension,plan)
    require(len(panel['entries'])==100 and panel['total_r1_swaps']==33624,'Expected fixed observed100')
    out=Path(a.output).resolve();require(not out.exists(),'R1 export already exists; preserve it')
    out.mkdir(parents=True);payload=out/'payload';payload.mkdir()
    save(payload/'panel.json',panel);save(payload/'models_original.json',models)
    save(payload/'bootstrap_plan.json',load(Path(a.extension)/'tables/bootstrap_plan.json'))
    for mid in IDS:
        m,_=load_manifest(roots[mid],mid,panel)
        spec=next(s for s in models['models'] if s['id']==mid)
        require(m['model']==spec and m['checkpoint_sha256']==spec['checkpoint_sha256'] and sha(spec['checkpoint'])==spec['checkpoint_sha256'],'Original r1 checkpoint/model differs')
        destination=payload/'runs'/mid;destination.mkdir(parents=True)
        shutil.copyfile(roots[mid]/mid/'run_manifest.json',destination/'run_manifest.json')
        for e in panel['entries']:
            _,meta=load_pool(Path(plan['pools'])/(e['scene_id']+'.npz'))
            _,_,record=load_result(roots[mid],mid,e,meta,panel,m)
            require(record['result_source']=='fresh_exact_r1','Expected audited fresh r1')
            folder=destination/e['scene_id'];folder.mkdir()
            for name in ('gains.npz','result.json'):shutil.copyfile(roots[mid]/mid/e['scene_id']/name,folder/name)
    files={p.relative_to(payload).as_posix():sha(p) for p in sorted(payload.rglob('*')) if p.is_file()}
    save(payload/'manifest.json',signed(dict(protocol=PROTOCOL,models=IDS,panel_signature=panel['signature'],files=files,
        checkpoint_sha256={s['id']:s['checkpoint_sha256'] for s in models['models']},runtime=gate['runtime'],code_sha256=code_hashes())))
    archive=out/'val100_three_seed_r1_reference_v1.tar.gz'
    with tarfile.open(archive,'w:gz') as f:
        for p in sorted(payload.rglob('*')):
            if p.is_file():f.add(p,arcname=p.relative_to(payload).as_posix())
    print('Exported all 300 original r1 matrices; no inference/training.',flush=True)
    print('Archive:',archive,flush=True);print('SHA256:',sha(archive),flush=True)


def verify_reference(root):
    root=Path(root);m=checked(load(root/'manifest.json'))
    require(m['protocol']==PROTOCOL and m['models']==IDS and m['code_sha256']==code_hashes(),'Reference export/code differs')
    for name,h in m['files'].items():require(sha(relative_path(root,name))==h,'Original r1 file changed: '+name)
    return m


def unpack(archive,out):
    out=Path(out);require(not out.exists(),'Reference destination exists')
    with tarfile.open(archive) as f:
        members=f.getmembers();names=[m.name for m in members]
        require(all(m.isfile() for m in members) and len(names)==len(set(names)),'Unsafe reference members')
        paths=[relative_path(out,m.name) for m in members]
        require(shutil.disk_usage(out.parent).free>sum(m.size for m in members)+1024**3,'Reference extraction space insufficient')
        out.mkdir()
        for m,p in zip(members,paths):
            p.parent.mkdir(parents=True,exist_ok=True)
            with f.extractfile(m) as src,p.open('xb') as dst:shutil.copyfileobj(src,dst)
    return verify_reference(out)


def prepare(a):
    from new_log_seed_confirmation_v1.workflow import verify as verify_assets
    nc,assets,models=verify_assets(a.new_logs)
    require((Path(a.new_logs)/'run.exitcode').read_text().strip()=='0','Finish the new-log experiment first')
    root=Path(a.workspace).resolve();require(not root.exists(),'Workspace exists; use launcher to resume, do not prepare again')
    root.parent.mkdir(parents=True,exist_ok=True)
    require(shutil.disk_usage(root.parent).free>3*1024**3,'Need at least 3GiB free working space')
    root.mkdir();(root/'logs').mkdir()
    ref=unpack(a.archive,root/'r1_reference')
    previous=Path(a.previous);panel=validate_panel(previous/'panel/panel.json',previous/'pools')
    require(panel['signature']==ref['panel_signature']==assets['old_panel_signature'],'Wrong original100 Val panel')
    require(len(panel['entries'])==len({e['group'] for e in panel['entries']})==100,'Wrong original parent panel')
    require([s['id'] for s in models['models']]==IDS,'Three fixed model ids required')
    for spec in models['models']:require(spec['checkpoint_sha256']==ref['checkpoint_sha256'][spec['id']],'Checkpoint differs from original r1')
    save(root/'models.json',models)
    ms={mid:load_manifest(root/'r1_reference/runs',mid,panel)[0] for mid in IDS}
    for mid,m in ms.items():
        require(m['checkpoint_sha256']==ref['checkpoint_sha256'][mid] and m['code_sha256']==assets['source_sha256']
                and m['vae_sha256']==assets['vae_sha256'] and m['z_stats_sha256']==assets['z_stats_sha256'],'Original r1 source/shared weights differ')
        require(m['torch_version']==ref['runtime']['torch'] and m['numpy_version']==ref['runtime']['numpy']
                and m['runtime_gpu']==ref['runtime']['GPU'],'Original r1 runtime differs')
    for e in panel['entries']:
        _,meta=load_pool(previous/'pools'/(e['scene_id']+'.npz'))
        for mid in IDS:load_result(root/'r1_reference/runs',mid,e,meta,panel,ms[mid])
    groups=sorted(e['group'] for e in panel['entries']);bootstrap=load(root/'r1_reference/bootstrap_plan.json')
    require(bootstrap['groups']==groups and np.array_equal(np.array(bootstrap['draws']),np.random.default_rng(panel['selection_seed']).integers(0,100,(2000,100))),'Original bootstrap plan differs')
    r2=sum(math.comb(18,2)*math.comb(e['N']-18,2) for e in panel['entries'])
    require(r2==4620141 and sum(e['N']>=20 for e in panel['entries'])==96,'Expected 96 eligible scenes / 4620141 exact actions')
    contract=signed(dict(protocol=PROTOCOL,workspace=str(root),code_sha256=code_hashes(),
        new_logs=str(Path(a.new_logs).resolve()),new_logs_contract_signature=nc['signature'],reference_signature=ref['signature'],
        models_sha256=sha(root/'models.json'),panel=str((previous/'panel/panel.json').resolve()),pools=str((previous/'pools').resolve()),
        panel_sha256=sha(previous/'panel/panel.json'),panel_signature=panel['signature'],runtime=ref['runtime'],device='cuda:0',
        models=IDS,all_directions=[s+'->'+t for s,t in itertools.permutations(IDS,2)],r2_calls_per_model=r2,
        eligible_r2_scenes=96,structurally_ineligible_scenes=4,scene_order=[e['scene_id'] for e in panel['entries']],
        model_seed=panel['seed'],decision_epsilon_m=1e-5,
        exact_domain='lexicographic out pairs from S0, then lexicographic in pairs from full outside; canonical sorted final18',
        cumulative_oracle='G_le2=max(0, exact_r1_max, exact_r2_max); incremental=G_le2-G_le1',
        transfer_domain='exactly two disjoint replacements only; Top-ceil(5% shell), no source abstention; six directions',
        main_transfer=['top5_gain_m','top5_excess_over_uniform_m'],parallel_transfer=['top5_gain_over_J0','top5_excess_over_uniform_over_J0','spearman','scene_categories'],
        paired_comparison='r2 minus r1 on the identical96 r2-eligible scenes, U/E and normalized U/E',
        self_denominators='96 eligible primary; 100 scene secondary with four structural delta=0; report both',
        scene_weight='equal',bootstrap='Reuse original 2000 parent draws over100 groups; report eligible96 denominators; unadjusted descriptive95%',
        interpretation='Post-hoc supplementary diagnosis on observed100 Val parents; not unobserved confirmation; no retraining, cutoff, panel/seed cherry-picking or artificial delay.',
        row_resume='one complete outgoing pair row committed atomically; incomplete row recomputed; all committed rows hashed'))
    save(root/'contract.json',contract)
    print('Prepared: original100 Val parents, 96 r2-eligible; three frozen final checkpoints.',flush=True)
    print('New calls/model:',r2,'| all three:',r2*3,'| no retraining; no cutoff.',flush=True)
    print('Workspace:',root,flush=True)


def verify(root):
    root=Path(root).resolve();c=checked(load(root/'contract.json'))
    require(c['protocol']==PROTOCOL and c['workspace']==str(root) and c['code_sha256']==code_hashes(),'R2 contract/code changed')
    from new_log_seed_confirmation_v1.workflow import verify as verify_assets
    nc,assets,models=verify_assets(c['new_logs'])
    require(nc['signature']==c['new_logs_contract_signature'],'Frozen model deployment changed')
    require(sha(root/'models.json')==c['models_sha256'] and checked(load(root/'models.json'))==models,'Model configuration changed')
    ref=verify_reference(root/'r1_reference');require(ref['signature']==c['reference_signature'],'R1 reference changed')
    require(sha(c['panel'])==c['panel_sha256'],'Original100 panel changed')
    p=validate_panel(c['panel'],c['pools']);require(p['signature']==c['panel_signature'],'Panel signature changed')
    return c,p,models


def adapter(c,models,mid):
    import torch
    import pytorch_lightning as pl
    require(torch.cuda.is_available(),'GPU unavailable; no r2 worker started')
    runtime=c['runtime']
    require(torch.__version__==runtime['torch'] and np.__version__==runtime['numpy'] and torch.version.cuda==runtime['cuda_runtime']
            and pl.__version__==runtime['lightning'] and '.'.join(platform.python_version().split('.')[:2])==runtime['python_major_minor']
            and torch.cuda.get_device_name(0)==runtime['GPU'],'GPU/Python/torch/numpy/Lightning/CUDA differs')
    torch.set_num_threads(8);torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
    from ._engine.adapters import create_adapter
    model=create_adapter(next(s for s in models['models'] if s['id']==mid),c['device'],c['model_seed'])
    cfg=model.identity_info['config']
    require(cfg['USE_HISTORY'] is False and cfg['NUM_HEADS']==2 and cfg['use_z_norm'] is True,'Native config semantics changed')
    return model


def r1(root,c,p,mid,e,meta):
    m,_=load_manifest(root/'r1_reference/runs',mid,p)
    return load_result(root/'r1_reference/runs',mid,e,meta,p,m)


def old_replay(score,D1,j):
    from ._engine.inference import canonical_subset
    js=[float(score(tuple(range(18)))['J']) for _ in range(3)]
    require(np.isfinite(js).all() and min(js)>=0 and max(abs(x-j) for x in js)<=1e-5,'Original r1 baseline does not replay')
    tests=[]
    for o,i in sorted({(0,0),(17,D1.shape[1]-1),(8,D1.shape[1]//2)}):
        values=[float(score(canonical_subset(18,o,i))['J']) for _ in range(2)]
        require(np.isfinite(values).all() and min(values)>=0 and max(abs(x-(j-D1[o,i])) for x in values)<=1e-5,'Fixed original r1 action does not replay')
        tests.append(dict(out=o,in_column=i,J=values,reference_J=float(j-D1[o,i])))
    return dict(baseline_repeat_J=js,fixed_r1_actions=tests)


def replay_errors(replay,j):
    values=replay['baseline_repeat_J']
    require(len(values)==3 and np.isfinite(values).all() and min(values)>=0,'Invalid baseline replay record')
    errors=[abs(v-j) for v in values]
    require(len(replay['fixed_r1_actions'])==3,'Missing fixed r1 replay actions')
    for x in replay['fixed_r1_actions']:
        values=x['J']
        require(len(values)==2 and np.isfinite(values).all() and min(values)>=0 and np.isfinite(x['reference_J']),'Invalid r1 replay record')
        errors.extend(abs(v-x['reference_J']) for v in values)
    return errors


def binding(c,e,mid,j):
    return dict(contract_signature=c['signature'],model=mid,scene_id=e['scene_id'],pool_sha256=e['pool_sha256'],metadata_sha256=e['metadata_sha256'],baseline_ADE=j,N=e['N'],K=18)


def load_r2(root,c,mid,e,meta,j):
    folder=root/'runs'/mid/e['scene_id'];r=checked(load(folder/'result.json'))
    require(r['binding']==binding(c,e,mid,j) and r['status']=='complete','R2 completion provenance differs')
    op,ip=pairs(e['N']);expected=153*len(ip)
    require(r['exact_r2_subsets']==expected and r['numerical_epsilon_m']==1e-5,'R2 count/epsilon differs')
    audit=r['numerical_audit'];errors=replay_errors(audit['r1_replay'],j)
    require(np.isfinite(audit['maximum_error_m']) and 0<=audit['maximum_error_m']<=1e-5,'Invalid numerical audit error')
    if expected==0:
        require(r['structurally_no_r2'] and abs(max(errors)-audit['maximum_error_m'])<=1e-12,'Structural no-r2 record differs')
        return None,r
    require(sha(folder/'gains.npz')==r['gains_sha256'],'R2 matrix checksum differs')
    with np.load(folder/'gains.npz',allow_pickle=False) as z:
        require(np.array_equal(z['out_pairs'],op) and np.array_equal(z['in_pairs'],ip)
                and list(z['agent_tokens'].astype(str))==meta['agent_tokens'],'Exact-r2 token/pair domain differs')
        D=z['D2'].copy()
    require(D.shape==(153,len(ip)) and np.isfinite(D).all() and np.all(j-D>=-1e-5),'Invalid full r2 gains')
    require(not r['structurally_no_r2'] and len(audit['r2_repeats'])>=1,'R2 repeat audit failed')
    for x in audit['r2_repeats']:
        o,i=x['out_row'],x['in_column']
        require(0<=o<D.shape[0] and 0<=i<D.shape[1] and len(x['J'])==2 and np.isfinite(x['J']).all() and min(x['J'])>=0,'Invalid repeated r2 action')
        require(abs(x['stored_J']-(j-D[o,i]))<=1e-12,'Repeated r2 expected ADE differs')
        errors.extend(abs(float(v)-(j-D[o,i])) for v in x['J'])
    require(max(errors)<=1e-5 and abs(max(errors)-audit['maximum_error_m'])<=1e-12,'Repeated r2 action/error differs')
    return D,r


def benchmark(a):
    root=Path(a.workspace);c,p,models=verify(root);model=adapter(c,models,a.model)
    eligible=[e for e in p['entries'] if e['N']>=20]
    selected=[eligible[0],sorted(eligible,key=lambda e:(e['N'],e['scene_id']))[len(eligible)//2],max(eligible,key=lambda e:(e['N'],e['scene_id']))]
    selected=list({e['scene_id']:e for e in selected}.values());timings=[];records=[]
    for e in selected:
        arrays,meta=load_pool(Path(c['pools'])/(e['scene_id']+'.npz'));score=model.bind(arrays,meta)
        D1,j,_=r1(root,c,p,a.model,e,meta);replay=old_replay(score,D1,j)
        op,ip=pairs(e['N']);times=[]
        total=min(128,153*len(ip))
        for ix in range(total):
            o,i=divmod(ix,len(ip));start=time.perf_counter();v=float(score(subset(op[o],ip[i],e['N']))['J'])
            require(np.isfinite(v) and v>=0,'Benchmark nonfinite/negative ADE')
            seconds=time.perf_counter()-start
            if ix>=8:times.append(seconds)
        timings.extend(times);records.append(dict(scene_id=e['scene_id'],N=e['N'],measured_calls=len(times),mean_seconds_per_call=float(np.mean(times)),replay=replay))
    mean=float(np.mean(timings))
    save(root/'benchmark'/(a.model+'.json'),signed(dict(contract_signature=c['signature'],model=a.model,passed=True,records=records,
        mean_seconds_per_call=mean,estimated_hours_one_model=mean*c['r2_calls_per_model']/3600,estimated_hours_all_three=mean*c['r2_calls_per_model']*3/3600,
        note='Fixed rank actions; discarded measurements; rough throughput estimate, excludes startup/repeats/IO; no artificial delay.')))
    print(a.model,'benchmark passed | ~%.1fh/model, ~%.1fh/all-three'%(mean*c['r2_calls_per_model']/3600,mean*c['r2_calls_per_model']*3/3600),flush=True)


def infer(a):
    root=Path(a.workspace);c,p,models=verify(root)
    gate=checked(load(root/'benchmark'/(a.model+'.json')))
    require(gate['passed'] and gate['contract_signature']==c['signature'],'Missing bound GPU benchmark/replay')
    model=adapter(c,models,a.model)
    for number,e in enumerate(p['entries'],1):
        arrays,meta=load_pool(Path(c['pools'])/(e['scene_id']+'.npz'));score=model.bind(arrays,meta)
        D1,j,_=r1(root,c,p,a.model,e,meta);folder=root/'runs'/a.model/e['scene_id']
        if (folder/'result.json').exists():
            load_r2(root,c,a.model,e,meta,j);print(a.model,e['scene_id'],'resumed complete',flush=True);continue
        replay=old_replay(score,D1,j);op,ip=pairs(e['N']);count=153*len(ip)
        if count==0:
            save(folder/'result.json',signed(dict(status='complete',binding=binding(c,e,a.model,j),structurally_no_r2=True,exact_r2_subsets=0,numerical_epsilon_m=1e-5,
                numerical_audit=dict(r1_replay=replay,maximum_error_m=max(replay_errors(replay,j))))))
            print(a.model,e['scene_id'],'structurally no r2 N=19',flush=True);continue
        D,state=open_journal(folder,(153,len(ip)),binding(c,e,a.model,j))
        for row in range(state['rows_completed'],153):
            start=time.perf_counter();values=np.empty(len(ip),dtype=np.float64)
            for col,pair in enumerate(ip):
                val=float(score(subset(op[row],pair,e['N']))['J']);require(np.isfinite(val) and val>=0,'Nonfinite/negative r2 ADE')
                values[col]=j-val
            state=commit_row(folder,D,state,row,values,time.perf_counter()-start)
            if (row+1)%5==0 or row==152:
                speed=(row+1)*len(ip)/max(state['inference_seconds'],1e-9)
                print(a.model,'scene %s/100'%number,e['scene_id'],'out-pair rows %s/153'%(row+1),
                      'calls %s/%s'%((row+1)*len(ip),count),'%.1f calls/s'%speed,flush=True)
        audit=[];errors=replay_errors(replay,j)
        for ix in sorted({int(D.argmax()),int(D.argmin()),int(np.abs(D-1e-5).argmin())}):
            o,i=map(int,np.unravel_index(ix,D.shape));values=[float(score(subset(op[o],ip[i],e['N']))['J']) for _ in range(2)]
            require(np.isfinite(values).all() and min(values)>=0,'Nonfinite repeated r2')
            errors.extend(abs(v-(j-float(D[o,i]))) for v in values)
            audit.append(dict(out_row=o,in_column=i,J=values,stored_J=j-float(D[o,i])))
        require(max(errors)<=1e-5,'Repeated r2 inference mismatch; preserve partial data; do not relax epsilon')
        tmp=folder/'gains.tmp'
        with tmp.open('wb') as f:np.savez_compressed(f,D2=np.asarray(D),out_pairs=op,in_pairs=ip,agent_tokens=np.asarray(meta['agent_tokens'],dtype=str))
        tmp.replace(folder/'gains.npz')
        save(folder/'result.json',signed(dict(status='complete',binding=binding(c,e,a.model,j),exact_r2_subsets=count,structurally_no_r2=False,
            gains_sha256=sha(folder/'gains.npz'),numerical_epsilon_m=1e-5,inference_seconds=state['inference_seconds'],
            numerical_audit=dict(r1_replay=replay,r2_repeats=audit,maximum_error_m=max(errors)))))
        del D
        (folder/'D2.partial.npy').unlink()
        print(a.model,e['scene_id'],'complete exact_r2',count,flush=True)


def run(a):
    root=Path(a.workspace);c,p,_=verify(root)
    for mid in IDS:
        if not (root/'benchmark'/(mid+'.json')).exists():
            subprocess.run([sys.executable,'-u','-m','val_r2_three_seed_v1','worker','--workspace',str(root),'--model',mid,'--stage','benchmark'],check=True)
        else:
            gate=checked(load(root/'benchmark'/(mid+'.json')));require(gate['passed'] and gate['contract_signature']==c['signature'],'Previous benchmark changed')
    for mid in IDS:
        subprocess.run([sys.executable,'-u','-m','val_r2_three_seed_v1','worker','--workspace',str(root),'--model',mid,'--stage','infer'],check=True)
    summarize(root)


def self_values(D1,D2,j):
    g1=max(0.,float(D1.max()));raw=float(D2.max()) if D2 is not None else None
    g2=max(g1,raw if raw is not None else g1)
    return dict(baseline_ADE_m=j,G_le1_m=g1,G_le2_m=g2,additional_r2_m=g2-g1,
        G_le1_over_J0=g1/j if j>1e-5 else None,G_le2_over_J0=g2/j if j>1e-5 else None,
        additional_r2_over_J0=(g2-g1)/j if j>1e-5 else None,J_le1_m=j-g1,J_le2_m=j-g2,
        exact_r2_shell_max_gain_m=raw,r2_eligible=D2 is not None)


def summarize(root):
    root=Path(root);c,p,models=verify(root)
    if (root/'tables').exists():verify_tables(root,c);print('Existing tables verified; preserved.');return
    bootstrap=load(root/'r1_reference/bootstrap_plan.json');groups=bootstrap['groups'];draws=np.asarray(bootstrap['draws'],dtype=int)
    self_rows=[];r1rows=[];r2rows=[];paired=[];selected=[];inputs=[]
    for e in p['entries']:
        _,meta=load_pool(Path(c['pools'])/(e['scene_id']+'.npz'))
        cache={}
        for mid in IDS:
            D1,j,r=r1(root,c,p,mid,e,meta);D2,record=load_r2(root,c,mid,e,meta,j);cache[mid]=(D1,D2,j)
            self_rows.append(dict(scene_id=e['scene_id'],group=e['group'],model=mid,**self_values(D1,D2,j)))
            inputs.append(dict(scene_id=e['scene_id'],model=mid,result_sha256=sha(root/'runs'/mid/e['scene_id']/'result.json'),r1_gains_sha256=r['gains_sha256'],r2_gains_sha256=record.get('gains_sha256')))
        if e['N']==19:continue
        op,ip=pairs(e['N'])
        for source,target in itertools.permutations(IDS,2):
            A1,A2,ja=cache[source];B1,B2,jb=cache[target]
            selection1,detail1=top_actions(A1);selection2,detail2=top_actions(A2)
            one=dict(scene_id=e['scene_id'],group=e['group'],source=source,target=target,**detail1,**scene_metrics(A1,B1,ja,jb,selection1,1e-5))
            two=dict(scene_id=e['scene_id'],group=e['group'],source=source,target=target,**detail2,**scene_metrics(A2,B2,ja,jb,selection2,1e-5))
            for row in (one,two):
                row['source_baseline_ADE_m']=ja;row['target_baseline_ADE_m']=jb
                row['uniform_gain_over_J0']=row['uniform_gain_m']/jb if jb>1e-5 else None
            one['exact_shell_actions']=A1.size;two['exact_shell_actions']=A2.size
            r1rows.append(one);r2rows.append(two)
            delta=dict(scene_id=e['scene_id'],group=e['group'],source=source,target=target)
            for k in ('top5_gain_m','top5_excess_over_uniform_m','top5_gain_over_J0','top5_excess_over_uniform_over_J0'):
                delta[k]=two[k]-one[k] if one[k] is not None and two[k] is not None else None
            paired.append(delta)
            for rank,ix in enumerate(selection2,1):
                o,i=map(int,np.unravel_index(ix,A2.shape))
                selected.append(dict(scene_id=e['scene_id'],source=source,target=target,source_order=rank,
                    out_tokens='|'.join(meta['agent_tokens'][int(x)] for x in op[o]),in_tokens='|'.join(meta['agent_tokens'][int(x)] for x in ip[i]),
                    source_gain_m=float(A2[o,i]),target_gain_m=float(B2[o,i])))
    summary=dict(status='complete',protocol=PROTOCOL,contract_signature=c['signature'],models=IDS,panel_scenes=100,
        r2_eligible_scenes=96,structurally_no_r2_scenes=4,exact_r2_calls_per_model=c['r2_calls_per_model'],total_new_r2_calls=3*c['r2_calls_per_model'],
        directions={},self_headroom={},interpretation=c['interpretation'],
        limitations=['Cumulative G_le2 includes baseline and r1, so incremental>=0 by construction, not proof of causal interaction or agent value.',
                     'Transfer uses EXACT r2 shell only, not cumulative r<=2; compare r1 on identical96 scenes.',
                     'Observed100 parents; post-hoc supplementary analysis; no pooling with new20 as confirmatory evidence.',
                     'Three seeds share architecture, training samples and frozen VAE; six directions not independent.',
                     'Oracle source ranks depend on future labels; not deployable selector; unadjusted descriptive95% intervals.'])
    keys=('baseline_ADE_m','G_le1_m','G_le2_m','additional_r2_m','G_le1_over_J0','G_le2_over_J0','additional_r2_over_J0','J_le1_m','J_le2_m','exact_r2_shell_max_gain_m')
    for mid in IDS:
        allrows=[r for r in self_rows if r['model']==mid];eligible=[r for r in allrows if r['r2_eligible']]
        summary['self_headroom'][mid]=dict(all100={k:cluster_mean(allrows,k,groups,draws) for k in keys},eligible96={k:cluster_mean(eligible,k,groups,draws) for k in keys},
            additional_gt_epsilon_scenes=sum(r['additional_r2_m']>1e-5 for r in eligible),median_additional_r2_m=float(np.median([r['additional_r2_m'] for r in eligible])))
    for source,target in itertools.permutations(IDS,2):
        key=source+'->'+target
        two=[r for r in r2rows if r['source']==source and r['target']==target];one=[r for r in r1rows if r['source']==source and r['target']==target];d=[r for r in paired if r['source']==source and r['target']==target]
        summary['directions'][key]=dict(exact_r2=direction_summary(two,groups,draws),r1_same96=direction_summary(one,groups,draws),
            structural_exclusions_from100=4,paired_r2_minus_r1={k:cluster_mean(d,k,groups,draws) for k in ('top5_gain_m','top5_excess_over_uniform_m','top5_gain_over_J0','top5_excess_over_uniform_over_J0')})
        for name,rows in (('exact_r2',two),('r1_same96',one)):
            for metric in ('uniform_gain_m','uniform_gain_over_J0'):
                summary['directions'][key][name]['measures'][metric]=cluster_mean(rows,metric,groups,draws)
    out=root/'tables.partial';out.mkdir(exist_ok=True)
    save(out/'summary.json',summary);save(out/'bootstrap_plan.json',bootstrap);save(out/'input_audit.json',inputs)
    write_csv(out/'self_headroom_per_scene.csv',self_rows);write_csv(out/'r2_transfer_per_scene.csv',r2rows);write_csv(out/'r1_transfer_same96.csv',r1rows);write_csv(out/'paired_r2_minus_r1.csv',paired);write_csv(out/'selected_r2_top5_actions.csv',selected)
    table=[]
    for direction,d in summary['directions'].items():
        for kind in ('exact_r2','r1_same96','paired_r2_minus_r1'):
            metrics=d[kind]['measures'] if kind!='paired_r2_minus_r1' else d[kind]
            for name,x in metrics.items():
                ci=x['descriptive_recording_bootstrap_ci95'];table.append(dict(direction=direction,comparison=kind,measure=name,mean=x['mean'],ci95_low=ci[0] if ci else None,ci95_high=ci[1] if ci else None,valid_scenes=x['valid_scenes']))
    write_csv(out/'transfer_summary.csv',table)
    save(out/'completion.json',signed(dict(contract_signature=c['signature'],files={p.name:sha(p) for p in out.iterdir() if p.is_file() and p.name!='completion.json'})))
    out.rename(root/'tables');print('All three models and six exact-r2 directions complete. Summary:',root/'tables/summary.json',flush=True)


def verify_tables(root,c):
    record=checked(load(root/'tables/completion.json'));require(record['contract_signature']==c['signature'],'Final tables contract differs')
    for name,h in record['files'].items():require(sha(root/'tables'/name)==h,'Published table changed: '+name)


def status(a):
    root=Path(a.workspace);c,p,_=verify(root)
    for mid in IDS:
        complete=eligible_done=calls=0
        for e in p['entries']:
            folder=root/'runs'/mid/e['scene_id']
            if (folder/'result.json').exists():
                _,meta=load_pool(Path(c['pools'])/(e['scene_id']+'.npz'));_,j,_=r1(root,c,p,mid,e,meta)
                D,r=load_r2(root,c,mid,e,meta,j);complete+=1;eligible_done+=int(D is not None);calls+=r['exact_r2_subsets']
            elif (folder/'progress.json').exists():
                progress=checked(load(folder/'progress.json'));_,meta=load_pool(Path(c['pools'])/(e['scene_id']+'.npz'));_,j,_=r1(root,c,p,mid,e,meta)
                require(progress['binding']==binding(c,e,mid,j) and progress['shape']==[153,len(pairs(e['N'])[1])],'Progress provenance/domain differs')
                D,state=open_journal(folder,tuple(progress['shape']),binding(c,e,mid,j),readonly=True);calls+=state['rows_completed']*state['shape'][1];del D
                print(mid,'current scene',e['scene_id'],'rows %s/153'%state['rows_completed'],flush=True)
        print(mid,'verified scenes %s/100 (r2 %s/96)'%(complete,eligible_done),'calls %s/%s'%(calls,c['r2_calls_per_model']),flush=True)
    if (root/'tables').exists():verify_tables(root,c);print('Six-direction tables verified complete.')
    print('Status reflects committed results, not process liveness.',flush=True)


def backup(a):
    root=Path(a.workspace).resolve();c,p,_=verify(root);verify_tables(root,c)
    require((root/'logs/run.exitcode').read_text().strip()=='0','Pipeline has not finished successfully')
    output=Path(a.output).resolve();require(not output.exists() and root not in output.parents,'Backup exists or overlaps workspace')
    # Include the reference matrices and numerical pools, but no large raw Val DBs or duplicated weights.
    tmp=output.with_suffix(output.suffix+'.partial')
    with tarfile.open(tmp,'w:gz') as archive:
        for path in sorted(root.rglob('*')):
            if path.is_file() and path.name not in ('D2.partial.npy',) and not path.name.endswith('.lock'):
                archive.add(path,arcname=root.name+'/'+path.relative_to(root).as_posix())
        archive.add(c['panel'],arcname=root.name+'/panel/panel.json')
        for e in p['entries']:
            path=Path(c['pools'])/(e['scene_id']+'.npz')
            for item in (path,path.with_suffix('.json')):
                archive.add(item,arcname=root.name+'/pools/'+item.name)
    tmp.replace(output)
    print('Backup:',output,flush=True);print('SHA256:',sha(output),flush=True)
