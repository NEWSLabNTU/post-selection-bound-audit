nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
WD=/home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008/formal-s20261008-v1
R=$WD/runs/64f61b32ff894cdf84b2b2a62ae316b6
ls -la $R < /dev/null
cat $R/run_end_record.json < /dev/null; echo
tail -n 3 $R/run_events.jsonl < /dev/null | cut -c1-600
grep -o '"max_allocated[^,]*,[^,]*' $R/run_events.jsonl | tail -n 2
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - $R/step_log_rank0.jsonl <<'PY'
import json,struct,sys,math
by={}
for l in open(sys.argv[1]):
    r=json.loads(l)
    e=r['epoch']
    if e not in (1,99,100): continue
    v=struct.unpack('<f',bytes.fromhex(r['loss_hex']))[0]
    by.setdefault(e,[]).append((v,r['indices_count'],r['lr_hex'][0]))
for e,xs in sorted(by.items()):
    n=len(xs); m=sum(v for v,_,_ in xs)/n; w=sum(v*c for v,c,_ in xs)/sum(c for _,c,_ in xs)
    print('epoch',e,'steps',n,'loss_mean_per_step',m,'loss_mean_sample_weighted',w,'finite',all(math.isfinite(v) for v,_,_ in xs),'lr',sorted({float.fromhex(h) for _,_,h in xs}), sorted({h for _,_,h in xs}))
PY
C=/home/thsxw/cl131/formal_s20261008
test -e $C && { echo "STOP: $C exists"; exit 3; }
mkdir -p $C/ckpt
SRC=$WD/checkpoints/epoch=100-b64f61b32ff894cdf.ckpt
stat -c '%s %Y' "$SRC"
cp -p "$SRC" $C/ckpt/ < /dev/null
got=$(sha256sum $C/ckpt/epoch=100-b64f61b32ff894cdf.ckpt | cut -c1-64)
want=2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381
echo "copy_sha=$got want=$want"
[ "$got" = "$want" ] && echo SHA_OK || { echo SHA_MISMATCH; rm -f /home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt; }
ls -la $C/ckpt
echo === end
