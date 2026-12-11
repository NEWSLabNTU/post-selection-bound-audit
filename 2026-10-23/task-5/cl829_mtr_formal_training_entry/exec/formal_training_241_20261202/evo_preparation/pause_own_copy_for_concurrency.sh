set -euo pipefail
date -Iseconds
ctl=/home/thsxw/mtr_formal_241/evo_switch_20261202
/usr/bin/python3 -I -S -B - <<'CL829_COPY_PAUSE_TARGETS'
import json,os
from datetime import datetime,timezone
from pathlib import Path
ctl=Path('/home/thsxw/mtr_formal_241/evo_switch_20261202')
launch=json.loads((ctl/'io_launch.json').read_bytes())
parent=int(launch['pid'])
assert parent==546036
processes={}
for proc in Path('/proc').iterdir():
    if not proc.name.isdecimal(): continue
    try:
        if proc.stat().st_uid!=os.getuid():continue
        status=dict(line.split(':',1) for line in (proc/'status').read_text().splitlines() if ':' in line)
        processes[int(proc.name)]={'pid':int(proc.name),'ppid':int(status['PPid']),
            'args':[s.decode('utf-8','replace') for s in (proc/'cmdline').read_bytes().split(b'\0') if s],
            'start_ticks':(proc/'stat').read_text().rsplit(')',1)[1].split()[19]}
    except (OSError,ValueError,ProcessLookupError):continue
targets=[]
if parent in processes:
    assert str(ctl/'io_runner.sh') in processes[parent]['args']
    depths={parent:0}
    changed=True
    while changed:
        changed=False
        for pid,row in processes.items():
            if pid not in depths and row['ppid'] in depths:
                depths[pid]=depths[row['ppid']]+1; changed=True
    targets=[dict(processes[pid],depth=depth) for pid,depth in sorted(depths.items(),key=lambda item:item[1],reverse=True)]
record={'observed_utc':datetime.now(timezone.utc).isoformat(),'reason':'Owner requested concurrent migration instead of the serial finite job','targets':targets}
with (ctl/'concurrency_pause_targets.json').open('x') as stream:json.dump(record,stream,indent=2,sort_keys=True)
with (ctl/'concurrency_pause_pids.txt').open('x') as stream:
    for row in targets: stream.write(str(row['pid'])+'\n')
print('CL829_COPY_PAUSE_TARGETS',json.dumps(record,sort_keys=True))
CL829_COPY_PAUSE_TARGETS
while IFS= read -r p; do
    if [ -d "/proc/$p" ]; then
        kill -TERM "$p"
    fi
done < "$ctl/concurrency_pause_pids.txt"
for attempt in $(seq 1 30); do
    if [ ! -d /proc/546036 ]; then break; fi
    sleep 1
done
/usr/bin/python3 -I -S -B - <<'CL829_COPY_PAUSE_READBACK'
import json,shutil
from pathlib import Path
ctl=Path('/home/thsxw/mtr_formal_241/evo_switch_20261202')
targets=json.loads((ctl/'concurrency_pause_targets.json').read_bytes())['targets']
def tail(path):
    if not path.is_file():return None
    with path.open('rb') as stream:
        stream.seek(max(0,path.stat().st_size-16384)); rows=stream.read().splitlines()
    return [row.decode('utf-8','replace') for row in rows[-8:]]
paths=['/mnt/evo/thsxw/unitraj_av2_v1/data','/mnt/evo/thsxw/unitraj_av2_v1/data.cl829_moving_20261202',
       '/mnt/evo/thsxw/womd_train','/mnt/evo/thsxw/womd_train.cl829_moving_20261202',
       '/home/thsxw/cl829_evo_relocated_20261202/unitraj_av2_v1/data',
       '/home/thsxw/cl829_evo_relocated_20261202/womd_train',
       '/mnt/evo/thsxw/mtr_formal_241_evo_20261202']
print('CL829_COPY_PAUSED',json.dumps({'surviving_target_pids':[row['pid'] for row in targets if Path('/proc',str(row['pid'])).exists()],
      'paths':{s:{'exists':Path(s).exists(),'symlink':Path(s).is_symlink()} for s in paths},
      'reloc_data_log':tail(ctl/'reloc_data/reloc.log'),'reloc_womd_log':tail(ctl/'reloc_womd_train/reloc.log'),
      'io_stdout':tail(ctl/'io_stdout.txt'),'io_stderr':tail(ctl/'io_stderr.txt'),
      'io_exit_code':(ctl/'io_exit_code.txt').read_text() if (ctl/'io_exit_code.txt').is_file() else None,
      'evo_free_bytes':shutil.disk_usage('/mnt/evo/thsxw').free},sort_keys=True))
CL829_COPY_PAUSE_READBACK
