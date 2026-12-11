python3 -B - <<'PY'
import json,sqlite3,datetime,os,time,subprocess
from pathlib import Path
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203');r=w/'runtime/full_densetnt_20261006'; launch=json.loads((r/'launch.json').read_text());now=datetime.datetime.now().astimezone();elapsed=(now-datetime.datetime.fromisoformat(launch['time'])).total_seconds()
out=dict(time=now.isoformat(),elapsed_seconds=elapsed,pid=launch['pid'],live=Path('/proc/'+str(launch['pid'])).exists(),exit_code=(r/'exit_code.txt').read_text().strip() if (r/'exit_code.txt').exists() else None)
p=w/'ledger_densetnt_20261006/predictions.sqlite'
if p.exists():
 c=sqlite3.connect(p.as_uri()+'?mode=ro',uri=True,timeout=45)
 deadline=time.monotonic()+55
 c.set_progress_handler(lambda:int(time.monotonic()>deadline),100000)
 try:
  rows=c.execute('select count(*),count(distinct window_id) from predictions').fetchone();out.update(committed_rows=rows[0],committed_windows=rows[1],sqlite_bytes=p.stat().st_size)
 except Exception as e:out['read_error']=str(e)
 finally:c.close()
out['query_finished_at']=datetime.datetime.now().astimezone().isoformat();out['log_tail']=(r/'run.log').read_text()[-2000:]
out['writer_cmdline']=Path('/proc/631116/cmdline').read_bytes().replace(bytes([0]),b' ').decode() if Path('/proc/631116/cmdline').exists() else None
out['available_bytes']=os.statvfs(w).f_bavail*os.statvfs(w).f_frsize
out['gpu_processes']=subprocess.check_output(['nvidia-smi','--query-compute-apps=pid,used_memory','--format=csv,noheader'],text=True)
print(json.dumps(out))
PY
