set -u
umask 077
# CL999G supplement 04/05, g4_17: read-only poll of the g4_03 chain (third run; process list, chain output; counts and PASS/FAIL only).
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
J=/home/thsxw/cl999_glue_rehearsal/join_build
ps -o pid,ppid,etime,rss,cmd -u thsxw | grep -v grep | grep "g4_03_chain\|code_g4_03\|strace" | cut -c1-220 || true
echo "== g4_03_chain.out ($(wc -l < "$J/g4_03_chain.out") lines)"
cat "$J/g4_03_chain.out"
echo "== du g4_03"; du -sh "$J/g4_03" 2>/dev/null
echo "== 64-hex names in /home/thsxw (stray check)"; ls /home/thsxw | grep -cE '^[0-9a-f]{64}$'
echo "== end $(date '+%F %T %z')"
