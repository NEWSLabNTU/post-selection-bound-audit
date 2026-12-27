nvidia-smi --query-gpu=index --format=csv
date -Is
ps -u "$(id -u)" -o pid,etimes,ni,time,stat,rss,args --no-headers | awk '$3==19 && $7=="python3" && $8=="-IBS" && $9=="-" && NF==9 {print}'
df -PB1 /home/thsxw
