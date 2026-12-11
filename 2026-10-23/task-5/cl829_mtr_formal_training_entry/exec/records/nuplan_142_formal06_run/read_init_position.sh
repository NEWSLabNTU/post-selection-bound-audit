nvidia-smi -i 1 --query-gpu=index,memory.used,utilization.gpu --format=csv || exit $?
python3 -I -S -B - <<'PY'
from pathlib import Path
import os,json
from datetime import datetime,timezone
root=Path('/tmp3/thsxw_mtr_formal')
ctrl=root/'control/cl829-mtr-nuplan-s20261006'
t=json.loads((ctrl/'runner-cl829-mtr-nuplan-s20261006-a0001/training.json').read_bytes())
proc=Path('/proc')/str(t['pid'])
assert (proc/'stat').read_text().rsplit(')',1)[1].split()[19]==t['start_ticks'] and Path('/proc/sys/kernel/random/boot_id').read_text().strip()==t['boot_id']
cfg=json.loads((ctrl/'MTR_NUPLAN_S20261006_NAS_CANDIDATE.json').read_bytes())
paths=[Path(x['h5_dir'])/'0.h5' for x in cfg['fields']['train_roots']['value']]
sizes=[p.stat().st_size for p in paths]
print('UTC',datetime.now(timezone.utc).isoformat(),'PID',t['pid'],'registered_H5_bytes',sum(sizes))
for f in (proc/'fd').iterdir():
 try: p=Path(os.readlink(f))
 except FileNotFoundError: continue
 if p in paths:
  i=paths.index(p); pos=int((proc/'fdinfo'/f.name).read_text().splitlines()[0].split()[1])
  print('OPEN_REGISTERED_H5',i+1,'of',len(paths),str(p),'offset',pos,'file_size',sizes[i],'ordered_remaining_bytes',sum(sizes[i:])-pos)
PY
