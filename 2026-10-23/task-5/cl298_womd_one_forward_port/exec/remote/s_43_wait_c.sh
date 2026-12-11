N=/home/thsxw/cl131/cl298_womd_port
for i in $(seq 1 120); do [ -f $N/c_run.rc ] && break; sleep 10; done
date -Ins; uptime | sed 's/.*load/load/'
echo "C_RC=$(cat $N/c_run.rc 2>/dev/null)"
tail -4 $N/c_run.stderr; ls $N/c_run
