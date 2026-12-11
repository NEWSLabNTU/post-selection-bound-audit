import copy,hashlib,json,re,sys
from pathlib import Path
BASE=Path(r'D:\Codex\2026-10-23\task-5')
HERE=Path(__file__).resolve().parent
RECS=HERE/'records'
W='/tmp3/thsxw_wf/womd_v1'
SEEDS=(20261006,20261007,20261008)
PIN='7ae5385b62eda772748e4eb21315edbbf546c1d257528d4b4f779187fbe2c350'
sha=lambda data:hashlib.sha256(data).hexdigest()
state=BASE/'cl992_wayformer_womd_training_package'/'s3_exec'/'phase_b'/'root_record'/'ROOT_RECORD_WOMD_LZF_v2.json'
assert sha(state.read_bytes())==PIN
rdr=json.loads(state.read_bytes())['roots']
roots=[{k:r[k] for k in ('root_id','h5_dir','artifact_sha256','h_count')} | {'train_data_path':f"{W}/converted/{r['root_id']}/cache_lzf",'starting_frame':0,'max_data_num':1000000000} for r in rdr]
assert len(roots)==100 and [r['root_id'] for r in roots]==sorted({r['root_id'] for r in roots}) and sum(r['h_count'] for r in roots)==486484
log=BASE/'cl471_wayformer_training'/'remote'/'ssh142_log'/'2492_10.2.15.142'/'stdout.txt'
raw=log.read_text(encoding='utf8')
sys.path.insert(0,str(BASE/'cl471_wayformer_training'/'entry'))
import entry_config as ec
def dif(x,y,path=()):
    if type(x) is type(y) and isinstance(x,dict):
        return [p for k in sorted(x.keys()|y.keys()) for p in (dif(x[k],y[k],path+(k,)) if k in x and k in y else [path+(k,)])]
    return [] if x==y and type(x) is type(y) else [path]
allowed={'cache_path','exp_name','h5_path_map','output_dir','run_identity','train_roots','write_domain','frozen_root_record','frozen_h_manifest','gpu_bus_id','devices'}
data=('cache_path','h5_path_map','train_roots','frozen_root_record','frozen_h_manifest','seed','data_order_seed')
def check(a,b,extra=()):
    dd=dif(a,b)
    bad=[p for p in dd if not (len(p)>=3 and p[0]=='fields' and p[2]=='value' and (p[1] in allowed.union(extra) or p==('fields','required_process_env','value','CUDA_VISIBLE_DEVICES')))]
    if bad: raise ValueError(bad)
    return ['.'.join(p) for p in dd]
def save(name,x):
    b=(json.dumps(x,indent=2,ensure_ascii=False,sort_keys=True)+'\n').encode()
    with (HERE/name).open('xb') as f:f.write(b)
    print('CONFIG_SHA',sha(b),name)
forms={}
for seed in SEEDS:
    m=re.search(rf'BEGIN_CONFIG_{seed}\s*(\{{.*?\}})\s*END_CONFIG_{seed}',raw,re.S)
    assert m
    a=json.loads(m.group(1)); b=copy.deepcopy(a); f=b['fields']
    v=lambda k:f[k]['value']
    rid=f'womd-s{seed}-v1'
    for k,value in {'train_roots':roots,'cache_path':W,'h5_path_map':None,'exp_name':rid,'run_identity':rid,'output_dir':W+'/train/'+rid,'write_domain':W+'/train',
       'frozen_root_record':{'path':W+'/receipts/root_record/ROOT_RECORD_WOMD_LZF_v2.json','sha256':PIN},
       'frozen_h_manifest':{'path':W+'/logs/p10/p10_sample_identity_manifest.jsonl','sha256':'42fe77736aea879734f6238023543867e37f73ed43fbd10b1a8f83eddfb9063a'}}.items():f[k]['value']=value
    assert v('seed')==v('data_order_seed')==seed and v('required_process_env')['PYTHONHASHSEED']==str(seed)
    assert v('required_process_env')['CUDA_VISIBLE_DEVICES']==('MIG-1f985427-c4d5-5325-8248-9d6294931ce8' if seed==20261007 else 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe')
    if seed==SEEDS[0]:
        bad=copy.deepcopy(b); bad['fields']['train_batch_size']['value']+=1
        try:check(a,bad)
        except ValueError as e:print('EXPECTED_CONFIG_DIFF_REJECTION',e)
        else:raise AssertionError('wrong batch accepted')
    print('FORMAL_DRAFT_ALLOWED_DIFF',seed,check(a,b))
    forms[seed]=(a,b)
a,formal=forms[SEEDS[0]]; read=copy.deepcopy(formal); f=read['fields']
rid='womd-s20261006-v1-readcheck'
for k in ec.STAGE_F_ONLY:f[k]['value']=ec.PENDING
for k,value in {'run_phase':'server_test','run_identity':rid,'exp_name':rid,'output_dir':W+'/train/'+rid,
    'test_application':None,'coverage_declared':{},
    'segment':{'max_epochs':1,'compare_checkpoint_epochs':[1],'sample_indices_file':{'path':W+'/receipts/root_record/SEGMENT_INDICES_v1.json','sha256':'8f2515b8edfdeb4d0521c03880866adda047a318b2de7cbec6dc7ac088057013'}}}.items():f[k]['value']=value
def assert_data(candidate,other):
    for k in data:
        if candidate['fields'][k]!=other['fields'][k]:raise ValueError(k)
bad=copy.deepcopy(read);bad['fields']['h5_path_map']['value']={'from_prefix':'bad','to_prefix':'bad'}
try:assert_data(bad,formal)
except ValueError as e:print('EXPECTED_DATA_DIFF_REJECTION',e)
else:raise AssertionError('wrong map accepted')
assert_data(read,formal)
assert read['fields']['local_budget']==formal['fields']['local_budget']
print('READCHECK_DIFF',check(a,read,(*ec.STAGE_F_ONLY,'run_phase','test_application','coverage_declared','segment')))
v=ec.resolve(read,'segment'); ec.check_flow(v,'segment','segment')
print('RESOLVE_AND_CHECK_FLOW_PASS',len(v['train_roots']),sum(r['h_count'] for r in v['train_roots']))
for seed,(_,doc) in forms.items():save(f'womd-s{seed}-v1.formal-draft.json',doc)
save(rid+'.json',read)
