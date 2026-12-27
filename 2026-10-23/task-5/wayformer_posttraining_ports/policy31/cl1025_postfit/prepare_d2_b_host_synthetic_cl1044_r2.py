"""CL1039 stage 2 only: synthesize targets from verified Wayformer features after fit exit0."""
import argparse, json, os, shutil, subprocess, sys
from pathlib import Path
from d2_b_entry import OUT,RUNTIME,FEATURES,FORMAL,HOME,DELTA_SHA,FEATURE_SHA,checked,expected_paths,digest
from types import SimpleNamespace

RUNTIME_MANIFEST_SHA='cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49'
def main():
    q=argparse.ArgumentParser()
    q.add_argument('--fresh',required=True)
    q.add_argument('--delta-lock',required=True)
    a=q.parse_args()
    if 'CL162_REAL_LABEL_UNLOCK' in os.environ:raise PermissionError('no unlock in rehearsal')
    if json.loads((HOME/'wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json').read_bytes())['returncode']!=0:
        raise RuntimeError('CL1019 fit has not exited zero')
    own=FORMAL/'fits/own_base'
    root=Path(a.fresh).resolve()
    if root.parent!=OUT or not root.name.startswith('cl1039_b_synth_'):
        raise ValueError('one fresh task-specific root required')
    checked(FEATURES/'MANIFEST.json',FEATURE_SHA,'feature manifest')
    delta=Path(a.delta_lock).resolve(strict=True)
    if not delta.is_relative_to(OUT):raise ValueError('delta outside task')
    checked(delta,DELTA_SHA,'delta')
    mf=RUNTIME/'RUNTIME_SHA256.txt'
    checked(mf,RUNTIME_MANIFEST_SHA,'runtime manifest')
    manifest={name:h for h,name in (x.split('  ',1) for x in mf.read_text(encoding='utf8').splitlines())}
    for name,h in manifest.items():
        p=(RUNTIME/name).resolve()
        if not p.is_relative_to(RUNTIME):raise ValueError('manifest path outside runtime')
        checked(p,h,name)
    code={n:h for n,h in manifest.items() if n.endswith('.py') and
          (n.startswith(('policy31/','wfledger/')) or n=='score_store.py')}
    lab,ref=root/'synth_table',root/'reference.json'
    actions,select=own/'actions',own/'selection'
    stats=RUNTIME/'inputs/stat_inference.py'
    m=json.loads((FEATURES/'MANIFEST.json').read_bytes())
    n_eval=int(m['x_o.npy']['shape'][0])
    n_oi=int(m['x_oi.npy']['shape'][0])
    estimate=(1<<30)+256*(n_oi+n_eval)
    available=shutil.disk_usage(Path('/home')).free
    print('CL1044_HOME_FREE_BYTES',available,'ESTIMATE_BYTES',estimate,flush=True)
    if available<estimate:raise OSError('estimated rehearsal writes exceed /home free space')
    root.mkdir(exist_ok=False)
    sys.path.insert(0,str(RUNTIME))
    from d2_lib import COMPONENT,SYS,SYS_S,THETA,indep_agg,load_frozen,rebuild_actions
    import math
    C,LB,_,_=load_frozen(str(RUNTIME))
    LB.make_synthetic(str(FEATURES),str(lab),'noise',966)
    dev=C.Dev(str(FEATURES),verify=True,load_x=False)
    y=LB.open_label_table(str(lab),str(FEATURES),real_unlock=None)
    assert y['header']['synthetic'] is True
    doc={'SYNTHETIC_REHEARSAL_REFERENCE':'CL1039, no real targets','policies':{},'theta':{}}
    for th,pol,fam,key in THETA:
        p=doc['policies'].setdefault(pol,{'per_system':{},'mean_of_systems':{}})
        vs=[]
        for i,s in enumerate(SYS):
            ac=rebuild_actions(C,dev,str(actions/f'{pol}_s{s}.csv'),fam)
            v,_=indep_agg(dev,C.components(dev,y,i,ac)[COMPONENT[key]])
            p['per_system'].setdefault(SYS_S[i],{})[key]={'value':v}
            vs.append(v)
        pt={'value':math.fsum(vs)/len(vs)}
        doc['theta'][th]=pt
        p['mean_of_systems'][key]=pt
    with ref.open('x',encoding='utf8') as f:json.dump(doc,f,allow_nan=False,sort_keys=True)
    paths=expected_paths(SimpleNamespace(features=FEATURES,labels=lab,reference=ref,
                stat_inference=stats,delta_lock=delta,actions_dir=actions,selection_dir=select))
    con=root/'config.json'
    with con.open('x',encoding='utf8') as f:
        json.dump({'mode':'host-synthetic','files':{n:digest(p) for n,p in paths.items()},'code':code},f,sort_keys=True)
    print('CL1039_HOST_SYNTHETIC_CONFIG',con,digest(con),flush=True)
    timer=Path(__file__).with_name('timed_d2_b_host_cl1044.py')
    return subprocess.call([sys.executable,'-B',str(timer),'--mode','host-synthetic','--code',str(RUNTIME),
        '--config',str(con),'--config-sha',digest(con),'--features',str(FEATURES),'--labels',str(lab),
        '--actions-dir',str(actions),'--selection-dir',str(select),'--reference',str(ref),
        '--stat-inference',str(stats),'--delta-lock',str(delta),'--out',str(root/'day'),
        '--f1-out',str(root/'day_f1')])
if __name__=='__main__':sys.exit(main())
