nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL268 stage 2: read-only status.  Only whitelisted log lines (integer / boolean / fixed-string fields) are printed.
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader,nounits
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader,nounits); do ps -o user=,pid=,etime=,comm= -p "$p"; done
O=/mnt/evo/thsxw/womd_train/cl268_trbias/stage2; LG=$O/logs; V=/home/thsxw/cl131/cl268_trbias/v2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Iseconds
cat /home/thsxw/cl131/cl268_trbias/stage2/GPU_SELECTED.txt
for f in ckptcheck.started ckptcheck.done ckptcheck.rc run.started run.done run.rc; do test -f $LG/$f && echo "$f: $(cat $LG/$f)"; done
pgrep -u thsxw -f 'cl268_train_womd.py' -a | cut -c1-200
cd $V/code && CL268_TEST_ROOT=$O/logs PYTHONDONTWRITEBYTECODE=1 $PY -B - <<'PY'
import os, re, sys
sys.argv = ['x']
import test_cl268 as T
L = '/mnt/evo/thsxw/womd_train/cl268_trbias/stage2/logs/'
for nm in ('ckptcheck', 'run'):
    p = L + nm + '.stderr'
    if not os.path.exists(p):
        continue
    lines = open(p, errors='replace').read().splitlines()
    bad = [x for x in lines if not T.line_ok(x)]
    print(nm, 'stderr lines', len(lines), 'non-whitelisted', len(bad), 'stdout bytes', os.path.getsize(L + nm + '.stdout'))
    for x in bad[:10]:
        print('  masked:', re.sub(r'\d', '#', x)[:200])
    ok = [x for x in lines if T.line_ok(x)]
    print('  run_root events', sum('"run_root"' in x for x in ok))
    for x in ok[-3:]:
        print('  ', x)
PY
du -sb $O 2>/dev/null
df -B1 --output=avail /mnt/evo | tail -1
echo "=== end"
