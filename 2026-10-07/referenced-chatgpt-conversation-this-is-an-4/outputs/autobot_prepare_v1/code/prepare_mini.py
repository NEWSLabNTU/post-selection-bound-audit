"""CPU-only mini certification/conversion/cache preparation. Never trains or scores a model."""
import os,sys,json,csv,time,hashlib,subprocess,pickle,sqlite3,copy,types,gc
from pathlib import Path
O=Path('/root/autodl-tmp/autobot_prepare_v1');R=Path('/root/autodl-tmp/autobot_cert_v1/repos')
PY='/root/miniconda3/envs/autobot_v1/bin/python'
os.environ['CUDA_VISIBLE_DEVICES']='';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
sys.dont_write_bytecode=True
def load(name):return json.loads((O/'manifests'/name).read_text())
def save(p,v):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix('.tmp');q.write_text(json.dumps(v,indent=1,ensure_ascii=False));q.replace(p)
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(8<<20),b''):h.update(b)
    return h.hexdigest()
def setup():
    import numpy as np,torch
    from omegaconf import OmegaConf
    from metadrive.scenario import ScenarioDescription as SD
    from scenarionet.common_utils import save_summary_and_mapping
    # Same scoped import adapter certified on the GPU host; no repository edits.
    m=types.ModuleType('unitraj.datasets');m.__path__=[str(R/'UniTraj/unitraj/datasets')];sys.modules['unitraj.datasets']=m
    from unitraj.datasets.autobot_dataset import AutoBotDataset
    cfg=OmegaConf.load(O/'source/config_used.yaml');cfg.seed=20261013;cfg.load_num_workers=0;cfg.max_data_num=[None];cfg.starting_frame=[0]
    cfg.use_cache=False;cfg.overwrite_cache=False;cfg.cache_path=str(O/'cache');cfg.debug=False
    cfg.eval_batch_size=1;cfg.only_train_on_ego=True;cfg.remove_outliers=False
    np.random.seed(20261013);torch.manual_seed(20261013);torch.set_num_threads(1)
    os.cpu_count=lambda:2 # Native cache builder therefore uses ONE process under the 0.5-core quota.
    class Memory(AutoBotDataset):
        def __init__(self,cfg):self.is_validation=True;self.config=cfg;self.data_loaded_memory=[];self.file_cache={};self.starting_frame=0
        def run(self,sd):return self.postprocess(self.process(self.preprocess(copy.deepcopy(sd))))
    return np,torch,OmegaConf,SD,save_summary_and_mapping,AutoBotDataset,cfg,Memory
