nvidia-smi --query-gpu=index,memory.used --format=csv
# Read-only: where the checkpoints of MTR nuPlan seed 20261006 are, and whether the last one equals its lab-drive copy.  Copies and changes nothing.
set -u
R=/tmp3/thsxw_mtr_formal
N=/home/thsxw/labdrive_home/mtr_formal/nuplan/20261006
date -Is
for d in $R/runs/cl829-mtr-nuplan-s20261006-a*; do echo "== $d"; ls $d; ls -la $d/checkpoints 2>/dev/null | tail -n 4; ls $d/checkpoints 2>/dev/null | grep -v json | wc -l; du -sh $d/checkpoints; done
echo "== lab drive"; ls $N | wc -l; ls -la $N | tail -n 4; du -sh $N
/usr/bin/python3 -I -S -B - <<'PY'
import glob, json
for f in sorted(glob.glob('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a*/RUN_LINEAGE.jsonl')):
    rows = [json.loads(x) for x in open(f) if x.strip()]
    done = [r for r in rows if r.get('checkpoint_path')]
    print('LINEAGE', f, 'epochs', [r['epoch'] for r in done][:1], '..', [r['epoch'] for r in done][-1:], 'lines', len(done))
    if done:
        r = done[-1]
        print('LAST', json.dumps({k: r.get(k) for k in ('epoch', 'checkpoint_path', 'checkpoint_sha256', 'checkpoint_replica')}))
PY
date -Is
echo READ_DONE
