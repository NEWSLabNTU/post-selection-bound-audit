nvidia-smi -L >/dev/null
M=/home/thsxw/wf_nuplan_7b_walk_mount_try
mkdir -m 700 $M && ls -A $M | wc -l
sshfs --version 2>&1 | head -2
timeout 40 sshfs -o reconnect,ServerAliveInterval=15,ServerAliveCountMax=3,BatchMode=yes,ConnectTimeout=15 thsxw@140.112.28.100:/home $M </dev/null; echo "mount rc $?"
findmnt -no SOURCE,FSTYPE,OPTIONS $M
a=$(timeout 15 ls $M | wc -l); b=$(timeout 15 ls /home/thsxw/labdrive_home | wc -l); echo "entries new $a old $b"
p=$(pgrep -u thsxw -f "sshfs .*$M" | head -n 1); echo "sshfs $p"; ps -u thsxw -o pid,ppid,etimes,args | awk -v p=$p '$1==p || $2==p' | cut -c1-240