N=/home/thsxw/cl131/cl298_womd_port
for i in $(seq 1 340); do [ -f $N/real_b.rc ] && break; sleep 10; done
date -Ins; uptime
echo "rc: $(cat $N/real_b.rc 2>/dev/null)"; tail -12 $N/real_b.stderr; ls $N/real_b
grep -E "Elapsed|Maximum resident" $N/real_b.time 2>/dev/null
