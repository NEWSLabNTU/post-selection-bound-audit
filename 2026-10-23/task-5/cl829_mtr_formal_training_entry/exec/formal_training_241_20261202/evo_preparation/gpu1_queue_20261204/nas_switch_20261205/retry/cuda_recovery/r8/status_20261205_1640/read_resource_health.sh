set -euo pipefail
/usr/bin/python3 -I -S -B - <<'CL829_RESOURCE_HEALTH'
import json,subprocess,xml.etree.ElementTree as ET
from datetime import datetime,timezone
from pathlib import Path
gpu='GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
q=subprocess.run(['nvidia-smi','-i',gpu,'-q','-x'],capture_output=True,text=True,timeout=15)
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'query_exit':q.returncode,'gpu_uuid':gpu}
def value(node):
    return {c.tag:value(c) for c in node} if len(node) else (node.text or '').strip()
if q.returncode==0:
    g=ET.fromstring(q.stdout).find('gpu')
    keys={'uuid','product_name','gpu_recovery_action','temperature','power_readings','gpu_power_readings','fb_memory_usage','utilization','performance_state','display_active','clocks_event_reasons','clocks_throttle_reasons'}
    result['gpu']={e.tag:value(e) for e in g if e.tag in keys}
else:result['query_error']=q.stderr[-2000:]
keys={'MemTotal','MemAvailable','MemFree','SwapTotal','SwapFree','Dirty','Writeback'}
result['host_memory']={l.split(':',1)[0]:l.split(':',1)[1].strip() for l in Path('/proc/meminfo').read_text().splitlines() if l.split(':',1)[0] in keys}
mounts=[]
for line in Path('/proc/self/mountinfo').read_text().splitlines():
    a,b=line.split(' - ',1);left=a.split();right=b.split()
    if left[4]=='/home/thsxw/labdrive_home':mounts.append({'mount_id':left[0],'fstype':right[0],'source':right[1],'options':left[5]})
result['NAS_mount_identity']=mounts
print('CL829_RESOURCE_HEALTH',json.dumps(result,sort_keys=True))
CL829_RESOURCE_HEALTH
