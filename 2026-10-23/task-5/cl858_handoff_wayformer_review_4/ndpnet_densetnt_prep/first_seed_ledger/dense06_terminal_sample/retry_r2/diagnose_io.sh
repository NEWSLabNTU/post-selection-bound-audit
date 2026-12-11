set -eu
python3 -B - <<'PY'
import json,os,subprocess,time,datetime
from pathlib import Path
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203');r=w/'runtime/full_densetnt_20261006';o=w/'ledger_densetnt_20261006'
launch=json.loads((r/'launch.json').read_text())
def snapshot():
 procs=[]
 for p in Path('/proc').iterdir():
  if not p.name.isdigit():continue
  try:
   cmd=(p/'cmdline').read_bytes().replace(b'\0',b' ').decode()
   if 'predict_ledger_133.py' not in cmd or '--output '+str(o) not in cmd:continue
   stat=(p/'stat').read_text().split();procs.append(dict(pid=int(p.name),cmd=cmd,state=stat[2],start_ticks=stat[21],io=(p/'io').read_text(),wchan=(p/'wchan').read_text(),fd=[dict(fd=x.name,target=os.readlink(x)) for x in (p/'fd').iterdir() if 'predictions.sqlite' in os.readlink(x)]))
  except (OSError,UnicodeError):pass
 files=[]
 for p in o.iterdir():
  s=p.stat();files.append(dict(name=p.name,bytes=s.st_size,mtime_ns=s.st_mtime_ns,inode=s.st_ino,device=s.st_dev))
 return dict(time=datetime.datetime.now().astimezone().isoformat(),processes=procs,files=files,locks=Path('/proc/locks').read_text(),gpu=subprocess.check_output(['nvidia-smi','--query-gpu=uuid,memory.used,utilization.gpu','--format=csv,noheader'],text=True),gpu_processes=subprocess.check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid,used_memory','--format=csv,noheader'],text=True),exit=(r/'exit_code.txt').read_text() if (r/'exit_code.txt').exists() else None,log_tail=(r/'run.log').read_text()[-2000:])
a=snapshot();print('SNAPSHOT_A',json.dumps(a),flush=True)
time.sleep(15)
b=snapshot();print('SNAPSHOT_B',json.dumps(b),flush=True)
PY
