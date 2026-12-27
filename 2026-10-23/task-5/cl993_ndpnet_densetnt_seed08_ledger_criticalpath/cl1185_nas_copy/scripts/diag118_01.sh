nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: why the copy's read-back and my check test stand still since 13:59
echo "NOW $(date -Is)"; for q in $(pgrep -u "$(id -u)" -f 'cl1185_copy|dense_checks118|dense_main118'); do echo "$q $(ps -o stat=,wchan:24=,pcpu=,etime=,ni= -p $q) $(tr '\0' ' ' < /proc/$q/cmdline | sed 's/[^ ]*@[^ ]*/(account)/g' | cut -c1-170)"; done
echo "== sshfs"; ps -eo pid,stat,etime,args | grep '[s]shfs' | sed 's/[^ ]*@[^ ]*/(account)/g' | cut -c1-160; echo "== df"; timeout 8 df -B1 --output=avail,target /home/thsxw/labdrive_home | tail -1; echo "df rc $?"
tail -1 /home/thsxw/dense_main118_20261214/cl1185_copy/copy.log | cut -c1-160; ls -la /home/thsxw/dense_checks118_20261214/tests/t01/out/*; tail -n 2 /home/thsxw/dense_main118_20261214/runs/*s0[23]*/timing.jsonl | cut -c1-200; cat /proc/pressure/io /proc/pressure/cpu /proc/pressure/memory
