nvidia-smi
# CL800 step 3 (dispatch r2 section 3 step 3): start the driver once, detached (nohup setsid), after the owner's "开始".
# Gates first; writes only real_v13/launch_driver.sh (new file); the driver then writes real_v13/run/ and the rc file.
set -u
P=/home/thsxw/cl131/planted_signal_cl739
D=$P/real_v13
echo "DATE $(date -Iseconds)"
echo "UPTIME $(cat /proc/uptime)"
stop() { echo "STOP $*"; echo "=== end"; exit 3; }
AV=$(df -B1 --output=avail $P | tail -1 | tr -d ' ')
echo "DF_avail_bytes $AV"
# basis of the limit: 70 groups x ~59 MB (WALK_PLANTED_SIGNAL_20261128) ~ 4.1 GB + the dispatch's 5 GB stop line
[ "$AV" -ge 10000000000 ] || stop "avail below 10e9 bytes"
for f in run driver_rc.txt driver.stdout driver.stderr launch_driver.sh; do
  if test -e $D/$f; then stop "real_v13/$f exists"; fi
done
N=$(ps -u "$(id -un)" -o args= | grep -cE 'cl162\.run_plante[d]|cl162\.driver_plante[d]|s07_watchdo[g]')
echo "OWN_cl739_processes $N"
[ "$N" = "0" ] || stop "own cl739 processes present"
M=$(ps -eo comm= | grep -c 'cuda-mp[s]')
echo "MPS $M"
[ "$M" = "0" ] || stop "MPS daemon present"
C=$(sha256sum $D/driver_real.json | cut -d' ' -f1)
echo "CONFIG_sha $C"
[ "$C" = "4ef0201a5e6a91bab793d1dc8d81ff94a8f6ec7ac32ec9eecefc1967e2897985" ] || stop "config SHA differs"
cat > $D/launch_driver.sh <<'WEOF'
#!/bin/bash
# CL800 step 3 wrapper (dispatch r2 section 3 step 3): runs the driver once, detached by the caller with nohup setsid,
# working directory real_v13/code; stdout and stderr go to real_v13/driver.stdout / driver.stderr (not read before stage
# 3 ends); the exit code is written to real_v13/driver_rc.txt (temporary name first, then renamed).
D=/home/thsxw/cl131/planted_signal_cl739/real_v13
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd $D/code || { echo 97 > $D/driver_rc.txt.partial; mv $D/driver_rc.txt.partial $D/driver_rc.txt; exit 97; }
nice -n 19 $PY -B -m cl162.driver_planted --config $D/driver_real.json < /dev/null > $D/driver.stdout 2> $D/driver.stderr
rc=$?
echo $rc > $D/driver_rc.txt.partial
mv $D/driver_rc.txt.partial $D/driver_rc.txt
WEOF
W=$(sha256sum $D/launch_driver.sh | cut -d' ' -f1)
echo "WRAPPER_sha $W"
[ "$W" = "e332f7509c7d301ffc4313f4d5ae4a8db764ab88b69e9e300083129adcd9e5af" ] || stop "wrapper SHA differs (file left in place, not started)"
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader | sed 's/^/GPUAPP_before /'
cd $D && nohup setsid bash $D/launch_driver.sh > /dev/null 2>&1 < /dev/null &
echo "LAUNCHED $(date -Iseconds) uptime $(cat /proc/uptime)"
sleep 10
ps -u "$(id -un)" -o pid=,ppid=,etime=,args= | grep -E 'cl162\.driver_plante[d]|launch_drive[r]' | cut -c1-300 | sed 's/^/PROC /'
echo "DRIVER_processes $(ps -u "$(id -un)" -o args= | grep -cE 'cl162\.driver_plante[d]')"
if test -e $D/driver_rc.txt; then echo "DRIVER_RC present $(head -c 40 $D/driver_rc.txt)"; else echo "DRIVER_RC absent"; fi
echo "DATE $(date -Iseconds)"
echo "=== end"
