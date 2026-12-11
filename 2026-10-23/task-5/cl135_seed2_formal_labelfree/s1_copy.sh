nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
WD=/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1
R=$WD/runs/32f9d9371c094e85893cb4d83f001c13
cat $R/run_end_record.json < /dev/null; echo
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
    print('epoch',e,'steps',n,'loss_mean_per_step',m,'loss_mean_sample_weighted',w,'finite',all(math.isfinite(v) for v,_,_ in xs),'lr',sorted({float.fromhex(h) for _,_,h in xs}))
PY
C=/home/thsxw/cl131/formal_s20261007
test -e $C/ckpt && { echo "STOP: $C/ckpt exists"; exit 3; }
mkdir -p $C/ckpt
SRC=$WD/checkpoints/epoch=100-b32f9d9371c094e85.ckpt
stat -c '%s %Y' "$SRC"
cp -p "$SRC" $C/ckpt/ < /dev/null
got=$(sha256sum $C/ckpt/epoch=100-b32f9d9371c094e85.ckpt | cut -c1-64)
want=e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645
echo "copy_sha=$got want=$want"
[ "$got" = "$want" ] && echo SHA_OK || { echo SHA_MISMATCH; rm -f /home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt; }
ls -la $C/ckpt
echo === end
