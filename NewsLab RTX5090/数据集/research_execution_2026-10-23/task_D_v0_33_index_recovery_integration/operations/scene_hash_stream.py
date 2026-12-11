"""stdin-only server probe; JSONL output is captured in chunks on the local host."""
import hashlib, json, os, pickle, sqlite3, subprocess, sys, time
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
K=P/'code/task_D_continuation_v0_27'
R=P/'runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0006'
PLAN_SHA='29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47'
def emit(kind,**kw):print(json.dumps({'kind':kind,**kw},sort_keys=True),flush=True)
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,timeout=30)
if gpu.returncode:raise RuntimeError(gpu.stderr)
stamp=subprocess.run(['date','--iso-8601=ns'],capture_output=True,text=True,timeout=10).stdout.strip()
def readonly(event,args):
    if event=='open':
        m,f=args[1],args[2]
        if (isinstance(m,str) and any(c in m for c in 'wax+')) or (isinstance(f,int) and f&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND)):
            raise RuntimeError('diagnostic write forbidden')
    if event in ('os.mkdir','os.remove','os.rename','os.rmdir','os.chmod','os.chown','os.truncate','subprocess.Popen','socket.connect','os.system'):
        raise RuntimeError('diagnostic mutation forbidden: '+event)
    if event=='sqlite3.connect' and 'mode=ro' not in str(args[0]):raise RuntimeError('read-only SQLite required')
sys.addaudithook(readonly)
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for x in iter(lambda:f.read(1048576),b''):h.update(x)
    return h.hexdigest()
def load(p):return json.loads(Path(p).read_text())
def bound(b):
    p=Path(b['path']);assert not p.is_symlink() and sha(p)==b['sha256'],str(p);return p
