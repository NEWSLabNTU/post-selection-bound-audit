nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: newest files of the seed-08 folder on the lab drive (names only), start and end times of the four development ledgers
L=/home/thsxw/labdrive_home/mtr_formal/nuplan
date -Is
echo "== seed 08 newest"; timeout 30 ls -t $L/20261008/a0002 2>&1 | head -n 14; echo "count $(timeout 30 ls $L/20261008/a0002 | grep -c 'ckpt.replica$')"
for k in formal_s06 certificate_s06 formal_s07 certificate_s07; do d=$L/ledgers_4090_20261212/prod_$k; echo "== $k"; timeout 20 ls -l --time-style=full-iso $d | awk 'NR>1 {print $5, $6, substr($7,1,8), $9}'; timeout 20 python3 - "$d" <<'P'
import json, sys
r = json.load(open(sys.argv[1] + '/RESULT.json'))
print({k: r[k] for k in r if k in ('actions', 'windows', 'seconds', 'elapsed_s', 'since_go_s', 'wall_s', 'n_actions', 'started', 'ended', 'begun', 'finished', 'workers_n')})
P
done
echo "== input folder"; timeout 20 ls -la $L/dev_input_20261212 | cut -c1-120
echo READ_DONE
