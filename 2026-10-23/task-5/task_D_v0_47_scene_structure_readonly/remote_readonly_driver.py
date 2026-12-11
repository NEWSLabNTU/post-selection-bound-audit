"""Executed via new SSH stdin only; all records emitted to local JSONL, no remote files."""
import subprocess
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
import os,sys,json,hashlib,datetime,sqlite3,time,collections,traceback
from pathlib import Path
os.environ.update(CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',VECLIB_MAXIMUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
denied=[]
def audit(event,args):
 if event=='open':
  path,mode,flags=args
  if (isinstance(mode,str) and any(c in mode for c in 'wax+')) or (isinstance(flags,int) and flags&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND)):
   denied.append({'event':event,'path':str(path)});raise RuntimeError('READONLY_DIAGNOSTIC_WRITE_DENIED')
 if event in ('os.mkdir','os.remove','os.rmdir','os.rename','os.link','os.symlink','os.chmod','os.chown','os.utime','subprocess.Popen','os.system','os.fork','os.posix_spawn','os.exec'):
  denied.append({'event':event});raise RuntimeError('READONLY_DIAGNOSTIC_MUTATION_OR_CHILD_DENIED')
sys.addaudithook(audit)
def emit(kind,**value):print(json.dumps({'kind':kind,**value},ensure_ascii=False,allow_nan=False),flush=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def stat(p):
 s=p.stat();return {'device':s.st_dev,'inode':s.st_ino,'mode':s.st_mode,'size':s.st_size,'allocated':s.st_blocks*512,'mtime_ns':s.st_mtime_ns,'ctime_ns':s.st_ctime_ns}
def read_stable(path,digest=None):
 p=Path(path)
 if p.is_symlink() or not p.is_file():raise RuntimeError('nonregular/symlink input '+str(p))
 before=stat(p);b=p.read_bytes();after=stat(p)
 if before!=after:raise RuntimeError('input changed during read '+str(p))
 actual=sha(b)
 if digest and digest!=actual:raise RuntimeError('binding mismatch '+str(p))
 return b,{'path':str(p),'sha256':actual,'before':before,'after':after,'stable_during_read':True}
def identity(row):return (str(row['recording_id']),int(row['actual_anchor_timestamp_us']))
def main():
 started=time.time_ns()
 emit('server_preflight',server_time=datetime.datetime.now().astimezone().isoformat(),python=sys.executable,python_version=sys.version,nvidia_smi=gpu.stdout,thread_controls={k:os.environ[k] for k in ('CUDA_VISIBLE_DEVICES','OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','NUMEXPR_NUM_THREADS','PYTHONDONTWRITEBYTECODE')},request_sha256=REQUEST_SHA,checker_sha256=REQUEST['checker_sha256'])
 assert sha(CHECKER_SOURCE.encode())==REQUEST['checker_sha256']
 ns={'__name__':'structure_checker_readonly'};exec(compile(CHECKER_SOURCE,'<bound-structure-comparator>','exec'),ns)
 tests=ns['selftest']();emit('selftest',**tests)
 raw={};docs={};bindings=[]
 for b in REQUEST['server_bindings']:
  payload,evidence=read_stable(b['path'],b['sha256']);raw[b['role']]=payload;bindings.append({'role':b['role'],**evidence})
  if b['path'].endswith('.json'):docs[b['role']]=json.loads(payload)
 lock=docs['package/inputs/ISOLATED_INPUT_LOCK.json'];old_commit=REQUEST['original_commit']
 assert lock['full_recording_source']==old_commit
 expected=docs['package/inputs/FULL_RECORDING_EXPECTED_SCENES.json']['scenes']
 expected_map={identity(x):x for x in expected};assert len(expected_map)==len(expected)==REQUEST['expected_pair_count']==151
 # Consistent pre-existing backup only. No live production SQLite is opened.
 sb=REQUEST['original_commit_snapshot'];payload,snapshot_evidence=read_stable(sb['path'],sb['sha256']);del payload
 assert not Path(sb['path']+'-wal').exists() and not Path(sb['path']+'-shm').exists()
 db=sqlite3.connect(Path(sb['path']).as_uri()+'?mode=ro&immutable=1');db.row_factory=sqlite3.Row
 row=dict(db.execute('SELECT * FROM reservations WHERE token=?',(old_commit['token'],)).fetchone())
 artifact=dict(db.execute('SELECT * FROM artifacts WHERE artifact_id=?',(old_commit['artifact']['artifact_id'],)).fetchone())
 events=[dict(x) for x in db.execute("SELECT * FROM events WHERE task_id=? AND kind='reservation_committed' ORDER BY sequence",(old_commit['task_id'],))];db.close()
 assert row['state']=='COMMITTED' and row['output_root']==REQUEST['old_root'] and row['actual_written_bytes']==old_commit['allocated_committed']
 assert artifact==old_commit['artifact'] and len(events)==1
 ep=json.loads(events[0]['payload_json']);assert ep['token']==old_commit['token'] and ep['artifact_id']==artifact['artifact_id'] and ep['actual_allocated_bytes']==artifact['actual_allocated_bytes']
 manifests={k:docs[k+'/production_manifest.json'] for k in ('old','new')}
 manifest_rows={k:{identity(x):x for x in v['published']} for k,v in manifests.items()}
 oldlist=docs['original_recording_list']['rows'];newlist=docs['regular/run/isolated-full151-plus1/recording-000000.json']['rows']
 assert [identity(x) for x in oldlist]==[identity(x) for x in newlist]==[identity(x) for x in expected]
 assert len(set(identity(x) for x in oldlist))==151
 for k,m in manifests.items():
  assert m['identity_count']==151 and len(m['published'])==151 and set(manifest_rows[k])==set(expected_map)
  assert [identity(x) for x in m['published']]==[identity(x) for x in expected]
 assert manifests['old']['list_inputs'][0]['sha256']==old_commit['list_sha256']
 nrl=next(b for b in REQUEST['server_bindings'] if b['role']=='regular/run/isolated-full151-plus1/recording-000000.json')
 assert manifests['new']['list_inputs'][0]['sha256']==nrl['sha256']
 nr=docs['regular/run/isolated-full151-plus1/dispatch.result.json']['native_receipt']['recordings'][0]
 assert nr['commit']==REQUEST['new_commit'] and nr['output_root']==REQUEST['new_root'] and nr['commit']['scenarios']==151
 previous=docs['reports/FULL_RECORDING_SHA_COMPARISON.json'];previous_map={tuple(r['identity']):r for r in previous['rows']}
 assert len(previous_map)==151 and set(previous_map)==set(expected_map)
 snapshot_hashes={x['path']:x['sha256'] for x in nr['publish_commit_snapshot']['entries'] if x['kind']=='file'}
 targets=[]
 for x in oldlist:
  tids=json.loads(x['eligible_vehicle_track_ids_json']);assert len(tids)==len(set(tids))==int(x['eligible_vehicle_target_count'])
  targets.extend([x['recording_id'],int(x['actual_anchor_timestamp_us']),str(t)] for t in tids)
 assert len({tuple(x) for x in targets})==len(targets)
 emit('binding_verification',status='PASS',bindings=bindings,original_commit_snapshot=snapshot_evidence,original_reservation=row,original_artifact=artifact,original_commit_event=events[0],pair_identity_count=151,duplicate_identities=0,original_and_new_list_order_matches=True,new_commit=nr['commit'],expected_target_count=len(targets),expected_ego_targets=sum(x[2]=='ego' for x in targets),expected_training_triplets=targets)
 aggregate=collections.Counter();order_paths=collections.Counter();types=collections.Counter();dtypes=collections.Counter();stats=collections.Counter();kinds=collections.Counter();pair_index=[]
 for ordinal,x in enumerate(expected):
  ident=identity(x);om=manifest_rows['old'][ident];nm=manifest_rows['new'][ident];prev=previous_map[ident]
  assert om['export_name']==nm['export_name']==Path(x['path']).name
  assert om['scenario_id']==nm['scenario_id']==x['scenario_id']
  assert om['sha256']==prev['expected']==x['expected_sha256']
  assert nm['sha256']==prev['actual']==snapshot_hashes['scenarios/'+nm['export_name']]
  op=Path(REQUEST['old_root'])/'scenarios'/om['export_name'];npth=Path(REQUEST['new_root'])/'scenarios'/nm['export_name']
  assert str(op)==x['path']
  ob,oe=read_stable(op,om['sha256']);nb,ne=read_stable(npth,nm['sha256'])
  try:
   a=ns['deserialize'](ob);b=ns['deserialize'](nb)
   assert type(a) is dict and type(b) is dict
   internal={'old_metadata_scenario_id':a['metadata']['scenario_id'],'new_metadata_scenario_id':b['metadata']['scenario_id'],'expected_scenario_id':om['scenario_id']}
   if a['metadata']['scenario_id']!=om['scenario_id'] or b['metadata']['scenario_id']!=om['scenario_id']:raise RuntimeError('INTERNAL_SCENARIO_ID_MISMATCH')
   result=ns['Comparator']().compare(a,b)
  except Exception as exc:
   result={'complete':False,'deep_content_equal_ignoring_dict_order':False,'content_differences':[],'dictionary_order_differences':[],'representation_differences':[],'unsupported_error':type(exc).__name__+': '+str(exc),'counts':{},'types':{},'array_dtypes':{}}
   internal={'error':type(exc).__name__+': '+str(exc)}
  aggregate['pairs']+=1;aggregate['raw_sha_equal']+=int(oe['sha256']==ne['sha256']);aggregate['complete']+=int(result['complete']);aggregate['deep_equal']+=int(result['deep_content_equal_ignoring_dict_order']);aggregate['with_content_differences']+=bool(result['content_differences']);aggregate['with_order_differences']+=bool(result['dictionary_order_differences']);aggregate['unsupported_or_incomplete']+=not result['complete'];aggregate['with_representation_differences']+=bool(result['representation_differences'])
  order_paths.update(d['path'] for d in result['dictionary_order_differences']);types.update(result['types']);dtypes.update(result['array_dtypes']);stats.update(result['counts']);kinds.update(d['kind'] for d in result['content_differences'])
  emit('pair',ordinal=ordinal,identity=list(ident),actual_anchor_token=x['actual_anchor_token'],scenario_id=x['scenario_id'],old_file=oe,new_file=ne,internal_identity=internal,comparison=result)
  pair_index.append({'ordinal':ordinal,'identity':list(ident),'old_sha256':oe['sha256'],'new_sha256':ne['sha256'],'complete':result['complete'],'deep_equal':result['deep_content_equal_ignoring_dict_order'],'content_difference_count':len(result['content_differences']),'order_difference_count':len(result['dictionary_order_differences']),'representation_difference_count':len(result['representation_differences'])})
 # Recheck the small manifest/input bindings after all reads, not all large scenes.
 for entry in bindings:read_stable(entry['path'],entry['sha256'])
 snapshot_end=stat(Path(sb['path']));assert snapshot_end==snapshot_evidence['after']
 emit('aggregate',status='STRUCTURE_DIAGNOSTIC_COMPLETE' if aggregate['complete']==151 else 'STRUCTURE_DIAGNOSTIC_INCOMPLETE',counts=dict(aggregate),order_path_occurrences=dict(order_paths),content_difference_kinds=dict(kinds),type_counts=dict(types),dtype_counts=dict(dtypes),value_counts=dict(stats),pair_index=pair_index,denied_server_write_or_child_attempts=denied,elapsed_seconds=(time.time_ns()-started)/1e9,production_authorized=False,preprocessing_executed=False,new_server_files_created=False,limitations=ns['RULES'],server_finished=datetime.datetime.now().astimezone().isoformat())
try:main()
except Exception as exc:
 emit('fatal',error=type(exc).__name__+': '+str(exc),traceback=traceback.format_exc(),denied_server_write_or_child_attempts=denied,production_authorized=False);raise
