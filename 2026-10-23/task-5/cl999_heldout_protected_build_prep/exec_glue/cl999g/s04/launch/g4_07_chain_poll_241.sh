set -u
umask 077
# CL999G supplement 04/05, g4_07: read-only poll of the g4 chain (process list, chain output; counts and PASS/FAIL only).
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
J=/home/thsxw/cl999_glue_rehearsal/join_build
ps -o pid,ppid,etime,rss,cmd -u thsxw | grep -v grep | grep "g4_chain\|code_g4\|strace" | cut -c1-220 || true
echo "== g4_chain.out ($(wc -l < "$J/g4_chain.out") lines)"
cat "$J/g4_chain.out"
echo "== du g4"; du -sh "$J/g4" 2>/dev/null
echo "== end $(date '+%F %T %z')"
