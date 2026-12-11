N=/home/thsxw/cl131/cl247_bias/real
for i in $(seq 1 55); do [ -e $N/done ] && break; sleep 10; done
date -Iseconds; uptime; echo "rc=$(cat $N/run.rc 2>/dev/null)"; tail -3 $N/run.stderr
