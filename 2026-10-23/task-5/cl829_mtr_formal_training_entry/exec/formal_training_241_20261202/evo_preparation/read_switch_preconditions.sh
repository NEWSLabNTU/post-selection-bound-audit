set -euo pipefail
date -Iseconds
nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_SWITCH_PRECONDITIONS'
import json,os,shutil
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
proc=Path('/proc/1352964')
args=(proc/'cmdline').read_bytes().split(b'\0')
assert proc.stat().st_uid==os.getuid()
assert b'/home/thsxw/mtr_formal_241/formal_preparation_20261202/final/MTR_WOMD_S20261006_FINAL.json' in args
output=root/'runs/cl829-mtr-womd-s20261006-a0001'
checkpoints=[str(path) for path in (output/'checkpoints').glob('*.ckpt')]
sources=[Path('/mnt/evo/thsxw/unitraj_av2_v1/data'),Path('/mnt/evo/thsxw/womd_train')]
for source in sources: assert source.resolve(strict=True)==source
destinations=[Path('/home/thsxw/cl829_evo_relocated_20261202'),root/'evo_switch_20261202',root/'evo_preparation_20261202',Path('/mnt/evo/thsxw/mtr_formal_241_evo_20261202')]
def tail(path):
    with path.open('rb') as stream:
        stream.seek(max(0,path.stat().st_size-8192)); rows=stream.read().splitlines()
    return rows[-1].decode() if rows else None
result={'pid':1352964,'cmdline':[s.decode() for s in args if s],'checkpoints':checkpoints,
        'last_step':tail(output/'runs/b7e5a1cd197f4354bc32b67d9f6978ff/step_log_rank0.jsonl'),
        'evo_free_bytes':shutil.disk_usage('/mnt/evo/thsxw').free,'home_free_bytes':shutil.disk_usage(root).free,
        'destination_exists':{str(path):path.exists() for path in destinations},
        'cache_v2_link_target':os.readlink('/mnt/evo/thsxw/womd_train/cache_v2')}
print('CL829_SWITCH_PRECONDITIONS',json.dumps(result,sort_keys=True))
assert not checkpoints
assert not any(path.exists() for path in destinations)
assert result['home_free_bytes']>=189146487938+206158430208
assert result['evo_free_bytes']+189259329536>=207710120718
CL829_SWITCH_PRECONDITIONS
