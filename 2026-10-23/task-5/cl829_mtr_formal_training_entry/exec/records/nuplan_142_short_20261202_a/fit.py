"""Keep the target run attached while servicing its original 142 publication requests."""
from pathlib import Path
from stage import stage
from target import r,remote
import json,subprocess,sys,time
arm=sys.argv[1]
directory=stage+'/'+('ref_a' if arm=='ref_c' else arm)
receiver=r.parents[1]/'pc_archive_one.py'
proc=subprocess.Popen([sys.executable,'-B',str(r/'run.py'),arm])
served=set()
while proc.poll() is None:
    n=str(time.time_ns())
    command="cd "+directory+" || exit 1\nfor f in control/requests/*.ready; do test -f \"$f\" || continue; printf '%s ' \"$f\"; cat \"$f\"; done\n"
    if arm in ('native_a','timing_non_strict'):
        command += "date -Is; vmstat 1 2; nvidia-smi --query-gpu=index,uuid,utilization.gpu,memory.used --format=csv; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv; ps -u thsxw -o pid,comm,pcpu,pmem --sort=-pcpu | head -12\n".replace('ps -u "$(id -un)"','ps -u thsxw')
    remote('pending_'+arm+'_'+n,command,45)
    logs=sorted((r/'ssh_log').glob('????_10.2.15.142'),reverse=True)
    rec=next(d for d in logs if (d/'request.txt').is_file() and (d/'request.txt').read_text(encoding='utf8').strip()==command.strip() and (d/'stdout.txt').is_file())
    for row in (rec/'stdout.txt').read_text().splitlines():
        if not row.startswith('control/requests/'): continue
        name,body=row.split(' ',1)
        digest=json.loads(body)['request_sha256']
        if digest in served or (r.parents[1]/'records'/('pc_archive_one_'+digest)/'archive_acknowledgement.json').exists(): continue
        subprocess.run([sys.executable,'-B',str(receiver),directory+'/'+name[:-6],digest],check=True)
        served.add(digest)
    if len(served)>=(1 if arm=='ref_c' else 2): break
    time.sleep(15)
raise SystemExit(proc.wait())
