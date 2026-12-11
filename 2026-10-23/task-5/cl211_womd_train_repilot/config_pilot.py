import copy,hashlib,json,pathlib,sys,types
from paths_cl208 import P,ROOT,SHARD,CACHE,CONVERTED,LOGROOT,PILOT,ALLOWED
DEP=pathlib.Path('/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008')
def sha(p):
    h=hashlib.sha256()
    with pathlib.Path(p).open('rb') as f:
        for b in iter(lambda:f.read(8388608),b''): h.update(b)
    return h.hexdigest()
def save(name,obj):
    with (P/name).open('x') as f: json.dump(obj,f,indent=2,ensure_ascii=True)
def config():
    src=DEP/'configs/formal-s20261008-v1.json'
    assert sha(src)=='27b0ff96ce106289c77d9bd3433bc6f5c7142ae6538a5293e74cecc1c73d8791'
    doc=json.loads(src.read_text()); orig={k:v['value'] for k,v in doc['fields'].items()}
    for name,h in orig['entry_code_sha256'].items(): assert sha(DEP/name)==h,(name,'SHA mismatch')
    for rel,h in orig['bound_source_sha256'].items(): assert sha(pathlib.Path(orig['unitraj_root'])/rel)==h,(rel,'SHA mismatch')
    sys.path.insert(0,str(DEP))
    import train_entry as E
    from omegaconf import OmegaConf
    rt=types.SimpleNamespace(OmegaConf=OmegaConf)
    old=E.resolve_model_config(rt,orig)
    new=copy.deepcopy(orig)
    new.update(cache_path=str(CACHE.parent.parent),train_roots=[dict(root_id='training-'+SHARD,h5_dir=str(CACHE),train_data_path=str(CONVERTED.parent/('training-'+SHARD)/CACHE.parent.name),max_data_num=1000000000,starting_frame=0,h_count=0,artifact_sha256='PILOT_PENDING')],h5_path_map=None,run_identity='cl206-training-00008-pilot',exp_name='cl206-training-00008-pilot',output_dir=str(P/'output'),write_domain=str(P))
    # The native writer stores this host's final H5 path. rev11's None branch is
    # required: there is no old-host prefix to translate. No file_list rewrite.
    cfg=E.resolve_model_config(rt,new)
    return E,OmegaConf,orig,new,old,cfg
def audit():
    import cl133_guard
    events=cl133_guard.install(ALLOWED,True)
    E,O,orig,new,old,cfg=config()
    diffs=[dict(key=k,before=orig[k],after=v) for k,v in new.items() if orig[k]!=v]
    allowed={'cache_path','train_roots','h5_path_map','run_identity','exp_name','output_dir','write_domain'}
    assert all(x['key'] in allowed for x in diffs)
    a,b=O.to_container(old,resolve=True),O.to_container(cfg,resolve=True)
    c=[dict(key=k,before=a.get(k),after=v) for k,v in b.items() if a.get(k)!=v]
    assert set(a)==set(b)
    assert all(x['key'] in {'cache_path','train_data_path','max_data_num','starting_frame','exp_name'} for x in c)
    assert b['past_len']==21 and b['future_len']==60 and b['max_num_agents']==15
    assert b['starting_frame']==[0] and b['trajectory_sample_interval']==1
    assert b['only_train_on_ego'] is False and b['remove_outliers'] is False
    assert 'val_data_path' not in b
    for name,obj in [('nuplan_values.json',orig),('womd_values.json',new),('nuplan_resolved.json',a),('womd_resolved.json',b)]: save(name,obj)
    save('config_audit.json',dict(status='PASS',formal_values_differences=diffs,resolved_differences=c,h5_path_map_reason='Same-host native paths: rev11 map_h5_paths(..., None), no path rewriting or data reordering.',guard_events=events))
    print('CONFIG_AUDIT_PASS',json.dumps([x['key'] for x in diffs]),flush=True)
if __name__=='__main__': audit()
