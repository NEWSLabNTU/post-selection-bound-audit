date -Is
ls -la /home/thsxw/.ssh | awk '{print $1,$3,$4,$9}'
ssh -G thsxw@140.112.28.100 2>/dev/null | grep -E '^(identityfile|identityagent|hostname|user |port |proxyjump|userknownhostsfile)'
grep -E 'labdrive|140.112.28.100|sshfs' /etc/fstab || true
command -v quota || true
python3 -B - <<'PY'
import os,json
from pathlib import Path
r=Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1')
p=r/'windows.jsonl'
import hashlib
rows=[json.loads(x) for x in p.read_text().splitlines()]
print('INPUT',len(rows),hashlib.sha256(p.read_bytes()).hexdigest(),rows[0]['payload'])
a=Path('/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203')
print('PROJECT_ENTRIES',[(x.name,x.stat().st_size) for x in a.iterdir()])
print('ACCESS',os.access(a,os.R_OK),os.access(a,os.W_OK),os.access(a,os.X_OK))
PY
