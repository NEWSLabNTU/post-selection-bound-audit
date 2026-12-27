cd "$D"
mkdir full
cat > full/run.sh <<'RUN'
#!/bin/bash
# made-up data only, CPU only, nice 19, the full size (5,858 windows, three seeds): the programs of list 33a89aaf through the formal entry, from the label-free pass to the joint step.
# 06 passes the gate, is written to disk and accepted; 07 and 08 do not pass; the joint step has one seed that passed
umask 077
cd "$1"
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null      # my eight cores (owner, 12-24 10:49)
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
now() { date "+%F %T"; uptime; free -m | sed -n 2p; df -h /home | tail -1; }
now; $P -B -s rehearsal/programs41.py > full/programs.txt; head -1 full/programs.txt; find code -type f | wc -l
nice -n 19 $P -B -s rehearsal/one_passes45.py set $PWD/full/base 5858 8 > full/set.txt 2>&1; echo "set rc $? $(tail -1 full/set.txt) $(date +%T)"
nice -n 19 $P -B -s rehearsal/one_passes45.py run $PWD/full/base 5858 > full/run.txt 2>&1; echo "run rc $? $(tail -1 full/run.txt) $(date +%T)"
now; echo finished > full/FINISHED
RUN
tmux -L cl1344full -f /dev/null new-session -d -s full "bash full/run.sh $D 2>&1 | tee full/console.txt"
sleep 5
tmux -L cl1344full ls
cat full/console.txt
