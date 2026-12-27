set -eu -o pipefail
date -Is
id -un
nvidia-smi --query-gpu=index,uuid,driver_version,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader
for p in /var/tmp /home/thsxw; do
 findmnt -no SOURCE,FSTYPE,OPTIONS -T "$p"
 df -B1 --output=avail,iavail "$p"
done
command -v quota || echo quota-command-unavailable
python3 -IB - <<'PY'
import os,json,hashlib
from pathlib import Path
for s,r,a in [('07','20261210','a0008'),('08','20261212','a0004')]:
 for p in ['/home/thsxw','/var/tmp','/mnt/wd/thsxw']:
    print(s,p,'exists',os.path.lexists(f'{p}/MT139-CL1311-{s}-a01'))
 d=Path(f'/var/tmp/thsxw_mtr_womd{s}_139_{r}')
 raw=(d/'production/formal/RUN_IDENTITY.json').read_bytes()
 z=json.loads(raw)
 print(s,hashlib.sha256(raw).hexdigest(),list(z),z['launch_code'])
 cfg=json.loads((d/f'config_s{s}_{a}.json').read_bytes())
 print('cfg fields',list(cfg))
 v=cfg.get('values',cfg)
 for k in ('required_process_env','run_identity','data_order_seed','seed','max_epochs'):
    print(k,v.get(k))
 print('mtr',list(v.get('mtr',{})),v.get('mtr',{}).get('order'))
PY
date -Is
