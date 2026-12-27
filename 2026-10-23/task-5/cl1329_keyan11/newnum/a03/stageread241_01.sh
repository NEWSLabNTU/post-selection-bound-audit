set -u
# Research 11, 241, READ-ONLY: results of my own stage_01 probe.
D=/home/thsxw/k11_k6_a03/stage_01
date -Is
cat /proc/loadavg
grep MemAvailable /proc/meminfo
cat $D/runs/done.txt 2>/dev/null
/usr/bin/python3 -IB - <<'PY'
import json
from pathlib import Path
for p in sorted(Path('/home/thsxw/k11_k6_a03/stage_01/runs').glob('*.jsonl')):
    last = None
    for line in p.read_text().splitlines():
        x = json.loads(line)
        if x['event'] == 'stage':
            last = (x['stage'], round(x['at_s'], 1), round(x['cpu_s'], 1))
        if x['event'] == 'cache':
            print(p.name, 'cache s', round(x['seconds'], 1))
        if x['event'] == 'group':
            print(p.name, 'GROUP G', round(x['G_seconds'], 2), 'cpu', round(x['G_cpu_seconds'], 2), 'by', {k: round(v, 2) for k, v in x['by_stage'].items()},
                  'nested', {k: round(v, 2) for k, v in x['nested_total'].items()})
            print('   spans', [(k, round(v, 1)) for k, v in x['spans']])
        if x['event'] in ('memory', 'LIMIT'):
            print(p.name, x['event'], x.get('peak_anon_plus_bank') or x.get('total'))
    print(p.name, 'last', last)
PY
ls -l /home/thsxw/cl131/cl1005_multiobj/heldout/pair1303_a05/HP07-a05/20261006.idx
date +%s.%N
