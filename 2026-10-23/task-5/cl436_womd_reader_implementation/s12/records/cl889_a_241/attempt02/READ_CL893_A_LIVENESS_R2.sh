set -eu
T=/mnt/evo/thsxw/cl436_a_dev35_02
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$PY" -I -B - <<'PYEOF'
import json
from pathlib import Path
T = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
S = T/'CL893_A.exit'
if S.is_file():
    print('exit=' + str(int(S.read_text())))
    raise SystemExit(0)
registry = [json.loads(line) for line in (T/'ADMISSION.jsonl').read_bytes().splitlines(keepends=True)
            if line.endswith(b'\n')]
started = [r for r in registry if r['event']=='child_started']
exited = {r['observed']['pid'] for r in registry if r['event']=='child_exit'}
if started and started[-1]['pid'] not in exited:
    row = started[-1]
    pid = row['pid']
    proc = Path('/proc')/str(pid)
    try:
        stats = (proc/'stat').read_text().rpartition(') ')[2].split()
        mem = {k.partition(':')[0]: int(k.split()[1]) for k in (proc/'status').read_text().splitlines()
               if k.startswith(('VmRSS:', 'VmHWM:'))}
        counters = {k: int(v) for k, v in (line.split(':') for line in (proc/'io').read_text().splitlines()) if k in ('rchar', 'syscr', 'read_bytes')}
        print(json.dumps({'io_counters':counters,'pid':pid,'state':stats[0],'cpu_ticks':int(stats[11])+int(stats[12]),
                          'nice':int(stats[16]),'vm_kib':mem},sort_keys=True))
    except (FileNotFoundError, ProcessLookupError):
        print('child_recently_gone')
else:
    print('no_active_reader_child')
PYEOF
