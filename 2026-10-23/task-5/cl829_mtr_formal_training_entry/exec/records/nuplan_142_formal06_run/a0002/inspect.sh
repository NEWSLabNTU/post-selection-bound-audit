nvidia-smi -i 1 --query-gpu=index,uuid,name,pci.bus_id,mig.mode.current,memory.free,utilization.gpu --format=csv || exit $?
python3 -I -S -B - <<'PY'
import os,json
from pathlib import Path
root=Path('/tmp3/thsxw_mtr_formal')
name='cl829-mtr-nuplan-s20261006-a0002'
job=root/'control/cl829-mtr-nuplan-s20261006'/('runner-'+name)
out=root/'runs'/name
print(json.dumps({str(p):os.path.lexists(p) for p in (job,out,root/"tmp-n06-a2")}))
ctrl=job.parent
import hashlib
for f in ('launch_06_nas_a0002.py','MTR_NUPLAN_S20261006_NAS_A0002.json'):
 p=ctrl/f
 print(f,hashlib.sha256(p.read_bytes()).hexdigest())
print('NAS',list(Path('/home/thsxw/labdrive_home/mtr_formal/nuplan/20261006').iterdir()))
for n in ('runner.json','admission.json','training.json','terminal.json'):
 p=job/n
 if p.is_file(): print(n,p.read_text())
PY
