nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -X utf8 - <<'META'
import os,json,stat
from pathlib import Path
bases={'registration':Path('/home/thsxw/cl788/wf1302b'),'prefix':Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128')}
table={'dev_store': '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5', 'group_map': '/home/thsxw/cl812_s06_production_01/groups.json'}
for k in ('dev_store','group_map'):
 bases[k]=Path(table[k]).parent
for key,path in bases.items():
 st=path.lstat()
 root=path.resolve(strict=True)
 ok=root==path and stat.S_ISDIR(st.st_mode)
 series=[Path('/').joinpath(*path.parts[1:n+1])for n in range(1,len(path.parts))]
 print(json.dumps([key,ok,stat.S_ISDIR(st.st_mode),[i for i,x in enumerate(series,1) if x.is_symlink()],len(path.parts)-1,str(root) if not ok else '',os.path.samestat(root.stat(),path.stat()),root.stat().st_dev,root.stat().st_ino]))

META
