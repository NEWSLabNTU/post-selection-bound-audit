nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds
# CL182 §3 (as CL178): seed-1 B6 run1 then run2 (each one truth read; unlock purpose scoring), then byte compare.
# Launched only after window_quantities.csv (seed-1 descriptives) is written and its SHA checked (CL182 §4).
C6=/home/thsxw/cl131/formal_s20261006; K=$C6/cl182; W=$K/b6; C7=/home/thsxw/cl131/formal_s20261007
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
WQ=$K/desc/out/window_quantities.csv
cd $W || exit 3
grep -q "^preflight_rc=0$" $W/stage.rc || { echo "STOP: preflight not ok"; exit 3; }
test -e $W/run1 && { echo "STOP: run1 exists"; exit 3; }
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
grep -q "^run_rc=0$" $K/desc/stage.rc || { echo "STOP: desc not finished"; exit 3; }
chk $WQ a76776ad2f557dfaccde9a68a8ff69dc0cfe8858094b2f819e9a5018e462a29a
chk $W/cl178_b6.py ad152d17a84eff6983999817a932c8e1cc4f05a0f99ed749408f31a296bba495
chk $W/common.args 1399a4a1073588fcb255ec92ceb24d5e8b09fce5906f835f454e332793a01d40
chk $K/unlock_scoring.json a9b85f658b2f6e592cc49bfea726838aedb81adeee92558e2f3e8fd594db8ec0
APPS=$(nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader)
EMPTY=""; BEST=""; BESTFREE=-1
while IFS=, read gi gbus gfree; do
  gi=$(echo $gi|tr -d ' '); gbus=$(echo $gbus|tr -d ' '); gfree=$(echo $gfree|tr -d ' ')
  n=$(echo "$APPS" | grep -c "$gbus")
  echo "gpu$gi bus=$gbus free_mib=$gfree other_procs=$n"
  echo "$APPS" | grep "$gbus" | while IFS=, read b p m; do echo "  pid=$p mem=$m user=$(ps -o user= -p $p) cmd=$(ps -o args= -p $p | cut -c1-100)"; done
  [ "$n" -eq 0 ] && EMPTY="$EMPTY $gi"
  [ "$gfree" -gt "$BESTFREE" ] && { BESTFREE=$gfree; BEST=$gi; }
done <<< "$(nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits)"
set -- $EMPTY
if [ $# -ge 1 ]; then G=$1; elif [ "$BESTFREE" -ge 8192 ]; then G=$BEST; else echo "STOP: no card with >= 8 GiB free"; exit 5; fi
echo "GPU_CHOICE runs=gpu$G"
cat > $W/runs.sh <<RUN
cd $W
export CUDA_VISIBLE_DEVICES=$G CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH=$C7/code MPLCONFIGDIR=$W/mpl
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader > $W/apps_at_runs.txt
for r in 1 2; do
  echo "run\${r}_start=\$(date -Iseconds)" >> stage.rc
  /usr/bin/time -v -o run\$r.time $PY -B $W/cl178_b6.py run \$(cat $W/common.args) --window-table $WQ --unlock-json $K/unlock_scoring.json --out $W/run\$r < /dev/null > run\$r.stdout 2> run\$r.stderr
  echo "run\${r}_rc=\$?" >> stage.rc
  echo "run\${r}_end=\$(date -Iseconds)" >> stage.rc
done
cmp run1/records.csv run2/records.csv && cmp run1/SUMMARY.json run2/SUMMARY.json; echo "cmp_rc=\$?" >> stage.rc
sha256sum run1/records.csv run2/records.csv run1/SUMMARY.json run2/SUMMARY.json > runs.sha256
RUN
cat $W/runs.sh; sha256sum $W/runs.sh
nohup setsid sh $W/runs.sh < /dev/null > $W/runs_wrapper.log 2>&1 & echo $! > $W/runs.pid
sleep 20; nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader; ps -eo pid,args | grep cl178_b6.py | grep -v grep | cut -c1-120
date -Iseconds
echo === end