def key(r):return str(r['recording_id']),int(r['actual_anchor_timestamp_us'])
plan=load(bound({'path':str(K/'config/MACHINE_PLAN_V0_27.json'),'sha256':PLAN_SHA}))
formal=load(bound(plan['formal_plan']))
fb=next(b for b in formal['batches'] if b['batch_id']==R.name)
spec=load(R/'c_dispatch_spec.json');rows=load(bound(spec['batch_list']))['rows']
view=load(R/'c_execution_view.json');assert sha(R/'c_execution_view.json')==spec['plan_sha256']
ids_binding=view['batches'][0]['identities'];assert ids_binding['sha256']==fb['identities']['sha256']
ids=load(bound(ids_binding));assert [list(key(x)) for x in rows]==ids
assert len(ids)==len(set(map(tuple,ids)))==3532
groups={}
for r in rows:groups.setdefault(r['recording_id'],[]).append(r)
assert list(groups)==[r['recording_id'] for r in spec['recordings']]
cfg=load(bound(plan['scheduler_config']))
c=sqlite3.connect(Path(cfg['ledger_path']).as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row;c.execute('PRAGMA query_only=ON')
emit('header',server_date=stamp,plan_sha256=PLAN_SHA,formal_plan_sha256=plan['formal_plan']['sha256'],identities_binding=ids_binding,
     runtime_batch_sha256=spec['batch_list']['sha256'],spec_sha256=sha(R/'c_dispatch_spec.json'),anchors=len(rows),recordings=len(groups),gpu=gpu.stdout)
by_id={};recording_receipts=[]
for pos,item in enumerate(spec['recordings']):
    sub=load(bound(item['list']))['rows'];assert sub==groups[item['recording_id']]
    rr=dict(c.execute('SELECT * FROM reservations WHERE task_id=?',(item['task_id'],)).fetchone());assert rr['state']=='COMMITTED'
    artifacts=[dict(x) for x in c.execute('SELECT * FROM artifacts WHERE task_id=?',(item['task_id'],))];assert len(artifacts)==1
    root=Path(rr['output_root']);assert root==R/'scenes/recordings'/f'{pos:06d}'
    manifest=load(root/'production_manifest.json')
    with (root/'dataset_summary.pkl').open('rb') as f:sm=pickle.load(f)
    with (root/'dataset_mapping.pkl').open('rb') as f:mp=pickle.load(f)
    names=[x['export_name'] for x in manifest['published']]
    assert list(sm)==list(mp)==names
    assert [key(x) for x in manifest['published']]==[key(x) for x in sub]
    for r in manifest['published']:
        k=key(r);assert k not in by_id;assert mp[r['export_name']]=='scenarios';by_id[k]=(r,root/'scenarios'/r['export_name'])
    proof={'position':pos,'recording_id':item['recording_id'],'anchors':len(sub),'task_id':item['task_id'],'token':rr['token'],
           'root':str(root),'allocated_committed':rr['actual_written_bytes'],'artifact':artifacts[0],
           'list_sha256':item['list']['sha256'],'manifest_sha256':sha(root/'production_manifest.json'),
           'summary_sha256':sha(root/'dataset_summary.pkl'),'mapping_sha256':sha(root/'dataset_mapping.pkl'),'order_pass':True}
    recording_receipts.append(proof);emit('recording',**proof)
assert set(by_id)==set(map(tuple,ids))
expected_names=[by_id[key(x)][0]['export_name'] for x in rows]
idx=R/'scenes/index'
with (idx/'dataset_summary.pkl').open('rb') as f:sm=pickle.load(f)
with (idx/'dataset_mapping.pkl').open('rb') as f:mp=pickle.load(f)
assert list(sm)==list(mp)==expected_names
for row in rows:
    published,path=by_id[key(row)];assert published['scenario_id']==str(row['start_token'])
    assert (idx/mp[published['export_name']]/published['export_name']).resolve()==path.resolve()
emit('key_order',status='PASS',count=len(rows),summary_equals_mapping_equals_frozen_batch_order=True,
     expected_export_order_sha256=hashlib.sha256(json.dumps(expected_names,separators=(',',':')).encode()).hexdigest(),
     mappings_resolve_to_original_recordings=True)
files=[]
for name in ['dataset_summary.pkl','dataset_mapping.pkl','scene_manifest.json','conversion_binding.json','production_manifest.json']:
    f=idx/name
    if f.exists():
        st=f.stat();files.append({'name':name,'exists':True,'logical_bytes':st.st_size,'allocated_bytes':st.st_blocks*512,'sha256':sha(f)})
    else:files.append({'name':name,'exists':False})
emit('partial_index',path=str(idx),files=files,actual_children=sorted(x.name for x in idx.iterdir()),directory_allocated=idx.stat().st_blocks*512)
set_digest=hashlib.sha256();failed=0;total=0
for i,source in enumerate(rows):
    row,path=by_id[key(source)];assert not path.is_symlink()
    before=path.stat();actual=sha(path);after=path.stat()
    unchanged=(before.st_size,before.st_mtime_ns,before.st_ino)==(after.st_size,after.st_mtime_ns,after.st_ino)
    passed=actual==row['sha256'] and unchanged;failed+=not passed;total+=1
    proof={'ordinal':i,'recording_id':source['recording_id'],'actual_anchor_timestamp_us':int(source['actual_anchor_timestamp_us']),
      'actual_anchor_token':source['actual_anchor_token'],'scenario_id':row['scenario_id'],'path':str(path),
      'expected_sha256':row['sha256'],'actual_sha256':actual,'logical_bytes':after.st_size,'allocated_bytes':after.st_blocks*512,
      'stable_during_read':unchanged,'pass':passed}
    line=json.dumps(proof,sort_keys=True,separators=(',',':'));set_digest.update(line.encode()+b'\n');emit('scene',**proof)
emit('final',status='PASS' if failed==0 else 'FAIL',scene_count=total,scene_hash_mismatches=failed,recording_count=len(recording_receipts),
     committed_recording_bytes=sum(x['allocated_committed'] for x in recording_receipts),scene_records_sha256=set_digest.hexdigest(),
     sampled_unix_ns=time.time_ns(),new_server_files=0,production_mutations=0)
c.close()
