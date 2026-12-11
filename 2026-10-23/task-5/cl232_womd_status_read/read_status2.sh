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
echo "=== DETAIL2"
python3 - <<'PY'
import pathlib,json,subprocess,os,collections
R=pathlib.Path('/home/thsxw/womd_training/cl213/restart_v2')
for seed in (20261006,20261007):
 name='womd-s%d-v2'%seed;d=R/name;out=dict(seed=seed)
 lj=json.loads((d/'launch.json').read_text());jp=lj['job_pid']
 out['job_pid']=jp;out['job_pid_alive']=os.path.exists('/proc/%d'%jp)
 out['job_children_ps']=subprocess.run(['ps','--ppid',str(jp),'-o','pid,ppid,stat,etime,args','--no-headers'],capture_output=True,text=True).stdout[:300]
 out['terminal_exists']=(d/'job/terminal.json').exists()
 ls=d/'runtime'/name/'RUN_LINEAGE.jsonl'
 rows=[json.loads(x) for x in ls.read_text().splitlines()]
 ck=[r for r in rows if 'checkpoint_sha256' in r]
 out['checkpoint_count']=len(ck);out['last_checkpoint_epoch']=ck[-1]['epoch'] if ck else None
 out['ckpt_times']=[]
 for r in ck:
  p=pathlib.Path(r['checkpoint_path'])
  if not p.is_absolute():p=d/'runtime'/name/p
  out['ckpt_times'].append([r['epoch'],r['global_step'],p.stat().st_mtime if p.exists() else None])
 rs=[json.loads(x) for x in (d/'runtime'/name).glob('runs/*/run_events.jsonl').__next__().read_text().splitlines()]
 out['run_event_kinds']=collections.Counter(e.get('kind') for e in rs).most_common()
 ep=[e for e in rs if any(k in e for k in ('global_step','step'))]
 out['run_events_with_step_n']=len(ep);out['run_events_with_step_sample']=ep[-3:]
 secs=collections.Counter();stepped=[]
 with (d/'job/console.log').open('rb') as f:
  for line in f:
   try:e=json.loads(line)
   except Exception:secs['<nonjson>']+=1;continue
   if not isinstance(e,dict):continue
   secs[e.get('section')]+=1
   if 'global_step' in e and 't_ns' in e:stepped.append((e['t_ns'],e['global_step']))
 out['console_sections']=secs.most_common();out['console_stepped_n']=len(stepped);out['console_stepped_head_tail']=stepped[:2]+stepped[-2:]
 print('DETAIL2',json.dumps(out))
PY
echo "=== CO-USER on GPU1 (ps read only)"
ps -o pid,user,etime,lstart,args -p 699474 2>&1 | cut -c1-400
echo "=== CL231"
for f in /home/thsxw/cl131/policy_real_cl231/driver.status /home/thsxw/cl131/policy_real_cl231/run.rc; do echo "--- $f"; ls -l --time-style=full-iso "$f"; cat "$f"; echo "<EOF>"; done
ls -la --time-style=full-iso /home/thsxw/cl131/policy_real_cl231 | head -40
echo "=== nvidia-smi end"
nvidia-smi
