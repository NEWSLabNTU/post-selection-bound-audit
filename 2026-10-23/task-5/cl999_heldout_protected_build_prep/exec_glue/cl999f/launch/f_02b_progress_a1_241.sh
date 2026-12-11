set -u
umask 077
# CL999F f_02b progress of attempt a1 (read only): process elapsed/CPU time and state, trace file size via stat (no file opened)
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
ps -o pid,etime,time,stat,pcpu,rss,nlwp -p 2387560,2387574,2387596 || echo "no such pid"
echo "trace bytes: $(stat -c %s /home/thsxw/cl999_ho7b_decision/private_ho7b_a1/read.trace)"
echo "private root entries: $(stat -c %h /home/thsxw/cl999_ho7b_decision/private_ho7b_a1)"
if test -f "/home/thsxw/cl999_ho7b_decision/run_a1.exit"; then echo "exit file present"; else echo "exit file absent"; fi
