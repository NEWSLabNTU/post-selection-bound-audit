#!/bin/bash
set -euo pipefail
N=/root/autodl-tmp/autobot_data_check_v1
S=/root/autodl-tmp/autobot_prepare_v1
export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=20261013 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
test -n "${SSH_AUTH_SOCK:-}"
SSH='ssh -p 52950 -o BatchMode=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=/root/autodl-tmp/autobot_data_check_v1/item8/known_hosts'
remote=root@connect.bjb2.seetacloud.com
start=$(date +%s.%N)
nice -n 19 rsync -avhP -e "$SSH" "$remote:$N/item8/speed_test.bin" "$N/item8/" > "$N/logs/speed_test.log" 2>&1
end=$(date +%s.%N)
/root/miniconda3/envs/autobot_v1/bin/python -B - "$start" "$end" <<'PY'
import sys,json
from pathlib import Path
dt=float(sys.argv[2])-float(sys.argv[1]);speed=100/dt
Path('/root/autodl-tmp/autobot_data_check_v1/item8/speed.json').write_text(json.dumps(dict(bytes=100000000,seconds=dt,MB_per_s=speed,comparison_local_single_MB_per_s=0.3,clearly_faster=speed>0.6)))
print('DIRECT_SPEED_MB_PER_S',speed)
assert speed>0.6,'not clearly faster; stop transfer'
PY
# Remove only this round's two dedicated random test files.
rm -- "$N/item8/speed_test.bin"
$SSH "$remote" "rm -- $N/item8/speed_test.bin"
nice -n 19 rsync -avhP --ignore-existing --no-perms --no-owner --no-group --omit-dir-times -e "$SSH" --files-from="$N/item8/cache_paths.txt" "$remote:$S/" "$S/" > "$N/logs/rsync_cache.log" 2>&1
echo CACHE_TRANSFER_FINISHED
nice -n 19 /root/miniconda3/envs/autobot_v1/bin/python -B "$N/code/verify_transfer.py"
echo CACHE_HASH_VERIFIED
