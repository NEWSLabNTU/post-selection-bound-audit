nvidia-smi
set -eu
date -Is
hostname
id -un
sha256sum /usr/bin/python3 /usr/bin/bash
/usr/bin/python3 -ISB - <<'PY'
from pathlib import Path
import os,json
p=Path('/proc/2751054')
print((p/'stat').read_text().rsplit(')',1)[1].split()[19],Path('/proc/sys/kernel/random/boot_id').read_text().strip())
print((p/'cmdline').read_bytes()[:340])
print([s for s in Path('/proc/mounts').read_text().splitlines() if s.split()[1]=='/tmp3'])
root=Path('/tmp3/thsxw_mtr_formal')
print(root.stat().st_uid,os.getuid(),os.path.lexists(root/'cl1250_io_probe'))
t,=(root/'runs/cl829-mtr-nuplan-s20261007-a0001/runs').glob('*/timing_rank0.jsonl')
print(t,t.stat().st_ino)
with t.open('rb') as f:
    f.seek(-1024,2)
    print(json.loads(f.read().split(b'\n')[-2]))
PY
