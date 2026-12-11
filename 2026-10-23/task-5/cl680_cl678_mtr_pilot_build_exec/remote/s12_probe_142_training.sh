nvidia-smi
echo "CLOCK $(date -Iseconds) LOADAVG $(cat /proc/loadavg)"
echo '== my processes'
ps -u thsxw -o pid,ppid,etimes,stat,pcpu,rss,args | grep -v -E 'ps -u|grep|sshd|bash -s' | cut -c1-260
echo '== gpu apps'
nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv
