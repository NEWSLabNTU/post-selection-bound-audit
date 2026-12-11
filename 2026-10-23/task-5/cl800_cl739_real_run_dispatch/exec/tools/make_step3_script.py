"""CL800 tool (not a check): builds remote/s800_step3_launch.sh from remote/launch_driver.sh.  The launch script checks
on 241, before anything runs: df >= 10e9, none of run/, driver_rc.txt, driver.stdout, driver.stderr, launch_driver.sh
exists, no own cl162.run_planted / cl162.driver_planted / s07_watchdog process, no MPS daemon, the deployed config has
the SHA-256 computed here; it then writes the wrapper, checks the wrapper's SHA-256 (computed here) and only then starts
it with nohup setsid, and read-only confirms the driver process.  Refuses to overwrite.
usage: python -I -B make_step3_script.py EXEC_DIR"""
import hashlib
import os
import sys

X = sys.argv[1]
out = os.path.join(X, 'remote', 's800_step3_launch.sh')
if os.path.exists(out):
    sys.exit('refusing to overwrite %s' % out)
wrapper = open(os.path.join(X, 'remote', 'launch_driver.sh'), 'rb').read()
assert b'\r' not in wrapper and wrapper.endswith(b'\n')
w_sha = hashlib.sha256(wrapper).hexdigest()
c_sha = hashlib.sha256(open(os.path.join(X, 'remote', 'driver_real.json'), 'rb').read()).hexdigest()
script = r'''nvidia-smi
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
[ "$C" = "__CSHA__" ] || stop "config SHA differs"
cat > $D/launch_driver.sh <<'WEOF'
__WRAPPER__WEOF
W=$(sha256sum $D/launch_driver.sh | cut -d' ' -f1)
echo "WRAPPER_sha $W"
[ "$W" = "__WSHA__" ] || stop "wrapper SHA differs (file left in place, not started)"
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader | sed 's/^/GPUAPP_before /'
cd $D && nohup setsid bash $D/launch_driver.sh > /dev/null 2>&1 < /dev/null &
echo "LAUNCHED $(date -Iseconds) uptime $(cat /proc/uptime)"
sleep 10
ps -u "$(id -un)" -o pid=,ppid=,etime=,args= | grep -E 'cl162\.driver_plante[d]|launch_drive[r]' | cut -c1-300 | sed 's/^/PROC /'
echo "DRIVER_processes $(ps -u "$(id -un)" -o args= | grep -cE 'cl162\.driver_plante[d]')"
if test -e $D/driver_rc.txt; then echo "DRIVER_RC present $(head -c 40 $D/driver_rc.txt)"; else echo "DRIVER_RC absent"; fi
echo "DATE $(date -Iseconds)"
echo "=== end"
'''.replace('__WRAPPER__', wrapper.decode('utf-8')).replace('__WSHA__', w_sha).replace('__CSHA__', c_sha)
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    f.write(script)
print('wrote %s wrapper_sha %s config_sha %s' % (out, w_sha, c_sha))
