date -Ins
T=/home/thsxw/cl131/cl307_womd_recompute; PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=$T/nsview_test; test -e $D && { echo exists; exit 3; }; mkdir -p $D/root
nice -n 19 $PY -I -B - <<'PY'
import json, os
T='/home/thsxw/cl131/cl307_womd_recompute'; WR='/mnt/evo/thsxw/womd_eval/formal_v1'
files=[WR+'/cache/WINDOWS.jsonl']
for r in (json.loads(l) for l in open(WR+'/cache/WINDOWS.jsonl') if l.strip()):
    files += [WR+'/cache/'+r['meta_file'], WR+'/cache/'+r['npz_file']]
for s in ('20261006','20261007'):
    d=WR+'/phase_b_r3/ledger_'+s; files += [d+'/HEADER.json', d+'/INDEX.json'] + [d+'/'+r['file'] for r in json.load(open(d+'/INDEX.json'))]
def pin(p):
    st=os.stat(p); return [st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns]
spec={'root': T+'/nsview_test/root', 'files': {p: pin(p) for p in files},
      'groups': [WR+'/cache', WR+'/phase_b_r3/ledger_20261006', WR+'/phase_b_r3/ledger_20261007'],
      'bwrap_args': ['--unshare-all','--die-with-parent','--cap-drop','ALL','--clearenv','--ro-bind','/usr','/usr','--symlink','usr/lib','/lib','--symlink','usr/lib64','/lib64','--symlink','usr/bin','/bin','--proc','/proc','--dev','/dev'],
      'argv': ['/bin/sh','-c','id -u; ls /mnt/evo/thsxw/womd_eval/formal_v1; ls /mnt/evo/thsxw/womd_eval/formal_v1/cache/w | wc -l; ls /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006/w | wc -l; wc -l < /proc/self/mountinfo; ls /proc | grep -c "^[0-9]"; touch /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl 2>&1 | head -1']}
json.dump(spec, open(T+'/nsview_test/spec.json','x'))
print('files', len(files))
PY
time nice -n 19 $PY -I -B $T/code_v6/cl307/cl307_nsview.py $D/spec.json; echo "rc=$?"
ls $D/root | wc -l
date -Ins
