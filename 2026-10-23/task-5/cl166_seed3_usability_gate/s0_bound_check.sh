nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds
# CL166 step 0: read-only. Seed-3 training record bound source SHAs vs bound_seed2.json.
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
DD=/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008
WD=/home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008/formal-s20261008-v1
B=/home/thsxw/cl131/formal_s20261008/code/bound_seed2.json
echo "== job dir"; ls -la $DD/job < /dev/null
echo "== payload files"; find $DD -maxdepth 3 -name 'job_payload*.json' < /dev/null | sort
for f in $(find $DD -maxdepth 3 -name 'job_payload*.json' < /dev/null | sort); do sha256sum $f; done
echo "== bound json"; sha256sum $B
echo "== lineage"; sha256sum $WD/RUN_LINEAGE.jsonl
nice -n 19 $PY -I -B - "$DD" "$WD/RUN_LINEAGE.jsonl" "$B" <<'PY'
import json, sys, glob, os
dd, lin, bpath = sys.argv[1:4]
bound = json.load(open(bpath))
first = json.loads(open(lin).readline())
print('run_start kind', first.get('kind'))
def walk(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items():
            yield path + '/' + k, k, v
            yield from walk(v, path + '/' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from walk(v, '%s[%d]' % (path, i))
print('run_start keys', sorted(first.keys()))
for p, k, v in walk(first):
    if 'payload' in k or 'bound' in k or 'source' in k:
        print('run_start field', p, json.dumps(v)[:300])
sources = {}
for f in sorted(glob.glob(os.path.join(dd, '**', 'job_payload*.json'), recursive=True)):
    pl = json.load(open(f))
    for p, k, v in walk(pl):
        if k == 'bound_source_sha256' and isinstance(v, dict):
            sources[f + ':' + p] = v
print('payload bound_source_sha256 instances', len(sources))
allsame = True
for key, src in sources.items():
    diff = sorted(set(src) ^ set(bound)) + sorted(n for n in set(src) & set(bound) if src[n] != bound[n])
    print('compare', key, 'n_payload', len(src), 'n_bound', len(bound), 'differs', diff)
    allsame = allsame and not diff
print('STEP0', 'ALL_SAME' if (sources and allsame) else 'DIFFERENT_OR_MISSING')
PY
date -Iseconds
echo === end
