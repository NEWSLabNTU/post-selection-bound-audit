O=/home/thsxw/cl131/cl449_blindfit/evidence_v2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
$PY -I -B - <<'EOF'
import json
r = json.load(open('/home/thsxw/cl131/cl449_blindfit/evidence_v2/strace/STRACE_AUDIT.json'))
print('undeclared:', json.dumps(r['undeclared'], indent=0))
print('execve:', [ (e['paths'][:1], e['ret']) for e in r['execve']])
print('sockets:', r['sockets'])
print('rename/unlink/mkdir/chmod:')
for o in r['rename_unlink_mkdir_chmod']: print(' ', o['call'], o['paths'], o['ret'])
print('system reads:', r['read_paths_system'])
print('run_root reads:', r['read_paths_run_root'])
print('receipt:', r['receipt'])
EOF
grep -n "b_t2ad8n\|/comm" $O/strace/strace.txt | head -8
