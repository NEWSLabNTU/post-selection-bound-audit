# CL1163, reading only: the CPU preparation of seed 08 on 241.
R=/home/thsxw/mtr_formal_241/cl1138_gpu1/s08; cut -c1-400 $R/prepare_job.log | tail -n 60
[ -f $R/preflight.log ] && { echo "--- preflight.log"; cut -c1-300 $R/preflight.log | tail -n 25; }
ls $R; echo "LOG_SHA $(sha256sum < $R/prepare_job.log | cut -d' ' -f1)"; tmux ls 2>/dev/null | grep -c mtr08; echo "READ_END $(date -Iseconds)"
