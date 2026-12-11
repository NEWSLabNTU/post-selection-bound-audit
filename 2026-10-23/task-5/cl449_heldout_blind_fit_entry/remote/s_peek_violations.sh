PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
O=/home/thsxw/cl131/cl449_blindfit/evidence_v5r2/strace
env -i PATH=/usr/bin:/bin $PY -I -B - <<'EOF'
import json
for f in ('STRACE_ENTRY_CLASSIFIED.json', 'STRACE_READER_CLASSIFIED.json'):
    r = json.load(open('/home/thsxw/cl131/cl449_blindfit/evidence_v5r2/strace/' + f))
    print('==', f)
    for v in r['violations']: print('  ', v)
    print('  execs', r['python_execs'])
EOF
grep -nE "execve\(" $O/strace_entry.txt | cut -c1-200 | head -20
grep -nE "chmod|rename|linkat" $O/strace_entry.txt | sed 's#/home/thsxw/cl131/cl449_blindfit/evidence_v5r2/strace/run#RUN#g' | cut -c1-200
