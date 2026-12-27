nvidia-smi -L >/dev/null
M=/home/thsxw/wf_nuplan_7b_walk_mount_try
mkdir -m 700 $M && ls -A $M | wc -l
sshfs --version 2>&1 | head -2
timeout 40 sshfs -o reconnect,ServerAliveInterval=15,ServerAliveCountMax=3,BatchMode=yes,ConnectTimeout=15 thsxw@140.112.28.100:/home $M </dev/null; echo "mount rc $?"
findmnt -no SOURCE,FSTYPE,OPTIONS $M
a=$(ls $M | wc -l); b=$(ls /home/thsxw/labdrive_home | wc -l); echo "entries new $a old $b"
p=$(pgrep -u thsxw -f "sshfs .*$M" | head -n 1); c=$(pgrep -u thsxw -P $p -x ssh | head -n 1); echo "sshfs $p ssh $c parent of ssh $(ps -o ppid= -p $c)"
if [ -n "$p" ] && [ -n "$c" ]; then kill $c; sleep 2; for i in 1 2 3 4 5 6 7 8; do if timeout 10 ls $M >/dev/null 2>&1; then echo "back after try $i"; break; fi; sleep 2; done; echo "new ssh $(pgrep -u thsxw -P $p -x ssh)"; fi
echo "original mount still fine: $(ls /home/thsxw/labdrive_home | wc -l)"