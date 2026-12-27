nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# read-only: my own processes with their run time, host memory, load, and the files of the cause runs
date -Is; free -g | sed -n 2p; cat /proc/loadavg; nproc
ps -u "$(id -u)" -o pid,ppid,etimes,pcpu,rss,args --sort=start_time | grep -v "ps -u\|sshd\|sftp\|bash -s" | grep "python\|run.sh\|chain" | cut -c1-230 | awk '{k=$0; print}' | head -70
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
ls -la --time-sort=yes $G/cause_r1/cause_s06 2>/dev/null | head -12
ls -la $G/cause_r1/cause_s07 | head -12
tail -c 300 $G/local_r1/cause_s07.txt; tail -c 300 $G/local_r1/cause2_s06.txt
nvidia-smi --query-compute-apps=pid,used_memory,gpu_uuid --format=csv,noheader
echo LOOK_DONE
