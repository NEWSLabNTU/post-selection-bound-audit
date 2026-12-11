import sys,json,hashlib,os
from pathlib import Path
sys.path.insert(0,'/home/thsxw/cl131/cl286_noise_controls_execution/amendment04')
from cl286_preflight import capacity
root=Path('/home/thsxw/cl131/cl286_noise_controls_data')
identity=dict(directory='/home/thsxw/cl131/cl286_noise_controls_execution/truth_run_01',freeze='0f96bc874f7d9fca58fc8f34e24637b71266a5caf35e21d665e4ecff38a0e5f6',binding='816f7420c43654605dc08b34204f89070677d08d97574a97b405b7abadcaacce')
token=hashlib.sha256((json.dumps(identity,ensure_ascii=False,sort_keys=True,allow_nan=False,indent=2)+'\n').encode()).hexdigest()
rows=[]
for sub in ('continuation','raw_gains'):
 dest=root/sub/token
 if dest.resolve()!=dest or dest.is_symlink() or dest.parent.is_symlink():raise ValueError('DATA destination differs')
 dest.mkdir(parents=True,exist_ok=True)
 rows.extend(capacity([dest],dest,1000000000000))
h5=Path('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5');st=h5.stat()
print(json.dumps(dict(data=rows,h5_stat_only=dict(path=str(h5),bytes=st.st_size,mtime_ns=st.st_mtime_ns),production_run_absent=not Path(identity['directory']).exists())))
