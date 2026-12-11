# CL772 s37: rebuild of the 28 listed seed-20261008 windows on GPU0 (supplement 03), attempt 1, then rows R2/R3/R4.
# Same tool, cache, checkpoint, precision and determinism settings as the relaunch script b/run_b_resume_s20261008.sh (each value is
# checked to appear in that script); batch 1; only the output dir (b/rebuild_s02_a1/ledger) and --windows r_list/LIST.txt differ.
# GPU1 is not used. Before the start GPU0 may hold no compute process other than pid 867978 (cl162.run_planted, named by supplement
# 03); otherwise nothing starts. During the rebuild a monitor writes every 10 s GPU0's utilization and memory (util.log) and each
# compute process on GPU0 with its owner (procs.log), and this run's pids (own_pids.txt); snapshots before and after.
# Time limit: max(1800 s, 3 x actions / 150 per s). Basis: the batch-1 rate measured on GPU0 alone was 150-156 actions/s (#127).
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
O=$D/b/rebuild_s02_a1
BUS=00000000:02:00.0
RS=$D/b/run_b_resume_s20261008.sh
test -e $O && { echo "STOP: $O exists"; exit 3; }
echo "$(sha256sum $D/r_list/LIST.txt | cut -d' ' -f1)" | grep -q '^3cd7898bddb5019d52801f5dc51e3157bda8fa948d36b4eb8b784680d157d6e9$' || { echo "STOP: LIST.txt digest is not the recorded one"; exit 3; }
echo "==== LIST.json (written by s35, before this rebuild)"
cat $D/r_list/LIST.json
echo
sha256sum $D/r_list/LIST.json $RS
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
CK='$B/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt'
CS=2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381
for s in "PY=$PY" "UR=$UR" "--checkpoint $CK" "--checkpoint-sha256 $CS" "CUBLAS_WORKSPACE_CONFIG=:4096:8" \
         "--device cuda:0 --matmul-precision highest --batch-size 1 --store xy30" "--cache \$B/formal_s20261007/cache_v2" \
         "--bound-json \$B/formal_s20261007/code/bound_seed2.json" "CUDA_VISIBLE_DEVICES=0"; do
  grep -q -F -- "$s" $RS || { echo "STOP: setting not in the relaunch script: $s"; exit 3; }
done
echo "settings equal to the relaunch script: yes"
echo "==== leftover of the stopped s34 (thsxw sleep 600 under a bash -s), report only"
ps -u thsxw -o pid=,ppid=,etime=,args= | awk '$4=="sleep" && $5=="600"' | while read p pp et rest; do
  echo "sleep pid $p ppid $pp etime $et parent: $(ps -o args= -p $pp | cut -c1-80)"; done
echo "==== GPU0 before"
nvidia-smi --query-gpu=index,pci.bus_id,utilization.gpu,memory.used,memory.total --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
OTHER=$(nvidia-smi --query-compute-apps=gpu_bus_id,pid --format=csv,noheader | awk -F', ' -v b=$BUS '$1==b && $2!="867978"{print $2}')
[ -z "$OTHER" ] || { echo "STOP: GPU0 has compute processes other than 867978: $OTHER"; ps -o pid=,user=,args= -p $OTHER | cut -c1-160; exit 5; }
df -B1 /home | tail -1
ACT=$(grep -o '"n_actions_total":[0-9]*' $D/r_list/LIST.json | cut -d: -f2)
LIM=$(awk -v a=$ACT 'BEGIN{l=int(3*a/150); if (l<1800) l=1800; print l}')
echo "actions $ACT limit_s $LIM"
mkdir -p $O/out
monitor() {
  while [ ! -e $O/out/monitor.stop ]; do
    t=$(date -Iseconds)
    echo "$t $(nvidia-smi --query-gpu=pci.bus_id,utilization.gpu,memory.used --format=csv,noheader | grep $BUS)" >> $O/out/util.log
    L=$(nvidia-smi --query-compute-apps=gpu_bus_id,pid --format=csv,noheader | awk -F', ' -v b=$BUS '$1==b{print $2}')
    if [ -z "$L" ]; then echo "$t $BUS none" >> $O/out/procs.log; fi
    for p in $L; do echo "$t $BUS $p $(ps -o user= -p $p)" >> $O/out/procs.log; done
    pgrep -f "$O/ledger" >> $O/out/own_pids.txt
    sleep 10
  done
}
monitor &
MP=$!
export CUDA_VISIBLE_DEVICES=0 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH=$B/formal_s20261007/code MPLCONFIGDIR=$D/work/mpl
cd $D/code
echo "rebuild start $(date -Iseconds)"
timeout $LIM /usr/bin/time -v -o $O/out/rebuild.time $PY -B -m cl131.ledger --cache $B/formal_s20261007/cache_v2 --out $O/ledger \
  --unitraj-root $UR --bound-json $B/formal_s20261007/code/bound_seed2.json \
  --checkpoint $B/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt --checkpoint-sha256 $CS \
  --device cuda:0 --matmul-precision highest --batch-size 1 --store xy30 --windows $D/r_list/LIST.txt < /dev/null > $O/out/rebuild.log 2>&1
rc=$?
echo "rebuild rc=$rc end $(date -Iseconds)"
sleep 12
touch $O/out/monitor.stop
wait $MP
echo "==== GPU0 after"
nvidia-smi --query-gpu=index,pci.bus_id,utilization.gpu,memory.used,memory.total --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
grep -E 'Elapsed|Maximum resident|Percent of CPU' $O/out/rebuild.time
grep -v -E 'UserWarning|attn_layers|warnings.warn|t.from_numpy|actions=' $O/out/rebuild.log | tail -2 | cut -c1-400
echo "==== util.log"; cat $O/out/util.log
echo "==== procs.log"; cat $O/out/procs.log
OWN=$( (sort -u $O/out/own_pids.txt; echo 867978) | paste -sd, -)
echo "own and allowed pids: $OWN"
[ $rc -eq 0 ] || { echo "STOP: rebuild rc=$rc"; tail -c 2000 $O/out/rebuild.log; exit 4; }
cd $D/code_s02
export CUDA_VISIBLE_DEVICES=
$PY -B cl715_s02_compare.py --stored $D/b/s20261008/ledger --rebuilt $O/ledger --list $D/r_list/LIST.txt \
  --controls '2021.06.10.17.18.58_veh-26|1623362309986539|ego,2021.05.13.17.53.42_veh-35|1620932265000377|ego' \
  --proc-log $O/out/procs.log --own-pids "$OWN" --bus $BUS --out $O/COMPARE.json > $O/out/compare.log 2>&1
echo "compare rc=$?"
cat $O/out/compare.log | cut -c1-2000
echo
echo "COMPARE_BEGIN"
cat $O/COMPARE.json
echo "COMPARE_END"
sha256sum $O/COMPARE.json $O/ledger/HEADER.json $O/ledger/LEDGER.jsonl $O/out/util.log $O/out/procs.log
date -Iseconds
echo "=== end"
