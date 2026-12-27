set -u
nvidia-smi
df -B1 /mnt/evo
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import os,random
from pathlib import Path
S=Path('/mnt/evo/thsxw/womd_eval/wf_p6_cl1020/rehearsal_01_src')
S.parent.mkdir(mode=0o700,exist_ok=True)
S.mkdir()
d={'big.bin':random.Random(1020).getrandbits(8*40*10**6).to_bytes(40*10**6,'little'),'a.json':b'{"stand_in": 1}\n','init.py':b''}
for k,v in d.items():
    (S/k).open('xb').write(v)
print('STAND_INS', sorted(p.name for p in S.iterdir()))
PY
echo "SRC_RC $?"
