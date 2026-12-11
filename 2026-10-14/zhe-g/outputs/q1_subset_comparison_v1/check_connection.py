"""One read-only SSH liveness check; records only its own process."""
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

root=Path(__file__).resolve().parent
logs=root/'local_logs'
logs.mkdir(exist_ok=True)
args=['ssh','-p','48329','-o','BatchMode=yes','-o','ConnectTimeout=10',
      'root@connect.bjb1.seetacloud.com','printf CPU_SUBSET_READ_ONLY_OK']
p=subprocess.Popen(args,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
with (logs/'local_pids.jsonl').open('a',encoding='utf-8') as f:
    f.write(json.dumps({'utc':datetime.now(timezone.utc).isoformat(),'pid':p.pid,'kind':'ssh_read_only_liveness'})+'\n')
try:
    out,err=p.communicate(timeout=30)
    result={'returncode':p.returncode,'stdout':out.decode(errors='replace'),'stderr':err.decode(errors='replace')}
except subprocess.TimeoutExpired:
    p.kill();out,err=p.communicate()
    result={'status':'TIMEOUT','stdout_bytes':len(out),'stderr':err.decode(errors='replace')}
(logs/'connection_check.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result))
