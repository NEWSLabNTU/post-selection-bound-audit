# CL286 s24: read-only. Epoch timing from the WOMD seed-20261008 v2 job's own logs; where its checkpoints live. Changes nothing.
D=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2; R=$D/runtime/womd-s20261008-v2
date -Ins
echo "=== ckpt dir fs"; df -B1 $R/checkpoints | tail -1; stat -c '%F %n' $D/runtime $R $R/checkpoints; readlink -f $R/checkpoints
echo "=== lineage tail"; wc -l $R/RUN_LINEAGE.jsonl; tail -n 3 $R/RUN_LINEAGE.jsonl | cut -c1-700
echo "=== lineage keys"; tail -n 1 $R/RUN_LINEAGE.jsonl | python3 -c "import json,sys;d=json.loads(sys.stdin.read());print(sorted(d))" 2>&1 | cut -c1-600
echo "=== console epoch-end lines"
tr '\r' '\n' < $D/job/console.log | grep -aE '^Epoch [0-9]+: 100%' | awk '{e=$2; last[e]=$0} END{for(k in last) print last[k]}' | sort -t' ' -k2,2n | cut -c1-220 | tail -n 60
echo "=== console non-tqdm tail"; tr '\r' '\n' < $D/job/console.log | grep -avE '[0-9]+%\|' | grep -av weights_only | tail -n 15 | cut -c1-250
echo "=== config path fields"; python3 - <<'PY' 2>&1 | cut -c1-200
import json
c=json.load(open('/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/configs/womd-s20261008-v2.json'))
def walk(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o[:5]): walk(v,p+'[%d]'%i)
    elif isinstance(o,str) and o.startswith('/'): print(p,'=',o)
walk(c)
PY
echo "=== /mnt/evo"; df -B1 /mnt/evo | tail -1
echo === end
