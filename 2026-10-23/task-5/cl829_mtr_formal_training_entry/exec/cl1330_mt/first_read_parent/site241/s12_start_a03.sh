nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
D=/home/thsxw/cl829_mtr_first_read_trial_a03
cd "$D"
mkdir probe full
cat > probe/run.sh <<'RUN'
#!/bin/bash
# made-up data only, CPU only, nice 19. First 60 windows through the entry; if that is right, the full size (5,858 windows,
# 3,150,786 actions) and, beside it, the fault cases on the 60 windows
umask 077
cd /home/thsxw/cl829_mtr_first_read_trial_a03
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
B=$PWD/probe/base
others() { ps -u thsxw -o pid=,etimes=,cputimes=,rss=,args= | grep -a "cl1330_ndp" | grep -v grep | cut -c1-150; }
now() { date "+%F %T"; echo "cores $(nproc)"; uptime; free -m | sed -n 2p; }
run() { nice -n 19 $P -B -s rehearsal/run41.py $B $1 > probe/$1.txt 2>&1; echo "$1 rc $? $(tail -1 probe/$1.txt) $(date +%T)"; }
now
$P -B -s rehearsal/programs41.py > probe/programs.txt; head -1 probe/programs.txt
nice -n 19 $P -B -s rehearsal/run_generated41.py $B 60 6 check > probe/prepare.txt 2>&1; echo "prepare rc $?"
printf '{"root": "%s/set", "n": 60}' "$B" > $B/generated.json
run plain
tail -1 probe/plain.txt | grep -q "failed=0" || { echo "small run not right, no full run"; echo stopped > probe/FINISHED; exit 1; }
others > full/others_before.txt; now
( nice -n 19 $P -B -s rehearsal/run_generated41.py $PWD/full/base 5858 6 all > full/run.txt 2>&1; echo "full rc $? $(date +%T)"; others > full/others_after.txt; now; echo finished > full/FINISHED ) &
( for k in refuse person review lasting judged expires; do run $k; done ) &
( for k in by_itself no_C spent parents numbers; do run $k; done; nice -n 19 $P -B -s rehearsal/direct41.py $B $B/plain_01/root $B/direct_01 > probe/direct.txt 2>&1; echo "direct rc $? $(tail -1 probe/direct.txt) $(date +%T)" ) &
wait
echo finished > probe/FINISHED
RUN
tmux -L mtrfrA03 -f /dev/null new-session -d -s a03 "bash probe/run.sh | tee probe/console.txt"
sleep 10
tmux -L mtrfrA03 ls
cat probe/console.txt
