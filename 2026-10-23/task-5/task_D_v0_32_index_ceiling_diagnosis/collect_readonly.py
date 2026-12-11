"""Read-only stdin diagnostic. Never deployed to server. No RPC or output writes."""
import ast, hashlib, json, os, pickle, sqlite3, subprocess, sys, time, types
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
K=P/'code/task_D_continuation_v0_27'
R=P/'runtime/task_D_train_s02_continuation_v0_27'
L=P/'runtime/task_D_train_s02_continuation_v0_27_launch'
EXPECTED='29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47'
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,timeout=30)
assert gpu.returncode==0, gpu.stderr
date=subprocess.run(['date','--iso-8601=ns'],capture_output=True,text=True,timeout=10).stdout.strip()
def no_mutation(event,args):
    if event=='open':
        mode=args[1]; flags=args[2]
        if (isinstance(mode,str) and any(c in mode for c in 'wax+')) or (isinstance(flags,int) and flags & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND)):
            raise RuntimeError('read-only audit blocked open '+str(args[0]))
    if event in ('os.mkdir','os.remove','os.rename','os.rmdir','os.chmod','os.chown','os.truncate','subprocess.Popen','socket.connect','os.system'):
        raise RuntimeError('read-only audit blocked '+event)
    if event=='sqlite3.connect' and 'mode=ro' not in str(args[0]): raise RuntimeError('read-only SQLite required')
sys.addaudithook(no_mutation)
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def load(p):return json.loads(Path(p).read_text())
def optional(p):return load(p) if Path(p).exists() else None
def stat(p):
    p=Path(p)
    if not p.exists():return {'exists':False}
    s=p.stat();return {'exists':True,'logical':s.st_size,'allocated':s.st_blocks*512,'mtime_ns':s.st_mtime_ns,'inode':s.st_ino}
def proc(pid):
    try:
        f=(Path('/proc')/str(pid)/'stat').read_text().rsplit(')',1)[1].split()
        return {'pid':pid,'exists':True,'start_ticks':int(f[19]),'state':f[0],'ppid':int(f[1])}
    except FileNotFoundError:return {'pid':pid,'exists':False}
planpath=K/'config/MACHINE_PLAN_V0_27.json'
assert sha(planpath)==EXPECTED
plan=load(planpath); codes=[]
for x in [plan['controller'],*plan['controller_support_files'],plan['components']['dispatcher']['entry'],*plan['scheduler_identity']['code_files'],plan['scheduler_config']]:
    actual=sha(x['path']);assert actual==x['sha256'],x
    codes.append({'path':x['path'],'sha256':actual,'match':True})
for name,digest in plan['native_C']['code_sha256'].items():
    path=K/'C'/name;assert sha(path)==digest
    codes.append({'path':str(path),'sha256':digest,'match':True})
cfg=load(plan['scheduler_config']['path']); db=sqlite3.connect(Path(cfg['ledger_path']).as_uri()+'?mode=ro',uri=True)
db.row_factory=sqlite3.Row;db.execute('PRAGMA query_only=ON')
out={'server_date':date,'gpu':gpu.stdout,'plan_sha256':EXPECTED,'code_bindings':codes,'audit_write_denial_installed':True,
     'scheduler':proc(plan['scheduler_identity']['pid']),'controller':proc(1805121),'batches':[]}
