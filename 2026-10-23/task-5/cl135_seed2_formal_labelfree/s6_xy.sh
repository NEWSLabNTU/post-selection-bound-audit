nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
C=/home/thsxw/cl131/formal_s20261007; D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd $C/code
env PYTHONPATH=$C/code $PY -B - <<'PY'
import csv,numpy as np
from cl131 import cache_build as CB
rows=list(csv.DictReader(open('MAP_TIE_ORDER_403_RECORDS.csv')))
D='/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133'
new,old=CB.H5InputSource(D+'/h5_b1/0.h5'),CB.H5InputSource(D+'/data/h5/dev-v1-autobot-full/0.h5')
F=('map_polylines','map_polylines_mask')
xy_equal=chan_only=0; rows_xy_diff=[]
for r in rows:
    a=new.read(r['new_group_name'],F); b=old.read(r['old_group_name'],F)
    ma,mb=np.asarray(a['map_polylines']),np.asarray(b['map_polylines'])
    if np.array_equal(ma[...,:2],mb[...,:2]): xy_equal+=1
    else: rows_xy_diff.append((r['scenario_id'],r['center_objects_id'],int(np.any(ma[...,:2]!=mb[...,:2],axis=(1,2)).sum())))
print('records',len(rows),'map xy (AutoBot input channels) equal',xy_equal,'xy differ',len(rows_xy_diff),rows_xy_diff[:5])
print('fields opened',sorted({f for _,f in new.opened}|{f for _,f in old.opened}))
PY
echo === end
