nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# CL308 wave-2 supplement 01: install the launcher and its drill under ctl/w2_launcher (outside code/), run the read-only
# probe, start the drill detached, and leave at once.  Starts no real stage.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; H=$T/ctl/w2_launcher
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Ins
mkdir "$H" || { echo "STOP: w2_launcher exists"; exit 3; }
@PAYLOAD_LAUNCHER@
@PAYLOAD_DRIVER@
echo "15cb1742fc2d4a9821d28689a61bf2dd40f2e140de712319634cada6786133ae  $H/cl308_w2_launcher.py" | sha256sum -c || { echo "STOP: launcher digest"; exit 3; }
echo "6fe7e63681141600b5d5bedcdf995c052615706c5f881841996b5e001edb9a58  $H/drill_driver.py" | sha256sum -c || { echo "STOP: driver digest"; exit 3; }
chmod 444 "$H/cl308_w2_launcher.py" "$H/drill_driver.py"
echo "--- probe (read-only, real providers)"
"$P" -I -B "$H/cl308_w2_launcher.py" probe || { echo "STOP: probe failed"; exit 3; }
mkdir "$H/drill"
nohup setsid "$P" -I -B "$H/drill_driver.py" > "$H/drill/DRILL_OUTPUT.txt" 2>&1 < /dev/null &
echo "drill driver started pid $!"
date -Ins
echo "=== end (this session closes now)"
