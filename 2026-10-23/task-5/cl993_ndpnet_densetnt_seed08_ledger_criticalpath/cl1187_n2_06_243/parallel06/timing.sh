set -eu
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
date -Is
tail -10 job_N1.log|cut -c1-210
ps --ppid 2288322,2855142 -o pid,ppid,stat,etime,args|cut -c1-420
for f in $(ls -t runs/N1_20261006_*/timing.jsonl|head -2);do stat -c '%n %y %s' "$f";grep -c 'window_setup' "$f" || true;done
nvidia-smi --query-compute-apps=pid,used_memory --format=csv
ls done|grep -c N1_20261006
date -Is
