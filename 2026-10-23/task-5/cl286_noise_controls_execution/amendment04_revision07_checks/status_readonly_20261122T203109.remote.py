"""Single bounded read-only status capture. No signals, priorities or workload changes."""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import time

ROOT = Path('/home/thsxw/cl131/cl286_rehearsal241_03')
RUN = '20261121T222804-1795271284802322700'
directory = ROOT / 'preflight_runs' / RUN
gpu = subprocess.run(['nvidia-smi'], capture_output=True, text=True, timeout=45)
out = dict(started_epoch=time.time(), run_id=RUN,
           nvidia_smi=dict(rc=gpu.returncode, stdout=gpu.stdout, stderr=gpu.stderr), files={})
for name in ['launch.json','heartbeat.json','terminal.json','PREFLIGHT.json'] + [key+'.json' for key in 'abcdefghij']:
    path = directory/name
    if not path.exists():
        continue
    raw = path.read_bytes()
    info = path.stat()
    out['files'][name] = dict(value=json.loads(raw), sha256=hashlib.sha256(raw).hexdigest(),
                              bytes=len(raw),mtime_ns=info.st_mtime_ns,ctime_ns=info.st_ctime_ns)
launch = out['files']['launch.json']['value']
assert launch['pid']==821863 and launch['start_ticks']=='563580019' and launch['generation']==1
proc = Path('/proc/821863')
out['process_present'] = proc.exists()
if proc.exists():
    row = (proc/'stat').read_text().rsplit(')',1)[1].split()
    boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
    assert row[19]=='563580019' and int(row[3])==821863 and proc.stat().st_uid==1000090
    assert boot==launch['boot_id']=='f109deb2-a488-4e80-afaa-480cf6c65d59'
    out['process'] = dict(pid=821863,start_ticks=row[19],session=int(row[3]),uid=proc.stat().st_uid,
                          boot_id=boot,state=row[0],nice=int(row[16]),utime_ticks=int(row[11]),stime_ticks=int(row[12]),
                          clock_ticks=os.sysconf('SC_CLK_TCK'),wchan=(proc/'wchan').read_text())
    out['io'] = {key:int(value) for key,value in (line.split(': ') for line in (proc/'io').read_text().splitlines())}
    out['threads'] = []
    for task in sorted((proc/'task').iterdir(),key=lambda p:int(p.name)):
        tid=int(task.name)
        stat=(task/'stat').read_text().rsplit(')',1)[1].split()
        out['threads'].append(dict(tid=tid,start_ticks=stat[19],nice=int(stat[16]),
                                   ionice=subprocess.check_output(['ionice','-p',str(tid)],text=True).strip(),
                                   children=(task/'children').read_text().strip()))
    out['fds'] = []
    for path in (proc/'fd').iterdir():
        try:
            target=os.readlink(path)
            if not target.startswith('/home/thsxw/cl131/'):
                continue
            out['fds'].append(dict(fd=int(path.name),target=target,
                                   bytes=path.stat().st_size,fdinfo=(proc/'fdinfo'/path.name).read_text()))
        except (FileNotFoundError,ProcessLookupError):
            pass
out['trace_tails'] = []
for path in (ROOT/'audit').glob('*.821863'):
    size=path.stat().st_size
    with path.open('rb') as stream:
        stream.seek(max(0,size-131072))
        tail=stream.read(131072)
    out['trace_tails'].append(dict(path=str(path),bytes=size,offset=max(0,size-131072),tail=tail.decode('utf-8','replace')))
log=directory/'run.log'
if log.exists():
    size=log.stat().st_size
    with log.open('rb') as stream:
        stream.seek(max(0,size-16000))
        out['run_log_tail']=stream.read(16000).decode('utf-8','replace')

out['h_resources'] = []
for resource_path in sorted(directory.glob('h_attempts/*/rehearsal/*.resources.json')):
    raw = resource_path.read_bytes()
    value = json.loads(raw)
    out['h_resources'].append(dict(path=str(resource_path),sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw),mtime_ns=resource_path.stat().st_mtime_ns,value=value))
out['h_files'] = [dict(path=str(p.relative_to(directory)),bytes=p.stat().st_size,mtime_ns=p.stat().st_mtime_ns) for p in sorted(directory.glob('h_attempts/*/rehearsal/*')) if p.is_file()]

out['finished_epoch']=time.time()
out['prediction_or_label_payload_bytes_read']=0
print(json.dumps(out))
