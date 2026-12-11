"""DRAFT: build isolated synthetic inputs, never production freezes or predictions."""
from pathlib import Path
import base64,copy,csv,hashlib,importlib.util,io,json,math,multiprocessing,os,shutil,sys,tarfile,time,traceback
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT/'candidate'),str(ROOT)]
from p14_common import approval,install_io_guard,enforce_resources,write_new,digest,load
from p14_roles import FullRoles
import cl286_analysis as AN
from cl286_roles import Roles
from cl286_preflight import training_epoch_check
from cl286_runtime import csv_rows,save_new
def base_config(case):
    a,plan=approval();cfg=copy.deepcopy(load(ROOT/'production_config.json'))
    cfg['launch']['work']=str(case);cfg['paths']['run']=str(case/'truth_run_01')
    cfg['p14']=dict(case=case.name,prediction_data=cfg['paths']['data'],reference_fixture=plan['small_reference_root'])
    cfg['paths']['data']=str(case/'data');cfg['training_watch']=a['training_watch']
    enforce_resources(cfg);return cfg
def save_t1(roles,windows,dest):
    rows=list(csv_rows(windows))
    for r in rows:
        r['H_w_mm']=float(r['H_w_mm']);r['max_G_del_mm']=max(0.,float(r['max_G_del_mm'])) if int(r['L_w']) else 0.
    h=roles.D.agg(roles.ES,rows,'H_w_mm')['total'];hd=roles.D.agg(roles.ES,rows,'max_G_del_mm')['total']
    save_new(dest,'item,metric,stratum,stat,value\nH (oracle headroom),Top-1 ADE,all,day-equal mean,'+str(h)+'\nH^del (policy-legal deletion oracle),Top-1 ADE,all,day-equal mean,'+str(hd)+'\n')
def synthetic_u32(roles,seed,actions,windows,dest):
    import numpy as np
    roster={r['window_id']:r for r in csv_rows(windows)};values=[];support=[]
    for wid,group in roles.D.iter_action_groups(str(actions)):
        w=roster[wid];L=int(w['L_w']);k=int(w['n_occ'])
        if L<32:continue
        swaps=[r for r in group if int(r['a_type'])==2]
        candidates=sorted({r['i_id'] for r in swaps},key=lambda s:s.encode('utf-8'));assert len(candidates)==L
        grid={(int(r['o_slot']),r['i_id']):float(r['D_mm']) for r in swaps};assert len(grid)==k*L
        seed_bytes=hashlib.sha256((seed+'\0'+wid+'\0P14_SYNTHETIC_U32_v1').encode()).digest()
        rng=np.random.default_rng(int.from_bytes(seed_bytes[:8],'little'));draws=[]
        for repeat in range(200):
            selected=[candidates[i] for i in rng.choice(L,32,replace=False)]
            draws.append(max(0.,max(grid[o,c] for o in range(1,k+1) for c in selected)))
        values.append(dict(w,H32=math.fsum(draws)/200));support.append(wid)
    assert support,'N requires nonempty common support'
    mean=roles.D.agg(roles.ES,values,'H32')['total']
    save_new(dest,'item,stratum,metric,stat,value,n_windows\ncommon support (L_w >= 32): H^(n),n=32,Top-1 ADE,day-equal mean,'+str(mean)+','+str(len(support))+'\n')
    write_new(dest.with_suffix('.identity.json'),dict(seed=seed,support=sorted(support,key=AN.utf8),replicates=200,candidates_per_draw=32,all_occupied_slots=True,seed_rule='first 8 SHA256 bytes little-endian of seed NUL window_id NUL P14_SYNTHETIC_U32_v1; synthetic-only predeclared RNG, not a reproduction of historical CL155 RNG',source_actions_sha256=digest(actions)))
