nvidia-smi -L >/dev/null
date '+NOW %F %T'; uptime
ps -u thsxw -o pid,stat,etimes,wchan:20,args | grep -E 'sha256sum|svc.py|wf_nuplan' | grep -v grep | cut -c1-200
R=/home/thsxw/wf_nuplan_7b_241_a01
cat /proc/pressure/io
timeout 20 ls -la $R | cut -c1-140
timeout 10 df -B1 /home | tail -n 1