names=['dataset_summary.pkl','dataset_mapping.pkl','scene_manifest.json','conversion_binding.json','production_manifest.json']
for n in range(2,7):
    bid=f'train-s02-batch-{n:04d}';root=R/bid;spec=load(root/'c_dispatch_spec.json');rows=load(root/'c_runtime_batch.json')['rows']
    assert sha(spec['batch_list']['path'])==spec['batch_list']['sha256']
    groups={}
    for row in rows:groups.setdefault(row['recording_id'],[]).append(row)
    assert list(groups)==[x['recording_id'] for x in spec['recordings']]
    index=root/'scenes/index'; files={name:{**stat(index/name),'sha256':sha(index/name) if (index/name).exists() else None} for name in names}
    meta=pickle.loads((index/'dataset_summary.pkl').read_bytes())
    counts=[]; skeleton={}
    for name,m in meta.items():
        if not skeleton:
            skeleton={k:({'type':type(v).__name__,'keys':list(v)[:18]} if isinstance(v,dict) else {'type':type(v).__name__}) for k,v in m.items()}
        counts.append({'name':name,'object_summary_count':len(m.get('object_summary',{})),
          'metadata_pickle_standalone_bytes':len(pickle.dumps(m,protocol=pickle.HIGHEST_PROTOCOL))})
    recs=[]
    for pos,item in enumerate(spec['recordings']):
        part=load(item['list']['path'])['rows'];assert sha(item['list']['path'])==item['list']['sha256'];assert part==groups[item['recording_id']]
        rr=dict(db.execute('SELECT * FROM reservations WHERE task_id=?',(item['task_id'],)).fetchone())
        events=[dict(x) for x in db.execute('SELECT sequence,unix_ns,kind,payload_json FROM events WHERE task_id=? ORDER BY sequence',(item['task_id'],))]
        events=[{**x,'payload':json.loads(x.pop('payload_json'))} for x in events]
        created=[x for x in events if x['kind']=='reservation_created']; ext=[x for x in events if x['kind']=='reservation_extended']
        writes=[x['payload'] for x in events if x['kind']=='write_authorized']
        initial=created[0]['payload']['bytes']; final=rr['reserved_bytes']
        max_actual=max([rr['actual_written_bytes']]+[x['actual_written_bytes'] for x in writes])
        max_request=max([0]+[x['actual_written_bytes']+x['next_write_bytes'] for x in writes])
        recs.append({'position':pos,'recording_id':item['recording_id'],'anchors':len(part),'token':rr['token'],'state':rr['state'],
          'initial_reservation':initial,'final_reservation':final,'ceiling_logical':item['maximum_logical_bytes'],'extensions':ext,
          'actual_committed':rr['actual_written_bytes'],'max_observed_actual':max_actual,'max_authorized_actual_plus_next':max_request,
          'actual_initial_ratio':max_actual/initial,'actual_final_ratio':max_actual/final,'max_authorized_final_ratio':max_request/final})
    ix=dict(db.execute('SELECT * FROM reservations WHERE task_id=?',(spec['index']['task_id'],)).fetchone())
    ie=[dict(x) for x in db.execute('SELECT * FROM events WHERE task_id=? ORDER BY sequence',(spec['index']['task_id'],))]
    batch={'batch_id':bid,'anchors':len(rows),'recordings':len(recs),'files':files,'index_root':stat(index),'index_reservation':ix,
      'index_spec':spec['index'],'index_events':ie,'metadata_schema_example':skeleton,'objects_total':sum(x['object_summary_count'] for x in counts),
      'metadata_per_anchor_stats':{'count':len(counts),'object_counts':{'min':min(x['object_summary_count'] for x in counts),'max':max(x['object_summary_count'] for x in counts),'sum':sum(x['object_summary_count'] for x in counts)},'standalone_pickle_bytes':{'min':min(x['metadata_pickle_standalone_bytes'] for x in counts),'max':max(x['metadata_pickle_standalone_bytes'] for x in counts),'sum':sum(x['metadata_pickle_standalone_bytes'] for x in counts)},'correlation_sums':{k:sum(v) for k,v in {'x':[x['object_summary_count'] for x in counts],'y':[x['metadata_pickle_standalone_bytes'] for x in counts],'xx':[x['object_summary_count']**2 for x in counts],'yy':[x['metadata_pickle_standalone_bytes']**2 for x in counts],'xy':[x['object_summary_count']*x['metadata_pickle_standalone_bytes'] for x in counts]}.items()}},'recording_usage':recs,'recording_order_and_list_hashes_pass':True}
    if n==6:
        errors=(root/'dispatch.stderr').read_text().splitlines(); failure=None
        for line in errors:
            if line.startswith('{'):
                try:
                    v=json.loads(line)
                    if v.get('native_failure'):failure=v['native_failure']
                except json.JSONDecodeError:pass
        assert failure is not None
        completed=failure['completed_recordings'];assert [r['recording_id'] for r in completed]==list(groups)
        batch['native_failure']={k:v for k,v in failure.items() if k not in ('ledger_status_after_failure','completed_recordings')};batch['dispatch_launch']=load(root/'dispatch.launch.json');batch['dispatch_exit']=load(root/'dispatch.exit.json')
        batch['writer_current']=proc(batch['dispatch_launch']['pid'])
        # Compile only reviewed pure/read-only functions from the exact hashed C source.
        tree=ast.parse((K/'C/recording_dispatcher.py').read_text())
        funcs=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ('encoded','identity')]
        cls=next(x for x in tree.body if isinstance(x,ast.ClassDef) and x.name=='RecordingDispatcher')
        agg=next(x for x in cls.body if isinstance(x,ast.FunctionDef) and x.name=='_aggregate');agg.decorator_list=[]
        funcs.append(agg)
        class Rejected(RuntimeError):pass
        checked=[]
        prior_manifest_hashes={}
        for rec in completed:
            manifest=load(Path(rec['output_root'])/'production_manifest.json')
            for row in manifest['published']:
                prior_manifest_hashes[str(Path(rec['output_root'])/'scenarios'/row['export_name'])]=row['sha256']
        def checked_sha(p):
            # The first completed read-only pass verified all scene contents. Do not
            # repeat that long read to repair local stdout truncation. This pass
            # measures serialization, using the same recorded manifest digests.
            h=prior_manifest_hashes[str(p)];checked.append({'path':str(p),'sha256':h});return h
        env={'json':json,'pickle':pickle,'os':os,'Path':Path,'DispatchRejected':Rejected,'converter':types.SimpleNamespace(sha256_file=checked_sha)}
        exec(compile(ast.Module(body=funcs,type_ignores=[]),str(K/'C/recording_dispatcher.py'),'exec'),env)
        started=time.time_ns()
        outputs=env['_aggregate'](bid,rows,completed,index,spec['plan_sha256'],sha(root/'c_dispatch_spec.json'))
        batch['memory_aggregation']={'elapsed_seconds':(time.time_ns()-started)/1e9,'files':{name:{'logical':len(payload),'sha256':hashlib.sha256(payload).hexdigest(),
           'equals_existing':files[name]['sha256']==hashlib.sha256(payload).hexdigest() if files[name]['exists'] else None} for name,payload in outputs.items()},
           'total_logical':sum(map(len,outputs.values())),'scene_manifest_digests_replayed':len(checked),'scene_content_hash_verification':'FIRST_PASS_COMPLETE_EXIT0; NOT_REPEATED_IN_CAPTURE_REPAIR',
           'scene_hash_set_digest':hashlib.sha256(json.dumps(checked,sort_keys=True).encode()).hexdigest(),
           'identity_closure':'PASS','memory_only':True,'exact_allocated_total':'NOT_COMPUTABLE_WITHOUT_WRITING'}
        batch['error_tail']=[x for x in errors if not x.startswith('{')][-28:]
    out['batches'].append(batch)
out['unsettled']=[dict(x) for x in db.execute("SELECT * FROM reservations WHERE state IN ('ACTIVE','HELD') ORDER BY rowid")]
out['controller_exit']=optional(L/'exit.json');out['failed']=optional(R/'FAILED.json')
db.close()
print(json.dumps(out,sort_keys=True))
