import pathlib,json,subprocess,os,sys,time,hashlib,traceback,copy
B=pathlib.Path('/home/thsxw/womd_training/cl213');sys.path.insert(0,str(B));sys.path.insert(0,str(B/'code'))
from prepare_runs import create,put,sha,PAYLOAD,ORIG,SUMMARY
import entry_config,entry_ledger
PY=ORIG['interpreter_path']
def cards():
 text=subprocess.check_output(['nvidia-smi'],text=True)
 rows=subprocess.check_output(['nvidia-smi','--query-gpu=index,memory.free','--format=csv,noheader,nounits'],text=True)
 free={int(a):int(b) for a,b in (line.split(',') for line in rows.splitlines())}
 return free,text
def snapshot_first():
 path=B/'womd-s20261006-v1/runtime/womd-s20261006-v1/RUN_LINEAGE.jsonl'
 raw=path.read_bytes();rows=[json.loads(x) for x in raw.splitlines()]
 assert rows and rows[0]['kind']=='run_start'
 return raw,hashlib.sha256(raw).hexdigest()
def launch(seed,gpu):
 free,record=cards();assert free[gpu]>=12288,'CARD_NOT_ENOUGH'
 raw,evidence=(None,None) if seed==20261006 else snapshot_first()
 name='womd-s%d-v1'%seed;d,doc,vals=create(name,seed,gpu,evidence=evidence)
 if raw is not None:(d/'frozen/womd_first_seed_lineage_snapshot.jsonl').write_bytes(raw)
 resolved=entry_config.resolve(doc,'train');entry_config.check_flow(resolved,'train','train')
 # All formal application and budget checks remain native.
 application=entry_ledger.load_formal_application(resolved)
 payload=copy.deepcopy(PAYLOAD);payload.update(deploy_dir=str(d),write_domain=str(d/'runtime'),samples=486484,common=vals,roots=[dict(r,file_list_sha256=x['file_list_sha256']) for r,x in zip(vals['train_roots'],SUMMARY['shards'])],template=copy.deepcopy(doc))
 payload['gpu_target'].update(index=gpu,visible=str(gpu),bus_id=vals['gpu_bus_id'])
 payload['corun'].update(min_free_mib=12288,bus_order=[vals['gpu_bus_id']],fallback_bus=vals['gpu_bus_id'],ruling='CL213 GPU remaining >=12 GiB; co-use allowed including same account')
 run=copy.deepcopy(PAYLOAD['runs'][0]);run.update(id=name,env=vals['required_process_env'],control_path=vals['controlled_stop']['control_path'])
 payload['runs']=[run];payload['steps']=[dict(id=name,kind='run')]
 payload['rulings']={'CL213':'b63432971bcebe38f252dc7815d5a687ec78bb3f064fa1dfbbd903e0a8d9d0a9'}
 put(d/'job/job_payload.json',payload)
 frozen={n:sha(d/'frozen'/n) for n in ['formal_application.json','frozen_roots.json','frozen_h_manifest.jsonl']}
 job=dict(schema='cl99-formal-job-v1',frozen_sha=frozen,job_payload_sha256=sha(d/'job/job_payload.json'));put(d/'job/job.json',job)
 (d/'job/start_gpu.txt').write_text(record)
 env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(d/'runtime/tmp'),MPLCONFIGDIR=str(d/'runtime/mpl'),XDG_CACHE_HOME=str(d/'runtime/cache'),TORCH_HOME=str(d/'runtime/torch'))
 for k in ('ATEN_CPU_CAPABILITY','MKL_CBWR'):env.pop(k,None)
 with (d/'job/console.log').open('xb') as f:
  proc=subprocess.Popen([PY,'-B',str(d/'job_formal_local.py'),str(d/'job/job_payload.json'),sha(d/'job/job_payload.json'),str(d/'job/job.json'),sha(d/'job/job.json')],env=env,stdin=subprocess.DEVNULL,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
 row=dict(seed=seed,run_identity=name,job_pid=proc.pid,gpu=gpu,started_at=time.time(),directory=str(d),first_seed_lineage_sha256=evidence,prepared_config_sha256=sha(d/'configs'/('prepared_'+name+'.json')))
 put(d/'launch.json',row);print('FORMAL_STARTED',json.dumps(row),flush=True);return row
def terminal(row):
 p=pathlib.Path(row['directory'])/'job/terminal.json'
 return json.loads(p.read_text()) if p.exists() else None
if __name__=='__main__':
 try:
  assert json.loads((B/'data_gate.json').read_text())['status']=='PASS'
  assert json.loads((B/'short_repeat_result.json').read_text())['status']=='PASS'
  free,record=cards();eligible=[i for i in (0,1) if free[i]>=12288]
  assert eligible,'NO_GPU_12GIB'
  parallel=len(eligible)==2;put(B/'formal_schedule.json',dict(parallel_initial=parallel,eligible=eligible,gpu_snapshot=record))
  launches=[launch(20261006,eligible[0])]
  if parallel:
   path=B/'womd-s20261006-v1/runtime/womd-s20261006-v1/RUN_LINEAGE.jsonl'
   while not path.exists():
    assert terminal(launches[0]) is None,'SEED1_FAILED_BEFORE_LINEAGE'
    time.sleep(60)
   free,_=cards()
   if free[eligible[1]]>=12288:launches.append(launch(20261007,eligible[1]))
   else:parallel=False
  put(B/'formal_initial_launches.json',launches)
  while len(launches)<3:
   finished=[r for r in launches if (terminal(r) or {}).get('state')=='completed_finished']
   busy={r['gpu'] for r in launches if terminal(r) is None}
   available=[r['gpu'] for r in finished if r['gpu'] not in busy]
   if available:
    free,_=cards();available=[g for g in available if free[g]>=12288]
    if available:
     launches.append(launch((20261006,20261007,20261008)[len(launches)],available[0]))
     (B/'formal_launches_current.json').write_text(json.dumps(launches,indent=2))
   if all(terminal(r) is not None for r in launches) and not finished:raise RuntimeError('NO_COMPLETED_SEED_FOR_NEXT_START')
   if len(launches)<3:time.sleep(3600)
  while any(terminal(r) is None for r in launches):time.sleep(3600)
  put(B/'formal_all_terminal.json',dict(launches=launches,terminals=[terminal(r) for r in launches]))
 except BaseException as e:
  (B/'formal_schedule_stop.json').write_text(json.dumps(dict(error=str(e),traceback=traceback.format_exc())));raise
