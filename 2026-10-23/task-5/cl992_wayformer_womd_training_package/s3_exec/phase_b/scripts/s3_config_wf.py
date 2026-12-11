import copy,hashlib,json,os,pathlib,sys,types
from s3_paths_wf import P,WROOT,SHARD,RUN,CACHE,CONVERTED,ALLOWED,DENY_READ
# CL992-S3 phase B, P5 producer.  Copy of CL211 full_code/config_pilot.py (24939c96...) with the Wayformer formal entry
# and its s20261008 baseline config in place of the AutoBot ones; the diff against the original is delivered.
# Changes: DEP and the config path/digest; the guard module (s3_guard, phase A copy of cl133_guard); run names; the
# asserted resolved values add the Wayformer fields (max_num_agents 32, max_num_roads 384, max_points_per_lane 30,
# method.model_name wayformer); S3_PRINT_ONLY=1 prints the five documents with their digests instead of saving them
# (read-only rehearsal on 142 before phase B writes anything; the guard then refuses every write).
DEP=pathlib.Path('/home/thsxw/wf_train/entry')
CONFIG=pathlib.Path('/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json')
CONFIG_SHA='c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b'
PRINT_ONLY=os.environ.get('S3_PRINT_ONLY')=='1'
def sha(p):
    h=hashlib.sha256()
    with pathlib.Path(p).open('rb') as f:
        for b in iter(lambda:f.read(8388608),b''): h.update(b)
    return h.hexdigest()
def save(name,obj):
    if PRINT_ONLY:
        text=json.dumps(obj,indent=2,ensure_ascii=True)
        print('=== %s sha256=%s BEGIN'%(name,hashlib.sha256(text.encode('ascii')).hexdigest())); print(text); print('=== %s END'%name,flush=True)
        return
    with (P/name).open('x') as f: json.dump(obj,f,indent=2,ensure_ascii=True)
def config():
    src=CONFIG
    assert sha(src)==CONFIG_SHA,(str(src),'config SHA mismatch')
    doc=json.loads(src.read_text()); orig={k:v['value'] for k,v in doc['fields'].items()}
    for name,h in orig['entry_code_sha256'].items(): assert sha(DEP/name)==h,(name,'SHA mismatch')
    for rel,h in orig['bound_source_sha256'].items(): assert sha(pathlib.Path(orig['unitraj_root'])/rel)==h,(rel,'SHA mismatch')
    sys.path.insert(0,str(DEP))
    import train_entry as E
    from omegaconf import OmegaConf
    rt=types.SimpleNamespace(OmegaConf=OmegaConf)
    old=E.resolve_model_config(rt,orig)
    new=copy.deepcopy(orig)
    name='cl992-s3-training-%s-%s'%(SHARD,RUN)
    new.update(cache_path=str(CACHE.parent.parent),train_roots=[dict(root_id='training-'+SHARD,h5_dir=str(CACHE),train_data_path=str(CONVERTED.parent/('training-'+SHARD)/CACHE.parent.name),max_data_num=1000000000,starting_frame=0,h_count=0,artifact_sha256='PILOT_PENDING')],h5_path_map=None,run_identity=name,exp_name=name,output_dir=str(P/'output'),write_domain=str(P))
    # The native writer stores this host's final H5 path: h5_path_map None (no old-host prefix), no file_list rewrite.
    cfg=E.resolve_model_config(rt,new)
    return E,OmegaConf,orig,new,old,cfg
def audit():
    import s3_guard
    events=s3_guard.install(ALLOWED,True,DENY_READ)
    E,O,orig,new,old,cfg=config()
    diffs=[dict(key=k,before=orig[k],after=v) for k,v in new.items() if orig[k]!=v]
    allowed={'cache_path','train_roots','h5_path_map','run_identity','exp_name','output_dir','write_domain'}
    assert all(x['key'] in allowed for x in diffs)
    a,b=O.to_container(old,resolve=True),O.to_container(cfg,resolve=True)
    c=[dict(key=k,before=a.get(k),after=v) for k,v in b.items() if a.get(k)!=v]
    assert set(a)==set(b)
    assert all(x['key'] in {'cache_path','train_data_path','max_data_num','starting_frame','exp_name'} for x in c)
    assert b['past_len']==21 and b['future_len']==60 and b['max_num_agents']==32
    assert b['max_num_roads']==384 and b['max_points_per_lane']==30 and b['method']['model_name']=='wayformer'
    assert b['starting_frame']==[0] and b['trajectory_sample_interval']==1
    assert b['only_train_on_ego'] is False and b['remove_outliers'] is False
    assert 'val_data_path' not in b
    if not PRINT_ONLY: assert P.is_dir(),'the runner creates the log directory (as CL211 run_shard.sh did)'
    for name,obj in [('nuplan_values.json',orig),('womd_values.json',new),('nuplan_resolved.json',a),('womd_resolved.json',b)]: save(name,obj)
    save('config_audit.json',dict(status='PASS',config_path=str(CONFIG),config_sha256=sha(CONFIG),entry_dir=str(DEP),formal_values_differences=diffs,resolved_differences=c,h5_path_map_reason='Same-host native paths: map_h5_paths(..., None), no path rewriting or data reordering.',guard_events=events))
    print('CONFIG_AUDIT_PASS',json.dumps([x['key'] for x in diffs]),flush=True)
if __name__=='__main__': audit()
