R=/home/thsxw/cl131/policy_real_cl231
for i in $(seq 1 330); do [ -e $R/driver.done ] && break; sleep 10; done
date -Iseconds; uptime
cat $R/driver.status; cat $R/run.rc 2>/dev/null
for n in own add loso; do [ -e $R/logs/$n.stderr ] && { echo "-- $n"; tail -2 $R/logs/$n.stderr; }; done
tail -9 $R/logs/gpu_samples.log
echo === end
