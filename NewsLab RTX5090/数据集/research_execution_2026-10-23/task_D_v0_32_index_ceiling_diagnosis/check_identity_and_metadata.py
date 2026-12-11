import ast,hashlib,json,os,pickle,sqlite3,subprocess,sys,types
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1');K=P/'code/task_D_continuation_v0_27';R=P/'runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0006'
g=subprocess.run(['nvidia-smi'],capture_output=True,text=True,timeout=30);assert g.returncode==0
d=subprocess.run(['date','--iso-8601=ns'],capture_output=True,text=True).stdout.strip()
def guard(e,a):
    if e=='open' and ((isinstance(a[1],str) and any(c in a[1] for c in 'wax+')) or (isinstance(a[2],int) and a[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND))):raise RuntimeError('WRITE FORBIDDEN')
    if e in ('os.mkdir','os.remove','os.rename','os.rmdir','subprocess.Popen','socket.connect','os.system'):raise RuntimeError('MUTATION FORBIDDEN')
sys.addaudithook(guard)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text())
plan=load(K/'config/MACHINE_PLAN_V0_27.json');assert sha(K/'config/MACHINE_PLAN_V0_27.json')=='29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47'
formal=load(plan['formal_plan']['path']);assert sha(plan['formal_plan']['path'])==plan['formal_plan']['sha256']
b=next(x for x in formal['batches'] if x['batch_id']=='train-s02-batch-0006')
spec=load(R/'c_dispatch_spec.json');rows=load(R/'c_runtime_batch.json')['rows'];view=load(R/'c_execution_view.json')
assert sha(R/'c_execution_view.json')==spec['plan_sha256']
bound=view['batches'][0]['identities'];assert bound['sha256']==b['identities']['sha256'];assert sha(bound['path'])==bound['sha256']
ids=load(bound['path']);assert ids==[[x['recording_id'],int(x['actual_anchor_timestamp_us'])] for x in rows]
failure=next(json.loads(x)['native_failure'] for x in (R/'dispatch.stderr').read_text().splitlines() if x.startswith('{') and json.loads(x).get('native_failure'))
hashes={};samples=[]
for r in failure['completed_recordings']:
    m=load(Path(r['output_root'])/'production_manifest.json')
    for x in m['published']:hashes[str(Path(r['output_root'])/'scenarios'/x['export_name'])]=x['sha256']
tree=ast.parse((K/'C/recording_dispatcher.py').read_text());f=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ('identity','encoded')]
c=next(x for x in tree.body if isinstance(x,ast.ClassDef) and x.name=='RecordingDispatcher');a=next(x for x in c.body if isinstance(x,ast.FunctionDef) and x.name=='_aggregate');a.decorator_list=[];f.append(a)
env=dict(json=json,pickle=pickle,os=os,Path=Path,DispatchRejected=RuntimeError,converter=types.SimpleNamespace(sha256_file=lambda p:hashes[str(p)]))
exec(compile(ast.Module(body=f,type_ignores=[]),'frozen_aggregate_readonly','exec'),env)
out=env['_aggregate']('train-s02-batch-0006',rows,failure['completed_recordings'],R/'scenes/index',spec['plan_sha256'],sha(R/'c_dispatch_spec.json'))
import numpy as np
errors=[];sets=[]
def equal(x,y,path):
    if type(x)!=type(y):errors.append([path,'type']);return
    if isinstance(x,dict):
        if x.keys()!=y.keys():errors.append([path,'keys']);return
        for k in x:equal(x[k],y[k],path+'/'+str(k))
    elif isinstance(x,(tuple,list)):
        if len(x)!=len(y):errors.append([path,'length']);return
        for i,(u,v) in enumerate(zip(x,y)):equal(u,v,path+'/'+str(i))
    elif isinstance(x,(set,frozenset)):
        if len(sets)<5:sets.append(path)
        if x!=y:errors.append([path,'set'])
    elif isinstance(x,np.ndarray):
        if x.shape!=y.shape or x.dtype!=y.dtype or not np.array_equal(x,y,equal_nan=True):errors.append([path,'array'])
    elif not (x==y or (isinstance(x,(float,np.floating)) and np.isnan(x) and np.isnan(y))):errors.append([path,'value'])
existing=(R/'scenes/index/dataset_summary.pkl').read_bytes();new=out['dataset_summary.pkl'];equal(pickle.loads(existing),pickle.loads(new),'summary')
print(json.dumps({'server_date':d,'formal_plan_sha256':sha(plan['formal_plan']['path']),'identities_binding':bound,'anchors':len(ids),'unique':len(set(map(tuple,ids))),
 'runtime_order_equals_frozen_formal_order':True,'C_view_sha256':sha(R/'c_execution_view.json'),'summary_semantic_differences':errors[:20],
 'summary_semantic_difference_count':len(errors),'set_fields_example':sets,'existing_summary_bytes':len(existing),'memory_summary_bytes':len(new),
 'existing_sha256':hashlib.sha256(existing).hexdigest(),'memory_sha256':hashlib.sha256(new).hexdigest(),'read_only':True},sort_keys=True))
