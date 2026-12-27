nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: free space twice, 20 s apart, and the processes of every user that write a lot or run long
date -Is; df -B1 --output=avail,target / /mnt/renegade; sleep 20; df -B1 --output=avail,target / /mnt/renegade; date -Is
ps -eo user:12,pid,etime,pcpu,rss,args --sort=-pcpu | head -14 | cut -c1-230
echo == my account; ps -u thsxw -o pid,etime,pcpu,args --sort=-pcpu | grep -v "ps -u\|sshd\|systemd\|(sd-pam)" | head -25 | cut -c1-230; tmux ls 2>&1
ls -dlt /home/thsxw/*/ | head -8
