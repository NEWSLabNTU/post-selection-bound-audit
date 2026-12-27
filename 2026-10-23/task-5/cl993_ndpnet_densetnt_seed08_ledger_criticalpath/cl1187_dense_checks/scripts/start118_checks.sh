nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1187 section 2 item 2 on 118, tmux cl1187_checks: checks P, T, U, K, D for DenseTNT over all 5,858 windows, 144 shards, 12 workers (file WORKERS), nice 19, CPU only. Writes only under its folder. Also starts it again after a stop.
set -eu
J=/home/thsxw/dense_checks118_20261214; tmux has-session -t "=cl1187_checks" 2>/dev/null && { echo REFUSED_session; exit 1; }; test -e $J/MISMATCH && { echo REFUSED_mismatch; exit 1; }
echo "daed2318c2a8b48cc7b3b1396ffc9b7c5f40bbb29a19d2ebac9e1e0c9b2a3be7  $J/config.json" | sha256sum -c; test -e $J/YIELD && mv -n $J/YIELD $J/YIELD_ended_$(date +%Y%m%dT%H%M%S); cat $J/WORKERS
tmux new-session -d -s cl1187_checks "nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B $J/code/run_checks.py $J/config.json >> $J/job.log 2>&1"; sleep 75; tmux ls; tail -20 $J/job.log | cut -c1-260; df -B1 --output=avail,target / /dev/shm | tail -2; free -g | head -2
