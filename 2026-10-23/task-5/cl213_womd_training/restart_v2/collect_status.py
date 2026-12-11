import pathlib,json,hashlib,subprocess,time,datetime
B=pathlib.Path('/home/thsxw/womd_training/cl213/restart_v2');result=dict(collected_at=datetime.datetime.now().astimezone().isoformat(),runs=[])
def read(p):return json.loads(p.read_text()) if p.exists() else None
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for seed in (20261006,20261007,20261008):
 name='womd-s%d-v2'%seed;d=B/name;r=dict(seed=seed,exists=d.exists())
 if d.exists():
  r['launch']=read(d/'launch.json');r['terminal']=read(d/'job/terminal.json');r['config_diff']=read(d/'config_diff.json')
  cfg=d/'configs'/(name+'.json')
  if cfg.exists():r['config_sha256']=sha(cfg);r['actual_config']=read(cfg)
  if r['launch']:r['processes']=subprocess.check_output(['ps','--ppid',str(r['launch']['job_pid']),'-o','pid,ppid,lstart,args'],text=True) if subprocess.call(['ps','-p',str(r['launch']['job_pid'])],stdout=subprocess.DEVNULL)==0 else None
  r['gpu_start']=(d/'job/start_gpu.txt').read_text() if (d/'job/start_gpu.txt').exists() else None
  root=d/'runtime'/name;ls=root/'RUN_LINEAGE.jsonl'
  if ls.exists():
   lines=[json.loads(x) for x in ls.read_text().splitlines()];r['lineage_sha256_current']=sha(ls);r['checkpoint_count']=sum('checkpoint_sha256' in x for x in lines)
  evfiles=list(root.glob('runs/*/run_events.jsonl'))
  evs=[json.loads(line) for ef in evfiles for line in ef.read_text().splitlines()]
  r['data_order_event_check']=dict(files=[str(f) for f in evfiles],data_order_seeded_count=sum(e.get('kind')=='data_order_seeded' for e in evs),dataset_built=[e for e in evs if e.get('kind')=='dataset_built'],trainer_resolved_count=sum(e.get('kind')=='trainer_resolved' for e in evs))
  files=list(root.glob('runs/*/step_log_rank0.jsonl'))
  if files:
   with files[0].open('rb') as f:f.seek(max(0,files[0].stat().st_size-16384));lines=f.read().splitlines()
   if lines:
    last=json.loads(lines[-1]);r['last_step']={k:last.get(k) for k in ['epoch','global_step','batch_idx','loss_dtype','loss_hex','lr','scheduler_state']}
 result['runs'].append(r)
for n in ('short_repeat_result','formal_schedule','formal_initial_launches','formal_launches_current','formal_schedule_stop','formal_all_terminal'):
 result[n]=read(B/(n+'.json'))
result['entry_code_sha256']={p.name:sha(p) for p in (B/'code').glob('*.py')}
print('STATUS '+json.dumps(result))
