W=/home/thsxw/cl131/cl1005_multiobj/womd
date -Is
echo "== card"; nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0 | while IFS=, read p m; do echo "$p $m $(ps -o user=,lstart=,args= -p $p | cut -c1-260)"; done
echo "== thsxw long processes (not mine)"
ps -u thsxw -o pid,ppid,lstart,etime,args --sort=start_time | grep -v -e cl1005_multiobj -e 'ps -u' -e sshd -e systemd -e sd-pam | tail -40 | cut -c1-260
echo "== samples per pid in my memory log: first, last, max"
awk '{if(!($2 in f))f[$2]=$1; l[$2]=$1; if($3>m[$2])m[$2]=$3} END{for(p in m)print p,f[p],l[p],m[p]}' $W/chain_v4.mem | sort -k2