def convert(rows,dest,expected_role):
    import numpy as np
    from metadrive.scenario import ScenarioDescription as SD
    from scenarionet.common_utils import save_summary_and_mapping as summary_writer
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioExtractionInfo
    from nuplan.common.actor_state.vehicle_parameters import get_pacifica_parameters
    from nuplan.database.nuplan_db.lidar_pc import LidarPc
    from scenarionet.converter.nuplan.utils import convert_nuplan_scenario
    raw=(O/'raw/nuplan-v1.1/mini').resolve();maps=(O/'raw/maps').resolve()
    manifest=load('FILES.json');allow={r['recording'] for r in manifest['files'] if r['kind']=='mini_db'}
    denied=set(json.loads((O/'source/id_lists.json').read_text())['sealed20'])|set(json.loads((O/'source/id_lists.json').read_text())['dev80'])
    assert not allow & denied
    original_connect=sqlite3.connect
    def ro(database,*a,**k):
        p=Path(str(database).removeprefix('file:').split('?')[0]).resolve();k.pop('uri',None)
        if maps in p.parents:return original_connect(p.as_uri()+'?mode=ro',*a,uri=True,**k)
        import re
        mt=re.match(r'^(.*_veh-\d+)_\d+_\d+$',p.stem)
        assert p.parent==raw and mt and mt.group(1) in allow and mt.group(1) not in denied
        return original_connect(p.as_uri()+'?mode=ro&immutable=1',*a,uri=True,**k)
    sqlite3.connect=ro
    native=LidarPc.from_db_row;adapter=dict(native_success=0,native_failed=0,values_different=0)
    fields=['token','next_token','prev_token','ego_pose_token','lidar_token','scene_token']
    def nullsafe(cls,row):
        keys=set(row.keys());d={f:(row[f].hex() if f in keys and row[f] is not None else None) for f in fields};d.update({f:row[f] if f in keys else None for f in ['filename','timestamp']});out=cls(**d)
        try:
            n=native(row);adapter['native_success']+=1
            if any(getattr(n,f,None)!=getattr(out,f,None) for f in d):adapter['values_different']+=1
        except Exception:adapter['native_failed']+=1
        return out
    LidarPc.from_db_row=classmethod(nullsafe)
    mapver='nuplan-maps-v1.0' # Same map version used by the certified source pipeline.
    dest.mkdir(parents=True,exist_ok=False);summary={};mapping={};good=[];failed=[]
    for i,w in enumerate(rows):
        assert w['recording'] in allow and w['recording'] not in denied
        assert expected_role=='cert' or w['role']==expected_role
        try:
            f=raw/w['db']
            sc=NuPlanScenario(data_root=str(raw),log_file_load_path=str(f),initial_lidar_token=w['initial_token'],initial_lidar_timestamp=w['initial_timestamp_us'],scenario_type='unknown',map_root=str(maps),map_version=mapver,map_name=w['map_name'],scenario_extraction_info=ScenarioExtractionInfo('unknown',5.1,0.,.5),ego_vehicle_parameters=get_pacifica_parameters())
            tok=list(sc._lidarpc_tokens);ts=[int(sc.get_time_point(j).time_us) for j in range(len(tok))]
            assert tok[:51]==w['expected_tokens'] and ts[:51]==w['expected_timestamps_us'],'actual frame identities differ'
            assert tok[20]==w['anchor_token'] and len(tok)>=51
            sd=convert_nuplan_scenario(sc,'v1.1');assert sd['length']>=51
            assert np.asarray(sd['tracks']['ego']['state']['valid'])[:51].all(),'ego future incomplete'
            SD.update_summaries(sd);name=SD.get_export_file_name('nuplan','v1.1',sd[SD.ID]);assert name not in summary
            dictionary=sd.to_dict();SD.sanity_check(dictionary,check_self_type=True)
            # Mirror the pinned native writer's body; certification compares the ORIGINAL cache-loader path.
            with (dest/name).open('wb') as ff:pickle.dump(dictionary,ff)
            summary[name]=copy.deepcopy(sd[SD.METADATA]);mapping[name]=''
            good.append(dict(w,export_file=name,sn_id=sd[SD.ID],sn_bytes=(dest/name).stat().st_size))
            if expected_role=='cert':
                with (dest/name).open('rb') as ff:back=pickle.load(ff)
                def equal(a,b):
                    if isinstance(a,dict):return set(a)==set(b) and all(equal(a[k],b[k]) for k in a)
                    if isinstance(a,(list,tuple)):return type(a)==type(b) and len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
                    if isinstance(a,np.ndarray):return a.shape==b.shape and a.dtype==b.dtype and np.array_equal(a,b,equal_nan=a.dtype.kind=='f')
                    return a==b
                assert equal(dictionary,back),'ScenarioNet roundtrip differs from converted memory'
        except Exception as e:
            failed.append(dict(anchor_token=w['anchor_token'],recording=w['recording'],stage='convert_or_frame_check',error=type(e).__name__+': '+str(e)[:400]))
        if i%25==0:print('CONVERT',expected_role,i+1,len(rows),'good',len(good),'failed',len(failed),flush=True)
    save(dest/'conversion_manifest.json',dict(success=good,failures=failed,null_adapter=adapter))
    assert adapter['values_different']==0,'null adapter changes native-successful reads'
    if expected_role=='cert':assert not failed and len(good)==len(rows),'mini certification failed'
    if expected_role=='train' and len(good)>500:
        good.sort(key=lambda w:(w['anchor_timestamp_us'],w['recording'],w['anchor_token']))
        selected=[good[int((j+.5)*len(good)//500)] for j in range(500)]
    else:selected=good
    names={w['export_file'] for w in selected};summary={k:v for k,v in summary.items() if k in names};mapping={k:v for k,v in mapping.items() if k in names}
    summary_writer(str(dest/SD.DATASET.SUMMARY_FILE),str(dest/SD.DATASET.MAPPING_FILE),summary,mapping)
    save(dest/'selected_windows.json',dict(windows=selected,source_candidates=len(rows),successful_conversions=len(good),cap_applied=len(good)>500 and expected_role=='train'))
def cache(dest,iscert=False):
    np,torch,OmegaConf,SD,_,Dataset,cfg,Memory=setup();cfg.train_data_path=[str(dest)];cfg.val_data_path=[str(dest)]
    selected=json.loads((dest/'selected_windows.json').read_text())['windows'];refs={}
    if iscert:
        mem=Memory(cfg)
        for w in selected:
            with (dest/w['export_file']).open('rb') as f:sd=pickle.load(f)
            rr=mem.run(sd);assert rr is not None and len(rr)==1;refs[w['sn_id']]=rr[0]
    os.chdir(O/'logs');ds=Dataset(cfg,is_validation=True)
    assert len(ds)==len(selected)
    byid={w['sn_id']:w for w in selected};seen=set()
    for i in range(len(ds)):
        rec=ds[i];sid=rec['scenario_id'];assert sid in byid and sid not in seen;seen.add(sid)
        assert np.asarray(rec['center_gt_trajs_mask']).all()
        if iscert:
            expected=refs[sid]
            assert set(expected)==set(rec)
            for k in rec:
                x,y=np.asarray(expected[k]),np.asarray(rec[k]);assert x.shape==y.shape and x.dtype==y.dtype
                assert np.array_equal(x,y,equal_nan=(x.dtype.kind=='f')),k
            batch=ds.collate_fn([rec])['input_dict']
            for k in ['obj_trajs','obj_trajs_mask','track_index_to_predict','map_polylines','map_polylines_mask']:
                assert np.array_equal(batch[k][0].numpy(),np.asarray(rec[k])),k
    ds.close_files();cfg.use_cache=True;cfg.overwrite_cache=False
    # Deny all raw DB opens while exercising the native cache-only loader.
    original=sqlite3.connect
    import unitraj.datasets.base_dataset as bd
    old_summary,old_read=bd.read_dataset_summary,bd.read_scenario
    def forbidden(*a,**k):raise RuntimeError('ScenarioNet access forbidden in cache-only check')
    bd.read_dataset_summary=forbidden;bd.read_scenario=forbidden
    sqlite3.connect=lambda *a,**k:(_ for _ in ()).throw(RuntimeError('raw DB access forbidden in cache-only check'))
    try:
        cached=Dataset(cfg,is_validation=True);assert len(cached)==len(selected)
        for i in range(len(cached)):
            rec=cached[i];assert rec['scenario_id'] in seen
        cached.close_files()
    finally:
        sqlite3.connect=original;bd.read_dataset_summary=old_summary;bd.read_scenario=old_read
    receipt=dict(windows=len(selected),cache_only_no_DB=True,cache_only_no_scenarionet=True,native_loader=True,cert_records_equal=iscert)
    save(dest/'CACHE_RECEIPT.json',receipt)
def child(mode,value):
    if mode in ('cert','cachecert'):
        rows=[w for w in load('MINI_CERT_WINDOWS.json')['windows'] if w['city']==value]
        dest=O/'sn/cert'/('nuplan_mini_cert_'+value.replace('-','_'))
        if mode=='cert':convert(rows,dest,'cert')
        else:cache(dest,True)
    else:
        phase='train' if mode in ('train','cachetrain') else 'validation';name='mini_'+value.replace('|','_').replace('.','')
        rows=[w for w in load('TRAIN_CANDIDATES.json' if phase=='train' else 'VALIDATION_WINDOWS.json')['windows'] if w['vehicle_day']==value]
        dest=O/'sn'/phase/name
        if mode.startswith('cache'):cache(dest)
        else:convert(rows,dest,'train' if phase=='train' else 'validation')
def main():
    assert (O/'RAW_RECEIPTS.json').exists() and (O/'ENVIRONMENT_RECEIPT.json').exists()
    os.environ['CUDA_VISIBLE_DEVICES']=''
    def run(mode,val=''):
        cmd=[PY,'-B',str(O/'code/prepare_mini.py'),mode,val]
        subprocess.run(cmd,check=True,env=os.environ.copy())
    for city in sorted({w['city'] for w in load('MINI_CERT_WINDOWS.json')['windows']}):run('cert',city);run('cachecert',city)
    train=load('TRAIN_CANDIDATES.json')['windows'];val=load('VALIDATION_WINDOWS.json')['windows']
    for d in sorted({w['vehicle_day'] for w in val}):run('validation',d);run('cachevalidation',d)
    for d in sorted({w['vehicle_day'] for w in train}):run('train',d);run('cachetrain',d)
    finaltrain=[];finalval=[];receipts=[]
    for p in sorted((O/'sn').glob('*/*/selected_windows.json')):
        if p.parent.parent.name=='cert':continue
        selected=json.loads(p.read_text())['windows'];role=p.parent.parent.name
        (finaltrain if role=='train' else finalval).extend(selected)
        receipts.append(json.loads((p.parent/'CACHE_RECEIPT.json').read_text()))
    assert {w['city'] for w in finalval}=={w['city'] for w in val}
    assert not {w['vehicle_day'] for w in finaltrain}&{w['vehicle_day'] for w in finalval}
    save(O/'manifests/FINAL_TRAIN_WINDOWS.json',dict(windows=finaltrain))
    save(O/'manifests/FINAL_VALIDATION_WINDOWS.json',dict(windows=finalval))
    files=[dict(path=str(p.relative_to(O)),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted((O/'cache').rglob('*')) if p.is_file()]
    save(O/'CACHE_MANIFEST.json',dict(files=files,bytes=sum(p['bytes'] for p in files),training_windows=len(finaltrain),validation_windows=len(finalval),receipts=receipts))
    save(O/'PREPARATION_RESULT.json',dict(complete=True,mini_cert_windows=10,training_windows=len(finaltrain),validation_windows=len(finalval),no_training=True,no_prediction_metrics=True,no_quality_data=True,no_sealed_access=True))
    print('PREPARATION_COMPLETE',len(finaltrain),len(finalval),flush=True)
if __name__=='__main__':
    if len(sys.argv)>1:child(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else '')
    else:main()
