nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 resume: read-only.  Epoch boundary records from training log files; CL307 latest state.
date -Ins
R=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2
L=$R/job/console.log
grep -oE '"(section|kind|event)": ?"[a-z_]+"' "$L" | sort | uniq -c | sort -rn | head -30
grep -oE '"(kind|event)":"[a-z_]+"' $R/runtime/womd-s20261008-v2/RUN_LINEAGE.jsonl | sort | uniq -c
echo "--- lineage epochs >= 55"
python3 - <<'PY'
import json
for l in open('/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/RUN_LINEAGE.jsonl'):
    r=json.loads(l)
    if r.get('epoch',0)>=54:
        print({k:v for k,v in r.items() if k not in ('prev_same_branch','checkpoint_path','checkpoint_sha256')})
PY
echo "--- console epoch-ish records (non gpu_sample) last 30"
grep -v '"gpu_sample"' "$L" | grep -iE 'epoch' | tail -n 30 | cut -c1-330
C=/home/thsxw/cl131/cl307_womd_recompute
echo "--- cl307 work_v7"; find $C/work_v7 -maxdepth 2 -printf '%TY-%Tm-%Td %TT %s %p\n' | sort | tail -15
echo === end
