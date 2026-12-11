nvidia-smi
echo "=== DF"
df -h /home /mnt/evo
echo "=== ETA (restart_eta_current.sh body, python part)"
python3 - <<'PY'
import pathlib,json,datetime,time
R=pathlib.Path('/home/thsxw/womd_training/cl213/restart_v2')
for seed in (20261006,20261007):
 name='womd-s%d-v2'%seed;d=R/name;p=next((d/'runtime'/name).glob('runs/*/step_log_rank0.jsonl'))
 with p.open('rb') as f:f.seek(max(0,p.stat().st_size-8192));rows=f.read().splitlines()
 last=json.loads(rows[-1]);print('ETA_STATUS',json.dumps(dict(seed=seed,at=datetime.datetime.now().astimezone().isoformat(),timestamp=time.time(),epoch=last['epoch'],global_step=last['global_step'],batch_idx=last['batch_idx'])))
PY
echo "=== DETAIL"
python3 - <<'PY'
import pathlib,json,subprocess,os,time
R=pathlib.Path('/home/thsxw/womd_training/cl213/restart_v2')
def alive(p):return os.path.exists('/proc/%d'%p)
for seed in (20261006,20261007,20261008):
 name='womd-s%d-v2'%seed;d=R/name;out=dict(seed=seed,dir_exists=d.exists())
 lj=d/'launch.json';out['launch_json']=json.loads(lj.read_text()) if lj.exists() else None
 if out['launch_json']:
  jp=out['launch_json']['job_pid'];out['job_pid_alive']=alive(jp)
  out['job_children_ps']=subprocess.run(['ps','--ppid',str(jp),'-o','pid,ppid,stat,etime,args','--no-headers'],capture_output=True,text=True).stdout[:400]
 t=d/'job/terminal.json';out['terminal_exists']=t.exists();out['terminal']=t.read_text()[:2000] if t.exists() else None
 ls=d/'runtime'/name/'RUN_LINEAGE.jsonl'
 if ls.exists():
  rows=[json.loads(x) for x in ls.read_text().splitlines()];ck=[r for r in rows if 'checkpoint_sha256' in r]
  out['lineage_rows']=len(rows);out['lineage_kinds']=sorted(set(r.get('kind') for r in rows));out['checkpoint_count']=len(ck)
  out['last_checkpoint']={k:ck[-1][k] for k in ('epoch','global_step','checkpoint_sha256','kind')} if ck else None
  ct=[]
  for r in ck:
   p=pathlib.Path(r['checkpoint_path']);p=p if p.is_absolute() else d/'runtime'/name/p
   ct.append([r['epoch'],r['global_step'],p.stat().st_mtime if p.exists() else None])
  out['ckpt_times_tail']=ct[-12:]
 sl=list((d/'runtime'/name).glob('runs/*/step_log_rank0.jsonl')) if d.exists() else []
 if sl:
  p=sl[0]
  with p.open('rb') as f:f.seek(max(0,p.stat().st_size-8192));tail=f.read().splitlines()
  lr=json.loads(tail[-1]);out['step_last']={k:lr.get(k) for k in ('epoch','global_step','batch_idx','loss_hex','lr_hex')};out['step_log_mtime']=p.stat().st_mtime
 cl=d/'job/console.log'
 if cl.exists():
  b=cl.read_bytes().lower();out['console_size']=len(b);out['console_hits']={k:b.count(k.encode()) for k in ('out of memory','outofmemory','traceback','error','nan','killed')}
 print('DETAIL',json.dumps(out))
sch=dict(now=time.time())
for n in ('formal_schedule','formal_initial_launches','formal_launches_current','formal_schedule_stop','formal_all_terminal','orchestrator_launch'):
 p=R/(n+'.json');sch[n]=(json.loads(p.read_text()) if n!='formal_schedule' else {k:v for k,v in json.loads(p.read_text()).items() if k!='gpu_snapshot'}) if p.exists() else None
op=(sch.get('orchestrator_launch') or {}).get('pid')
for pid in [op,2877717]:
 if pid:sch['pid_%d_alive'%pid]=alive(pid);sch['pid_%d_cmd'%pid]=open('/proc/%d/cmdline'%pid,'rb').read().replace(b'\0',b' ').decode()[:300] if alive(pid) else None
print('SCHED',json.dumps(sch))
PY
echo "=== nvidia-smi end"
nvidia-smi
