set -eu
T=/mnt/evo/thsxw/cl436_a_dev35_02
signature() {
    for f in "$T/ADMISSION.jsonl" "$T/audit/20261006.jsonl" "$T/audit/20261007.jsonl"              "$T/audit/20261008.jsonl" "$T/audit/joint.jsonl" "$T/run/run/STATUS.json"; do
        if test -f "$f"; then stat --printf='%Y:%s\n' -- "$f"; else printf 'absent\n'; fi
    done
}
initial="$(signature)"
stop=$((SECONDS+900))
while test ! -f "$T/CL893_A.exit" && test "$SECONDS" -lt "$stop"; do
    sleep 20
    if test "$(signature)" != "$initial"; then break; fi
done
set -eu
T=/mnt/evo/thsxw/cl436_a_dev35_02
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$PY" -I -B - <<'PYEOF'
import hashlib
import json
from pathlib import Path
import re
T = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
A = T/'audit'
phases = ('20261006','20261007','20261008','joint')

def content(p):
    if p.is_file() and p.resolve() == p:
        return p.read_bytes()
    return b''

def obj(p):
    raw = content(p)
    return json.loads(raw) if raw else {}

def rows(p):
    # Every complete line was fsynced. The writer may be writing the last line.
    return [json.loads(line) for line in content(p).splitlines(keepends=True) if line.endswith(b'\n')]

def record_ref(p):
    raw = content(p)
    if raw:
        return {'name': p.name, 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)}

def key(v):
    return v if isinstance(v,str) and re.fullmatch(r'[A-Za-z0-9_:-]+',v) else None

def report(data):
    print(json.dumps(data, sort_keys=True, allow_nan=False))

registry = rows(T/'ADMISSION.jsonl')
terminal = content(T/'CL893_A.exit')
report({'exit': int(terminal) if terminal else None, 'registry_entries': len(registry),
        'supervisor': int(content(T/'CL893_A.pid')) if content(T/'CL893_A.pid') else None})
for row in registry:
    event = row.get('event')
    fields = {k:row[k] for k in ('at','event','phase','pid','stage','status') if k in row}
    if event in ('held','refusal'):
        fields['category'] = key(row.get('category'))
        fields['disposition'] = key(row.get('disposition'))
    if event in ('invoked','admitted','complete','capacity'):
        fields.update({k:row[k] for k in ('receipt','identity','mode','approval') if k in row})
    if event == 'child_exit':
        fields['observed'] = {k:row['observed'][k] for k in
                             ('pid','exit_code','wait4_maxrss_kib','samples_sha256','sampling_errors')}
        fields['capture'] = row['capture']
    report(fields)
for phase in phases:
    history = rows(A/(phase+'.jsonl'))
    if history:
        last = history[-1]
        report({'phase':phase,'history_events':len(history),
                'last_event':key(last.get('event')),'stage':key(last.get('stage')),'state':key(last.get('state'))})
    if not terminal:
        continue
    for line in content(A/(phase+'.out')).splitlines():
        try:
            row = json.loads(line)
        except (ValueError, UnicodeError):
            continue
        if not isinstance(row,dict):
            continue
        if 'arm_core_end_rss_gib' in row:
            report({k:row[k] for k in ('seed','arm_core_end_rss_gib','endpoint_observer')})
        if 'cl888_phase_capacity' in row:
            report({'phase':phase,'phase_capacity':row['cl888_phase_capacity']})
if terminal:
    for p in (T/'ADMISSION.jsonl', A/'RESULT.json', A/'CONTROL_RECEIPT.json',
              A/'output_review.out', A/'endpoints_review.out', T/'CL893_A.out', T/'run/run/STOP.json'):
        rec = record_ref(p)
        if rec:
            report(rec)
    stop = obj(T/'run/run/STOP.json')
    if stop:
        report({'stop_stage':key(stop.get('stage')), 'stop_category':key(stop.get('category'))})
    output = obj(A/'output_review.out')
    if output:
        report({k:output[k] for k in ('status','census','passers','manifest_mismatches','branch_coverage','rss_by_phase')
                if k in output})
    endpoint = obj(A/'endpoints_review.out')
    if endpoint:
        report({k:endpoint[k] for k in ('status','category','final_scenes','passing_seeds','pooled_rows','arm_core_end')
                if k in endpoint})
PYEOF
set -eu
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$PY" -I -B - <<'PYEOF'
import json
from pathlib import Path
T = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
status = T/'run/run/STATUS.json'
if status.is_file() and status.resolve() == status:
    seeds = json.loads(status.read_bytes())['seeds']
    allowed = {'preflight','access','complete','failed','stopped','refused'}
    print(json.dumps({'reader_states':{s:{'state':seeds[s]['state'],'time':seeds[s]['time']}
                      for s in ('20261006','20261007','20261008')
                      if s in seeds and seeds[s]['state'] in allowed}},sort_keys=True))
else:
    print('reader_status_absent')
PYEOF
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
        print(json.dumps({'pid':pid,'state':stats[0],'cpu_ticks':int(stats[11])+int(stats[12]),
                          'nice':int(stats[16]),'vm_kib':mem},sort_keys=True))
    except (FileNotFoundError, ProcessLookupError):
        print('child_recently_gone')
else:
    print('no_active_reader_child')
PYEOF
