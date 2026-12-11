nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
C=/home/thsxw/cl131/formal_s20261007; D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
which time /usr/bin/time 2>&1 | head -2
cd $C/code
env PYTHONPATH=$C/code $PY -B - <<'PY'
import json,os
from cl131 import cache_build as CB
ws=CB.read_window_list('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz')
done={json.loads(l)['window_id'] for l in open('/home/thsxw/cl131/formal_s20261007/cache/WINDOWS.jsonl')}
order=[w['window_id'] for w in ws]
print('done',len(done),'first_not_done_index',[i for i,w in enumerate(order) if w not in done][:3])
nxt=[w for w in ws if w['window_id'] not in done][:3]
man=CB.read_manifest('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json')
for w in nxt:
    e=man[(w['recording_id'],w['anchor_us'])]
    p='/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/scenarios/'+os.path.basename(e['path'])
    print(w['window_id'], e['scenario_id'], os.path.getsize(p))
open('/home/thsxw/cl131/formal_s20261007/work/next_window.txt','w').write(nxt[0]['window_id']+'\n')
PY
ps -eo user,pid,rss,etime,args --sort=-rss | head -8 | cut -c1-150
cat /proc/meminfo | head -3
echo === end
