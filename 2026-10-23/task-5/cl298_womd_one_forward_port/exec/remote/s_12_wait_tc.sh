N=/home/thsxw/cl131/cl298_womd_port
for i in $(seq 1 170); do [ -f $N/timing_c.rc ] && break; sleep 20; done
date -Ins; uptime
echo "rc: $(cat $N/timing_c.rc 2>/dev/null)"; tail -5 $N/timing_c.stderr
grep -E "Elapsed|Maximum resident" $N/timing_c.time 2>/dev/null
cat $N/timing_c/TIMING_C.json 2>/dev/null | head -120
