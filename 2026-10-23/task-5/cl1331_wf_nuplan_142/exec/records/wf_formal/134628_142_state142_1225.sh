nvidia-smi -L >/dev/null
date '+NOW %F %T'; uptime
R=/tmp3/thsxw_wf/wf1206
tmux ls
ps -u thsxw -o pid,ppid,lstart,etimes,args | grep -E 'phase142|svc.py' | grep -v grep | cut -c1-220
ls -la $R $R/service/ex | cut -c1-160
for f in $R/service/ex/chain.*.log; do echo "FILE $f"; grep -vc 'WAIT CARD' $f; grep -v 'WAIT CARD' $f | tail -n 40; echo ...; tail -n 5 $f; done
echo "BIG READINGS"; cat $R/service/ex/chain.*.log | grep 'WAIT CARD' | sed 's/.*free=\([0-9]*\).* \(2026.*\)/\1 \2/' | sort -rn | head -5
nvidia-smi --query-gpu=index,uuid,mig.mode.current,memory.used,memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader | sort -u); do ps -o user:16,pid,lstart,args -p $p --no-headers | cut -c1-170; done
df -h /tmp3 /home | cat
findmnt -no FSTYPE,SOURCE /home/thsxw/labdrive_home; timeout 25 ls /home/thsxw/labdrive_home | wc -l
