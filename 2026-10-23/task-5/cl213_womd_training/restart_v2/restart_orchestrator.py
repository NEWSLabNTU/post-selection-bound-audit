import pathlib,os,time,json,subprocess,datetime,traceback
B=pathlib.Path('/home/thsxw/womd_training/cl213');R=B/'restart_v2'
def now():return datetime.datetime.now().astimezone().isoformat()
def save(name,obj):(R/name).write_text(json.dumps(obj,indent=2))
def live(pid):
 p=pathlib.Path('/proc')/str(pid)/'stat'
 return p.exists() and not p.read_text().split(') ')[1].startswith('Z')
try:
 pending=[182535,182999,357859,357949];exited=[]
 save('orchestration.json',dict(stage='waiting_native_control_stop',at=now(),pid=os.getpid()))
 while pending:
  for pid in pending[:]:
   if not live(pid):exited.append(dict(pid=pid,method='native_control_stop',exit_observed_at=now()));pending.remove(pid)
  save('stop_exit_observations.json',dict(exited=exited,pending=pending))
  if pending:time.sleep(60)
 assert not live(180899)
 gpu=subprocess.check_output(['nvidia-smi'],text=True);save('stop_gpu.json',dict(at=now(),nvidia_smi=gpu))
 compute=subprocess.check_output(['nvidia-smi','--query-compute-apps=pid','--format=csv,noheader,nounits'],text=True)
 assert not {182999,357949}&{int(x.strip()) for x in compute.splitlines() if x.strip().isdigit()}
 for seed in (20261006,20261007):
  d=B/('womd-s%d-v1'%seed)
  for proc in pathlib.Path('/proc').iterdir():
   if not proc.name.isdigit():continue
   try:cmd=(proc/'cmdline').read_bytes().replace(b'\0',b' ').decode()
   except (FileNotFoundError,PermissionError,ProcessLookupError):continue
   assert str(d)+'/' not in cmd,('REMAINING_TASK_PROCESS',proc.name,cmd)
  dest=B/(d.name+'_VOID_data_order_seed');assert d.resolve().parent==B and dest.parent==B and not dest.exists();d.rename(dest)
 save('void_directories.json',dict(at=now(),paths=[str(B/('womd-s%d-v1_VOID_data_order_seed'%s)) for s in (20261006,20261007)]))
 save('orchestration.json',dict(stage='new_64_step_pair',at=now(),pid=os.getpid()))
 with (R/'short_pipeline.log').open('xb') as f:subprocess.run(['python3','-B',str(R/'short_pipeline.py')],stdout=f,stderr=subprocess.STDOUT,check=True)
 assert json.loads((R/'short_repeat_result.json').read_text())['status']=='PASS'
 save('orchestration.json',dict(stage='formal_scheduler',at=now(),pid=os.getpid()))
 os.execv('/usr/bin/python3',['python3','-B',str(R/'formal_scheduler.py')])
except BaseException as e:
 save('restart_STOP.json',dict(at=now(),error=str(e),traceback=traceback.format_exc()));raise
