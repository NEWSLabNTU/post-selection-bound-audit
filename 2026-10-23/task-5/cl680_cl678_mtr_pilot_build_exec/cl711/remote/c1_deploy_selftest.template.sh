nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
R=/mnt/disk1/thsxw/cl680_mtr_pilot
C=$R/cl711
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "CLOCK $(date -Iseconds) LOADAVG $(cat /proc/loadavg)"
AVAIL=$(df -B1 --output=avail /mnt/disk1 | tail -1 | tr -d ' ')
echo "DF_AVAIL $AVAIL floor 4000000000000"
if [ "$AVAIL" -lt 4000000000000 ]; then echo DF_GATE_FAIL; exit 3; fi
if [ ! -d "$R/code" ] || [ ! -e "$R/a/out/0.h5" ] || [ -e "$C" ]; then echo TASK_LAYOUT_UNEXPECTED; exit 3; fi
echo '== A-segment inputs (must equal the stage report)'
sha256sum "$R/code/plan_a.json" "$R/code/mtr_build.py" "$R/code/mtr_read_config.json" "$R/a/out/build_receipt.json"
GOT=$(sha256sum < "$R/code/plan_a.json" | cut -d' ' -f1)
if [ "$GOT" != "__PLAN_SHA__" ]; then echo PLAN_MISMATCH; exit 4; fi
mkdir "$C" "$C/code" "$C/inputs" "$C/tmp" "$C/selftest"
echo '__B64_MAIN__' | base64 -d > "$C/code/cl711_map_counts.py"
echo '__B64_WF__' | base64 -d > "$C/inputs/wayformer_read_config.json"
G1=$(sha256sum < "$C/code/cl711_map_counts.py" | cut -d' ' -f1)
G2=$(sha256sum < "$C/inputs/wayformer_read_config.json" | cut -d' ' -f1)
echo "DEPLOYED main $G1 expected __SHA_MAIN__"
echo "DEPLOYED wf_cfg $G2 expected __SHA_WF__"
if [ "$G1" != "__SHA_MAIN__" ] || [ "$G2" != "__SHA_WF__" ]; then echo DEPLOY_MISMATCH; exit 5; fi
export PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR="$R/cache/mpl" XDG_CACHE_HOME="$R/cache" TMPDIR="$C/tmp"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 16777216
cd "$C/tmp"
ionice -c2 -n7 nice -n 19 $PY -B -u "$C/code/cl711_map_counts.py" selftest "$R/code" "$R/code/plan_a.json" __PLAN_SHA__ "$C/inputs/wayformer_read_config.json" __SHA_WF__ > "$C/selftest/selftest_stdout.txt" 2> "$C/selftest/selftest_stderr.txt"
echo $? > "$C/selftest/selftest_rc.txt"
echo "== selftest rc $(cat $C/selftest/selftest_rc.txt)"
cat "$C/selftest/selftest_stdout.txt"
echo '== selftest stderr tail'; tail -n 5 "$C/selftest/selftest_stderr.txt" | cut -c1-300
ls -la "$C" "$C/code" "$C/inputs" "$C/selftest" "$C/tmp"
echo "CLOCK_END $(date -Iseconds)"
