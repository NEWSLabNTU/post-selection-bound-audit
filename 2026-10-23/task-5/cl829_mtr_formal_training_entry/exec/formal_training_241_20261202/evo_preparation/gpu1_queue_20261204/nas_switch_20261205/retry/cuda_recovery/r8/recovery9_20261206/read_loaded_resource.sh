set -euo pipefail
/usr/bin/python3 -I -S -B - <<'CL829_LOADED_RESOURCE'
import json,os,subprocess,xml.etree.ElementTree as ET
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');work=root/'fr9'
launch=json.loads((work/'s20261006/launch.json').read_bytes());native=launch['pid']
q=subprocess.run(['nvidia-smi','-i','GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581','-q','-x'],capture_output=True,text=True,timeout=15)
def val(node):return {c.tag:val(c) for c in node} if len(node) else (node.text or '').strip()
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'native_pid':native,'query_exit':q.returncode}
if q.returncode==0:
    gpu=ET.fromstring(q.stdout).find('gpu');keys={'gpu_recovery_action','temperature','fb_memory_usage','utilization','clocks_event_reasons','processes'}
    result['gpu']={e.tag:val(e) for e in gpu if e.tag in keys}
    peers=[]
    for entry in gpu.findall('processes/process_info'):
        pid=int(entry.findtext('pid'));p=Path('/proc')/str(pid)
        try:
            f=(p/'stat').read_text().rsplit(')',1)[1].split()
            peers.append({'pid':pid,'uid':p.stat().st_uid,'ppid':int(f[1]),'process_group':int(f[2]),'state':f[0],
                          'is_native_child':int(f[1])==native,'is_native':pid==native,
                          'same_group_as_driver':int(f[2])==launch['runner_pid'],'used_memory':entry.findtext('used_memory')})
        except (FileNotFoundError,ProcessLookupError):peers.append({'pid':pid,'present':False})
    result['process_ownership']=peers
out=root/'runs/cl829-mtr-womd-s20261006-a0009'
run,=list((out/'runs').iterdir());p=run/'step_log_rank0.jsonl'
with p.open('rb') as f:f.seek(max(0,p.stat().st_size-8192));result['last_step']=json.loads(f.read().splitlines()[-1])
result['native_exit']=json.loads((work/'s20261006/exit.json').read_bytes()) if (work/'s20261006/exit.json').is_file() else None
result['serial_exit']=json.loads((work/'serial_exit.json').read_bytes()) if (work/'serial_exit.json').is_file() else None
print('CL829_LOADED_RESOURCE',json.dumps(result,sort_keys=True))
CL829_LOADED_RESOURCE
