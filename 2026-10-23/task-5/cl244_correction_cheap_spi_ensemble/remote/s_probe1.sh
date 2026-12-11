date -Iseconds
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
test -e /home/thsxw/cl131/cl244_corr && echo "TARGET_EXISTS" || echo "target_absent_ok"
F=/home/thsxw/cl131/policy_pipeline_v1_0/features
sha256sum $F/eval_windows.csv
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 $PY - <<'PYX'
import csv, collections
r = list(csv.DictReader(open('/home/thsxw/cl131/policy_pipeline_v1_0/features/eval_windows.csv', encoding='utf-8')))
print('eval windows', len(r), 'columns', list(r[0].keys()))
nw = collections.Counter(int(x['N_w']) for x in r if int(x['L_w']) == 0)
print('L_w=0 windows', sum(nw.values()), '| N_w==14', nw.get(14, 0), '| N_w<14', sum(v for k, v in nw.items() if k < 14), '| N_w==0', nw.get(0, 0))
print('N_w distribution among L_w=0:', sorted(nw.items()))
PYX
