python3 -B - <<'PY'
import json,sqlite3,datetime,os
from pathlib import Path
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203');r=w/'runtime/full_densetnt_20261006'; launch=json.loads((r/'launch.json').read_text());now=datetime.datetime.now().astimezone();elapsed=(now-datetime.datetime.fromisoformat(launch['time'])).total_seconds()
out=dict(time=now.isoformat(),elapsed_seconds=elapsed,pid=launch['pid'],live=Path('/proc/'+str(launch['pid'])).exists(),exit_code=(r/'exit_code.txt').read_text().strip() if (r/'exit_code.txt').exists() else None)
p=w/'ledger_densetnt_20261006/predictions.sqlite'
if p.exists():
 c=sqlite3.connect(p.as_uri()+'?mode=ro',uri=True,timeout=45)
 try:
  rows=c.execute('select count(*),count(distinct window_id) from predictions').fetchone();out.update(committed_rows=rows[0],committed_windows=rows[1],sqlite_bytes=p.stat().st_size)
 except Exception as e:out['read_error']=str(e)
 finally:c.close()
out['query_finished_at']=datetime.datetime.now().astimezone().isoformat();out['log_tail']=(r/'run.log').read_text()[-2000:]
print(json.dumps(out))
PY
