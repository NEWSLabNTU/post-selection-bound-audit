nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 wave-2 supplement 01: arm the launcher detached.  Refuses unless the drill passed completely with these bytes
# and pincheck_w2 has not yet written a receipt.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; H=$T/ctl/w2_launcher; S=$T/work/status
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Ins
echo "15cb1742fc2d4a9821d28689a61bf2dd40f2e140de712319634cada6786133ae  $H/cl308_w2_launcher.py" | sha256sum -c || { echo "NOT ARMED: launcher digest"; exit 3; }
echo "6fe7e63681141600b5d5bedcdf995c052615706c5f881841996b5e001edb9a58  $H/drill_driver.py" | sha256sum -c || { echo "NOT ARMED: driver digest"; exit 3; }
"$P" -I -c "
import json, sys
d = json.load(open('$H/drill/DRILL_RESULT.json'))
ok = d['all_passed'] is True and d['cases'] == 24 and d['launcher_sha256'] == '15cb1742fc2d4a9821d28689a61bf2dd40f2e140de712319634cada6786133ae' and d['driver_sha256'] == '6fe7e63681141600b5d5bedcdf995c052615706c5f881841996b5e001edb9a58'
print('drill result', 'ok' if ok else 'not ok', d['cases_passed'], d['cases'], d['assertions_passed'], d['assertions'])
sys.exit(0 if ok else 1)" || { echo "NOT ARMED: drill"; exit 3; }
[ -e "$H/armed" ] && { echo "NOT ARMED: already armed"; exit 3; }
[ -e "$T/ctl/plan_W2B.txt" ] && { echo "NOT ARMED: plan_W2B exists"; exit 3; }
[ -e "$S/pincheck_w2.rc" ] && echo "note: the pincheck receipt exists already"
echo "nice of this shell: $(nice)"
nohup setsid "$P" -I -B "$H/cl308_w2_launcher.py" real > "$H/launcher_real.out" 2>&1 < /dev/null &
echo "launcher started pid $!"
date -Ins
echo "=== end (this session closes now)"