def baseline_worker(case_string,seed):
    case=Path(case_string);install_io_guard(case);cfg=base_config(case);binding=load(ROOT/'production_binding.json');roles=FullRoles(cfg,binding)
    import h5py
    h5py.File=lambda *a,**k:(_ for _ in ()).throw(RuntimeError('real HDF5 forbidden'))
    out=case/'originals'/seed;out.mkdir(parents=True,exist_ok=False)
    teacher=roles.factory(*roles.open_args(seed))
    try:roles.SC.score_ledger(roles.seed(seed)['ledger'],roles.cache,teacher,roles.paths['scorer'],str(out/'scoring'))
    finally:teacher.f.close()
    actions=out/'scoring/actions.csv';windows=out/'scoring/windows.csv'
    expected={wid:(r['vehicle_day'],r['recording_id'],int(r['L_w']),int(r['n_occ'])) for wid,r in roles.roster(seed).items()}
    actual={r['window_id']:(r['vehicle_day'],r['recording_id'],int(r['L_w']),int(r['n_occ'])) for r in csv_rows(windows)};assert expected==actual
    save_t1(roles,windows,out/'T1_B1.csv');synthetic_u32(roles,seed,actions,windows,out/'U32.csv')
    save_new(out/'expected.txt',''.join(digest(p)+'  '+str(p)+'\n' for p in (actions,windows)))
    write_new(out/'DONE.json',dict(seed=seed,actions=str(actions),windows=str(windows),t1=str(out/'T1_B1.csv'),u32=str(out/'U32.csv'),expected=str(out/'expected.txt')))
def monitored(target,args,cfg,label):
    ctx=multiprocessing.get_context('spawn');p=ctx.Process(target=target,args=args);p.start();history=[]
    try:
        while p.is_alive():
            history.append(training_epoch_check(cfg));p.join(timeout=5)
        if p.exitcode!=0:raise RuntimeError(label+' child rc='+str(p.exitcode))
    except BaseException:
        if p.is_alive():p.terminate()
        p.join();raise
    finally:write_new(ROOT/'preparation_records'/(label+'.monitor.json'),dict(pid=p.pid,rc=p.exitcode,checks=history,scope='only this newly created synthetic preparation child can be terminated; never a training process'))
def build_full(case):
    cfg=base_config(case);binding=copy.deepcopy(load(ROOT/'production_binding.json'));replacements={}
    for seed in AN.SEEDS:monitored(baseline_worker,(str(case),seed),cfg,'N_baseline_'+seed)
    roles=FullRoles(cfg,binding)
    for seed in AN.SEEDS:
        row=load(case/'originals'/seed/'DONE.json');src=binding['seeds'][seed]
        for field in ('actions','windows','t1','u32'):
            replacements[src[field]]=row[field];src[field]=row[field]
        src['support_windows']=src['windows']
        for field in ('actions','windows'):src[field+'_spec']='list::'+row['expected']+'::'+src[field]
        binding['files']['p14_'+seed+'_expected']=dict(path=row['expected'],sha256=digest(row['expected']))
        for field in cfg['input_sha256'][seed]:cfg['input_sha256'][seed][field]=digest(src[field])
    pairs=case/'pairs';pairs.mkdir()
    for key,(s,t) in zip(('p12','p13','p23'),[(0,1),(0,2),(1,2)]):
        a,b=(binding['seeds'][AN.SEEDS[i]] for i in (s,t));rows,_=roles.X.process(a['actions'],b['actions'],roles.X.read_windows(a['windows']),roles.X.read_windows(b['windows']))
        path=pairs/(key+'.csv');roles.X.write_csv(str(path),rows,roles.X.WINDOW_COLUMNS);replacements[binding[key]]=str(path);binding[key]=str(path);cfg['input_sha256'][key]=digest(path)
    for item in binding['files'].values():
        if item['path'] in replacements:item['path']=replacements[item['path']];item['sha256']=digest(item['path'])
    cfg['p14']['amplitudes']=roles.F.AMPS
    return cfg,binding
