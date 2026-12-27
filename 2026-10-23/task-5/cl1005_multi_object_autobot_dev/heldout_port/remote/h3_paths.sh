# read only: the eight paths of supplement CL1184 and the apply configuration; digests, names and settings only
date -Iseconds; nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader; df -B1 --output=target,avail /home /mnt/evo
B=/home/thsxw/cl131
for f in "$B/formal_s20261006/ckpt/epoch=100-b067089d59cd14d7d.ckpt" "$B/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt" "$B/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt" $B/formal_s2026100{6,7,8}/code/bound_seed2.json; do sha256sum "$f"; done
python3 -I -B - <<'PY'
import json
b=json.load(open('/home/thsxw/cl131/formal_s20261006/code/bound_seed2.json')); print('bound', type(b).__name__, list(b)[:40])
import os,glob
W='/home/thsxw/cl999_ho7b_decision/inputs'
for d,_,fs in os.walk(W):
    for f in sorted(fs): print('INPUT', os.path.relpath(os.path.join(d,f),W), os.path.getsize(os.path.join(d,f)))
def red(x,d=0):
    if isinstance(x,dict): return {k:red(v,d+1) for k,v in list(x.items())[:40]}
    if isinstance(x,list): return [red(v,d+1) for v in x[:3]]+(['..%d'%len(x)] if len(x)>3 else [])
    return x if not isinstance(x,str) or len(x)<220 else x[:60]+'..'
for p in glob.glob(W+'/**/*onfig*.json',recursive=True): print('CONFIG',p); print(json.dumps(red(json.load(open(p))),indent=1))
PY
E=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128; $E/bin/python -I -B -c 'import sys,numpy,scipy,h5py;print(sys.version.split()[0],numpy.__version__,scipy.__version__,h5py.__version__)'
ls -la /home/thsxw/cl131/cl1005_multiobj; which bwrap strace tmux; ls -d /home/thsxw/cl131/cl1005_multiobj/heldout 2>&1
W=/home/thsxw/cl999_ho7b_decision; du -sb $W/private_ho7b_a1 $W/ledger_s20261006 $W/cache
