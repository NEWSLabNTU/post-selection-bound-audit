N=/home/thsxw/cl131/cl298_womd_port
for i in $(seq 1 120); do [ -f $N/real_b_v2.rc ] && break; sleep 10; done
date -Ins; uptime | sed 's/.*load/load/'
echo "B_RC=$(cat $N/real_b_v2.rc 2>/dev/null)"
tail -4 $N/real_b_v2.stderr; ls $N/real_b_v2