def build_small(case):
    prod=base_config(case);real=load(ROOT/'production_config.json')
    aliases={'cl131_post_seed2_tools/tools':real['paths']['cl131_root'],'cl152_seed2_oracle_descriptives/cl152_desc.py':real['paths']['desc'],'cl167_seed3_scoring_and_descriptives/cl167_wrap.py':real['paths']['desc_wrap'],'cl162_policy_pipeline_code/code/inputs/stat_inference.py':real['paths']['stat'],'cl100_f3_scorer':real['paths']['scorer'],'stageB/code/cl286_forward.py':real['paths']['forward']}
    for rel,target in aliases.items():
        p=case/rel;p.parent.mkdir(parents=True,exist_ok=True);p.symlink_to(target,target_is_directory=Path(target).is_dir())
    os.environ['CL286_CROSS_SCORER']=real['paths']['cross_scorer']
    import fixture_distinct_scorers as F
    F.HERE=ROOT/'candidate';F.TASK=case;F.WORKSPACE=case
    original=F.Roles
    def canonical(cfg,binding):
        for k in ('cl131_root','forward','desc','desc_wrap','wrap','cross','stat','cross_desc','cross_stat','scorer','cross_scorer'):cfg['paths'][k]=real['paths'][k]
        cfg['dependencies']={cfg['paths'][k]:digest(cfg['paths'][k]) for k in ('desc','cross','stat','forward')}
        return original(cfg,binding)
    F.Roles=canonical;inputs=case/'inputs';inputs.mkdir()
    try:_,cfg,binding=F.make_inputs(inputs,'success')
    finally:F.Roles=original
    cfg['launch']=prod['launch'];cfg['desktop']=prod['desktop'];cfg['transport']=prod['transport'];cfg['training_watch']=prod['training_watch'];cfg['free_bytes']=prod['free_bytes'];cfg['paths']['run']=prod['paths']['run'];cfg['p14']=prod['p14']
    cfg['p14']['amplitudes']=original(cfg,binding).F.AMPS
    return cfg,binding
def publish_case(case,cfg,binding):
    code=case/'amendment04';code.mkdir()
    for source in (ROOT/'candidate').rglob('*'):
        if source.is_file() and source.name not in ('config.json','manifest.json'):
            dest=code/source.relative_to(ROOT/'candidate');dest.parent.mkdir(parents=True,exist_ok=True)
            with dest.open('xb') as f:f.write(source.read_bytes())
    write_new(code/'config.json',cfg);manifest={p.relative_to(code).as_posix():digest(p) for p in sorted(code.rglob('*')) if p.is_file()};write_new(code/'manifest.json',manifest)
    tarpath=case/'amendment04_deploy.tar'
    with tarfile.open(tarpath,'x') as tar:
        for p in sorted(code.rglob('*')):
            if p.is_file():tar.add(p,arcname=p.relative_to(code).as_posix())
    freeze=case/'CODE_FREEZE_CL286_AMENDMENT_04.md';save_new(freeze,'SYNTHETIC P14 FIXTURE ONLY; NOT A PRODUCTION FREEZE\n```json\n'+json.dumps(dict(manifest_sha256=digest(code/'manifest.json'),package_sha256=digest(tarpath)))+'\n```\n')
    binding['freeze_sha256']=digest(freeze);write_new(case/'fixture_bindings.json',binding)
    for p in ROOT.glob('*.py'):
        if p.name!='p14_prepare_remote.py':
            with (case/p.name).open('xb') as f:f.write(p.read_bytes())
    save_new(case/'SYNTHETIC_NOT_RESULTS.txt','Synthetic P14 case '+case.name+'; no development HDF5 opens.\n')
    save_new(case/'REPORT_CL286.md','# P14 isolated synthetic report\n')
    members={p.relative_to(case).as_posix():p.read_bytes() for p in code.rglob('*') if p.is_file()}
    for name in ('CODE_FREEZE_CL286_AMENDMENT_04.md','REPORT_CL286.md'):members[name]=(case/name).read_bytes()
    stream=io.BytesIO()
    with tarfile.open(fileobj=stream,mode='w') as tar:
        for name,raw in sorted(members.items()):
            item=tarfile.TarInfo(name);item.size=len(raw);tar.addfile(item,io.BytesIO(raw))
    data=stream.getvalue();identity=dict(case=case.name,root=str(case),freeze_sha256=digest(freeze),bindings_sha256=digest(case/'fixture_bindings.json'),bindings_path=str(case/'fixture_bindings.json'),archive_sha256=hashlib.sha256(data).hexdigest(),members={n:hashlib.sha256(v).hexdigest() for n,v in members.items()})
    write_new(case/'PREPARED.json',identity);print('P14_PREPARED '+json.dumps(dict(identity,archive_base64=base64.b64encode(data).decode())),flush=True)
def main():
    approval(starting=True);install_io_guard(ROOT);prod=base_config(ROOT/'N');(ROOT/'preparation_records').mkdir();cases=ROOT/'cases';cases.mkdir()
    for name in ('N','F1','F2'):
        case=cases/name;case.mkdir();(case/'data').mkdir()
        # cfg paths and prediction data are finalized independently in each case.
        cfg,binding=build_full(case) if name=='N' else build_small(case)
        enforce_resources(cfg);publish_case(case,cfg,binding)
if __name__=='__main__':main()
