nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+%F %T'; uptime; df -BG --output=avail /home /mnt/evo | tr '\n' ' '; echo
D=/mnt/evo/thsxw/cl1344_60_b15; A=/home/thsxw/cl1344_full_a01/full/base
cd "$D" || exit 1
[ ! -e full/pairs.sh ] || exit 1
cat > full/pairs.sh <<'RUN'
#!/bin/bash
# made-up data only, reads two finished full-size runs, nice 19: the version before and this one, record by record
cd "$1"
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null
export OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
until [ -e full/FINISHED ]; do sleep 30; done
ls "$2"; du -sm "$2"/run_*/root | tr '\n' ' '; echo
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s rehearsal/with_without50.py "$2" "$2" run_02=run_01 > full/pairs.txt 2>&1; echo "pairs rc $? $(tail -1 full/pairs.txt) $(date +%T)"
RUN
tmux -L cl1345b15 new-session -d -s pairs "bash full/pairs.sh $D $A 2>&1 | tee full/pairs_console.txt"
sleep 2; tmux -L cl1345b15 ls
