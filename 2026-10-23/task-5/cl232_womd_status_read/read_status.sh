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
import pathlib,json,subprocess,os
R=pathlib.Path('/home/thsxw/womd_training/cl213/restart_v2')
def alive(pid):
 return os.path.exists('/proc/%d'%pid)
for seed in (20261006,20261007):
 name='womd-s%d-v2'%seed;d=R/name;out=dict(seed=seed)
 lj=d/'launch.json';out['launch_json']=json.loads(lj.read_text()) if lj.exists() else None
 jp=out['launch_json']['job_pid'] if out['launch_json'] else None
 if jp:
  out['job_pid_alive']=alive(jp)
  out['job_cmdline']=open('/proc/%d/cmdline'%jp,'rb').read().replace(b'\0',b' ').decode()[:300] if alive(jp) else None
  out['job_children_ps']=subprocess.run(['ps','--ppid',str(jp),'-o','pid,ppid,stat,etime,lstart,args','--no-headers'],capture_output=True,text=True).stdout[:600]
 out['job_dir_files']=sorted(x.name for x in (d/'job').iterdir())
 t=d/'job/terminal.json';out['terminal_exists']=t.exists();out['terminal']=t.read_text() if t.exists() else None
 ls=d/'runtime'/name/'RUN_LINEAGE.jsonl'
 rows=[json.loads(x) for x in ls.read_text().splitlines()] if ls.exists() else []
 ck=[r for r in rows if 'checkpoint_sha256' in r]
 out['lineage_rows']=len(rows);out['lineage_kinds']=sorted(set(r.get('kind') for r in rows));out['checkpoint_count']=len(ck)
 out['last_checkpoint']={k:v for k,v in ck[-1].items() if k in ('kind','epoch','global_step','checkpoint_sha256','path','written_at','time','ts')} if ck else None
 out['last_checkpoint_keys']=sorted(ck[-1].keys()) if ck else None
 p=next((d/'runtime'/name).glob('runs/*/step_log_rank0.jsonl'))
 with p.open('rb') as f:f.seek(max(0,p.stat().st_size-8192));tail=f.read().splitlines()
 out['step_log']=str(p);out['step_log_size']=p.stat().st_size;out['step_last_keys']=sorted(json.loads(tail[-1]).keys())
 out['step_last_row']=json.loads(tail[-1])
 cl=d/'job/console.log'
 if cl.exists():
  txt=cl.read_bytes()
  out['console_size']=len(txt)
  out['console_hits']={k:txt.lower().count(k.encode()) for k in ('out of memory','outofmemory','traceback','error','nan')}
  out['console_tail']=txt[-1200:].decode('utf-8','replace')
 print('DETAIL',json.dumps(out))
PY
echo "=== CL231"
for f in /home/thsxw/cl131/policy_real_cl231/driver.status /home/thsxw/cl131/policy_real_cl231/run.rc; do echo "--- $f"; ls -l --time-style=full-iso "$f"; sha256sum "$f"; cat "$f"; echo "<EOF>"; done
echo "=== nvidia-smi end"
nvidia-smi
