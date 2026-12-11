N=/home/thsxw/cl131/cl298_womd_port
for i in $(seq 1 56); do [ -f $N/c_run_v3.rc ] && break; sleep 10; done
date -Ins; uptime | sed 's/.*load/load/'
echo "C_RC=$(cat $N/c_run_v3.rc 2>/dev/null)"
tail -3 $N/c_run_v3.stderr; ls $N/c_run_v3 2>/dev/null
