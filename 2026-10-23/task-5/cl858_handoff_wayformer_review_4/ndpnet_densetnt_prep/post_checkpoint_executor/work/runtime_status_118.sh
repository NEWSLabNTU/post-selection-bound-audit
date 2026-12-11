set -eu
python3 -B - <<'PY'
import datetime,json,hashlib,shutil
from pathlib import Path
root=Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203')
p=root/'native_v1.tar'
print('TRANSFER',json.dumps(dict(time=datetime.datetime.now().astimezone().isoformat(),bytes=p.stat().st_size,extracted=(root/'native_v1/summary.json').exists())))
for model,template in [('ndpnet','/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/{seed}/epoch32.ckpt'),('densetnt','/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_{seed}/last.pt')]:
    for seed in (20261006,20261007):
        p=Path(template.format(seed=seed));print('CHECKPOINT_PATH',json.dumps(dict(model=model,seed=seed,path=str(p),exists=p.exists(),bytes=p.stat().st_size if p.exists() else None)))
for p in ['/home/thsxw/ndpnet_womd_prep_20261202/ndpnet/formal/train_womd.py','/home/thsxw/ndpnet_womd_prep_20261202/ndpnet/formal/womd_data.py','/home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03/densetnt/formal/womd_dense.py','/home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03/densetnt/formal/scenario_to_m2i.py','/home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03/densetnt/formal/native/modeling/decoder.py']:
    print('CODE',p,hashlib.sha256(Path(p).read_bytes()).hexdigest())
print('SPACE',shutil.disk_usage('/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203'))
PY
