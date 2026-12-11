nvidia-smi
set -u
R=/mnt/disk1/thsxw/cl680_mtr_pilot
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "CLOCK $(date -Iseconds) LOADAVG $(cat /proc/loadavg)"
AVAIL=$(df -B1 --output=avail /mnt/disk1 | tail -1 | tr -d ' ')
echo "DF_AVAIL $AVAIL floor 4000000000000"
if [ "$AVAIL" -lt 4000000000000 ]; then echo DF_GATE_FAIL; exit 3; fi
if [ ! -d "$R/code" ] || [ -e "$R/a" ]; then echo TASK_LAYOUT_UNEXPECTED; exit 3; fi
for f in mtr_build.py run_measured.py plan_a.json; do echo "CODE $(sha256sum $R/code/$f)"; done
GOT=$(sha256sum < "$R/code/plan_a.json" | cut -d' ' -f1)
if [ "$GOT" != "38fbdbe73ed480ad231f6d5219b2c32ce986d3f46c618815690465110614d35c" ]; then echo PLAN_MISMATCH; exit 4; fi
mkdir "$R/a" "$R/a/out" "$R/a/work"
export PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR="$R/cache/mpl" XDG_CACHE_HOME="$R/cache" TMPDIR="$R/tmp"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 16777216
cd "$R/tmp"
setsid nohup ionice -c2 -n7 nice -n 19 $PY -B "$R/code/run_measured.py" "$R/a/rec" "$R/a/out" 10800 -- $PY -B "$R/code/mtr_build.py" "$R/code/plan_a.json" 38fbdbe73ed480ad231f6d5219b2c32ce986d3f46c618815690465110614d35c > "$R/a/launch.log" 2>&1 < /dev/null &
echo "LAUNCHED_PID $!"
echo "$!" > "$R/a/runner.pid"
sleep 20
ps -o pid,ppid,etimes,ni,stat,pcpu,rss,args -p "$(cat $R/a/runner.pid)" --ppid "$(cat $R/a/runner.pid)" | cut -c1-260
ls -la "$R/a" "$R/a/out" "$R/a/rec" 2>&1
echo "CLOCK_END $(date -Iseconds)"
