B=/home/thsxw/cl131; F=$B/policy_pipeline_v1_0/features
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
head -c 600 $F/eval_windows.csv; echo; echo ---
head -c 300 $F/windows_index.csv; echo; echo ---
head -c 400 $F/hcv_windows.csv; echo; echo ---
for s in 20261006 20261007 20261008; do echo "== $s"; cat $B/formal_s$s/ledger/HEADER.json; echo; head -c 300 $B/formal_s$s/ledger/LEDGER.jsonl; echo; done
echo --- cache; cat $B/formal_s20261007/cache_v2/HEADER.json | head -c 1500; echo; head -c 400 $B/formal_s20261007/cache_v2/WINDOWS.jsonl; echo
cd /tmp && nice -n 19 $PY -I -B - <<'EOF'
import json, numpy as np, sys
B='/home/thsxw/cl131/formal_s20261006/ledger'
row=json.loads(open(B+'/LEDGER.jsonl').readline())
z=np.load(B+'/'+row['file'], allow_pickle=False)
for k in z.files:
    a=z[k]; print(k, a.dtype, a.shape)
side=json.loads(bytes(z['side_json']).decode())
print(sorted(side.keys()))
EOF
which strace ltrace 2>&1 | head -3; ulimit -c; cat /proc/sys/kernel/core_pattern; id; umask
ls -ld $B/cl449* 2>/dev/null; echo end
