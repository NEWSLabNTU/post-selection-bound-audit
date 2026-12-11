nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
R=/mnt/disk1/thsxw/cl680_mtr_pilot
C=$R/cl711
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
TAG=smoke
echo "CLOCK $(date -Iseconds) LOADAVG $(cat /proc/loadavg) TAG $TAG"
AVAIL=$(df -B1 --output=avail /mnt/disk1 | tail -1 | tr -d ' ')
echo "DF_AVAIL $AVAIL floor 4000000000000"
if [ "$AVAIL" -lt 4000000000000 ]; then echo DF_GATE_FAIL; exit 3; fi
if [ "$(cat $C/selftest/selftest_rc.txt)" != "0" ] || [ -e "$C/$TAG" ] || [ -e "$C/rec_$TAG" ]; then echo LAYOUT_OR_SELFTEST_UNEXPECTED; exit 3; fi
G1=$(sha256sum < "$C/code/cl711_map_counts.py" | cut -d' ' -f1)
echo "CODE main $G1 expected 2da0e8830c7a9500d058d7331372370d872ca8c0d3f7e6dc57ec0c02c07bb268"
if [ "$G1" != "2da0e8830c7a9500d058d7331372370d872ca8c0d3f7e6dc57ec0c02c07bb268" ]; then echo CODE_MISMATCH; exit 4; fi
export PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR="$R/cache/mpl" XDG_CACHE_HOME="$R/cache" TMPDIR="$C/tmp"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 16777216
cd "$C/tmp"
setsid nohup ionice -c2 -n7 nice -n 19 $PY -B "$R/code/run_measured.py" "$C/rec_$TAG" "$C/$TAG" 10800 -- $PY -B -u "$C/code/cl711_map_counts.py" count "$R/code" "$R/code/plan_a.json" 38fbdbe73ed480ad231f6d5219b2c32ce986d3f46c618815690465110614d35c "$C/inputs/wayformer_read_config.json" e53e3ffaaf333fa1507d08b1d7628de89673b3be49ebf56bfe5bf6f9ed3fc3fd "$C/$TAG" --limit-scenes 5 > "$C/launch_$TAG.log" 2>&1 < /dev/null &
echo "$!" > "$C/runner_$TAG.pid"
echo "LAUNCHED_PID $(cat $C/runner_$TAG.pid)"
sleep 20
ps -u "$(id -un)" -o pid,ppid,etimes,ni,stat,pcpu,rss,args | grep -E 'run_measured|cl711_map_counts' | grep -v grep | cut -c1-220
ls -la "$C" "$C/rec_$TAG" 2>&1
tail -n 5 "$C/rec_$TAG/child_stdout.txt" 2>&1 | cut -c1-300
echo "CLOCK_END $(date -Iseconds)"
