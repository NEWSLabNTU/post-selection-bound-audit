# CL447 read-only: inspect the stuck driver PID
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
p=2482205
ps -o pid,ppid,user,lstart,stat,args -p $p | cut -c1-300
tr '\0' ' ' < /proc/$p/cmdline; echo
stat -c %U /proc/$p
pgrep -af cl447_wayformer_h5 | cut -c1-250
