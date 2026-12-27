set -eu
date -Is
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
id -un
command -v tmux
test ! -e /home/thsxw/cl1203_wf_gpu1 && echo SLOT_ABSENT
/usr/bin/python3 -I -S -B - <<'PY'
import datetime, glob, json, time
p, = glob.glob('/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/runs/*/timing_rank0.jsonl')
with open(p, 'rb') as f:
    f.seek(0, 2)
    f.seek(max(0, f.tell() - 6000000))
    r = [json.loads(s) for s in f.read().split(b'\n')[1:-1]]
print('KEYS', list(r[-1]))
for n in (7200,3600,1800,600,0):
    a=next(v for v in r if v['end_s'] >= r[-1]['end_s']-n)
    print(n, {k:a[k] for k in a if k in ('batch_idx','step','global_step','epoch','epoch_idx','batch','end_s')}, 'age',round(time.perf_counter()-a['end_s'],1))
PY
