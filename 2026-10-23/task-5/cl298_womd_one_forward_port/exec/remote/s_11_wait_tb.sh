N=/home/thsxw/cl131/cl298_womd_port
for i in $(seq 1 170); do [ -f $N/timing_b.rc ] && break; sleep 20; done
date -Ins; uptime
echo "rc: $(cat $N/timing_b.rc 2>/dev/null)"; tail -5 $N/timing_b.stderr
grep -E "Elapsed|Maximum resident" $N/timing_b.time 2>/dev/null
cat $N/timing_b/TIMING_B.json 2>/dev/null | head -120
