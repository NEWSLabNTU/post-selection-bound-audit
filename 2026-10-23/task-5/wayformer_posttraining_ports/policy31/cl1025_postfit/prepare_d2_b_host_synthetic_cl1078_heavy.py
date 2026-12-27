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
    sys.path.insert(0,str(RUNTIME))
    from d2_lib import COMPONENT,SYS,SYS_S,THETA,indep_agg,load_frozen,rebuild_actions
    import math
    C,LB,RP,shas=load_frozen(str(RUNTIME))
    import csv, importlib, torch, numpy
    import d2_b_entry, d2_dayseries_b, d2_compare, d2_f1, run_d2_b_chain_cl1044, timed_d2_b_host_cl1044
    rel='policy31/features_v1.py'
    feature_module=importlib.import_module('policy31.features_v1')
    path=(RUNTIME/rel).resolve()
    if Path(feature_module.__file__).resolve()!=path:
        raise RuntimeError('loaded feature module path differs')
    checked(path,manifest[rel],rel)
    print('CL1075_DRY_FEATURE_MODULE',str(path),'expected',manifest[rel],'observed',digest(path),flush=True)
    for f,names in [('x_oi.npy',feature_module.X_OI_NAMES),('x_o.npy',feature_module.X_O_NAMES)]:
        observed=len(names); expected=m[f]['shape'][1]
        print('CL1075_DRY_FEATURE_COLUMNS',f,'expected',expected,'observed',observed,flush=True)
        if observed!=expected:raise ValueError('feature column count mismatch: '+f)
    sys.modules['policy31.cl1012_r1.features_v1']=feature_module
    for n,h in shas.items():
        want=code[n.replace('.','/')+'.py']
        print('CL1075_DRY_LOADED',n,'expected',want,'observed',h,flush=True)
        if h!=want:raise ValueError('loaded module SHA mismatch: '+n)
    print('CL1075_DRY_IMPORTS', 'expected numpy and torch importable', 'observed',numpy.__version__,torch.__version__,flush=True)
    if os.environ.get('CL1075_DRY_RUN')=='1':
        keys=d2_b_entry.KEYS
        files={'stat_inference':stats,'delta_lock':delta,'features/MANIFEST.json':FEATURES/'MANIFEST.json',
               'folds.csv':FEATURES.parent/'folds.csv'}
        for k in keys[5:]:
            folder,name=k.split('/')
            files[k]=(actions if folder=='actions' else select)/name
        for k,v in files.items():
            exists=v.is_file()
            print('CL1075_DRY_PATH',k,str(v),'expected file=True observed',exists,flush=True)
            if not exists:raise FileNotFoundError(v)
        for folder in ('actions','selection'):
            n=sum(k.startswith(folder+'/') and v.is_file() for k,v in files.items())
            print('CL1075_DRY_BOUND_COUNT',folder,'expected 6 observed',n,flush=True)
            if n!=6:raise ValueError('bound file count mismatch')
        actual={p.relative_to(RUNTIME).as_posix() for sub in ('policy31','wfledger')
                for p in (RUNTIME/sub).rglob('*.py') if p.is_file()}
        if (RUNTIME/'score_store.py').is_file():actual.add('score_store.py')
        print('CL1075_DRY_INVENTORY', 'expected',len(code),'observed',len(actual),'difference',sorted(set(code)^actual),flush=True)
        if set(code)!=actual:raise ValueError('bound runtime module inventory mismatch')
        RP.load_stat_inference(str(stats))
        print('CL1075_DRY_STAT_MODULE expected loadable observed loaded',flush=True)
        with (FEATURES/'eval_windows.csv').open(encoding='utf8',newline='') as f:
            table=csv.DictReader(f)
            wanted={'vehicle_day','city_stratum'}
            print('CL1075_DRY_EVAL_HEADER','expected subset',sorted(wanted),'observed',table.fieldnames,flush=True)
            if not wanted.issubset(table.fieldnames or []):raise ValueError('feature column mismatch')
            city={}
            window_count=0
            for rec in table:
                window_count+=1
                day,stratum=rec['vehicle_day'],rec['city_stratum']
                if city.setdefault(day,stratum)!=stratum:raise ValueError('multiple strata for a vehicle-day')
        absent=not root.exists()
        print('CL1075_DRY_FRESH',str(root),'expected absent=True observed',absent,flush=True)
        if not absent:raise FileExistsError(root)
        dev=C.Dev(str(FEATURES),verify=True,load_x=False)
        print('CL1075_DRY_FEATURE_LOAD', 'expected CSV windows',window_count,'observed',dev.n,flush=True)
        if dev.n!=window_count:raise ValueError('eval CSV window count mismatch')
        for pol,fam in [('P_del','del'),('G_direct','swap')]:
            for seed in SYS:
                name=f'{pol}_s{seed}.csv'
                ac=rebuild_actions(C,dev,str(actions/name),fam)
                print('CL1075_DRY_ACTION_REBUILD',name,'expected row count',dev.n,'observed',len(ac.g),flush=True)
                if len(ac.g)!=dev.n:raise ValueError('action row count mismatch')
        print('CL1075_DRY_PASS no label table opened',flush=True)
        return 0
    root.mkdir(exist_ok=False)
    LB.make_synthetic(str(FEATURES),str(lab),'heavy',966)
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
    shell=Path(__file__).with_name('run_d2_b_chain_cl1044.py')
    return subprocess.call([sys.executable,'-B',str(shell),'--mode','host-synthetic','--code',str(RUNTIME),
        '--config',str(con),'--config-sha',digest(con),'--features',str(FEATURES),'--labels',str(lab),
        '--actions-dir',str(actions),'--selection-dir',str(select),'--reference',str(ref),
        '--stat-inference',str(stats),'--delta-lock',str(delta),'--out',str(root/'day'),
        '--f1-out',str(root/'day_f1')])
if __name__=='__main__':sys.exit(main())
