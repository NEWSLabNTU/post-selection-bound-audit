nvidia-smi
set -u
hostname; date '+%F %T %z'
echo '== cards'
nvidia-smi -L
nvidia-smi --query-gpu=index,uuid,name,memory.total,memory.used,memory.free,utilization.gpu --format=csv
echo '== compute processes'
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do
  ps -o pid=,user=,lstart=,etime=,ni=,args= -p "$p" | cut -c1-260
done
ps -eo pid,user,args | grep "[c]uda-mps" || echo "no MPS process"
echo '== host'
free -g; df -h /home; uptime
echo '== AutoBot formal public receipts and release records'
for s in 20261006 20261007 20261008; do
  r=/home/thsxw/cl131/cl449_blindfit/real_fit/s$s/public
  for f in "$r"/*/RECEIPT.json; do
    echo "-- $f"; sha256sum "$f"; cat "$f"; echo
  done
  f=/home/thsxw/cl131/cl449_blindfit/release/s$s.json
  echo "-- $f"; sha256sum "$f"; cat "$f"; echo
done
echo '== this line: metadata only'
ls -ld /home/thsxw/cl788/wf1206 /home/thsxw/cl788/wf1206/runs /home/thsxw/cl788/wf1206/authority
ls -la /home/thsxw/cl788/wf1206 /home/thsxw/cl788/wf1206/authority
ls -A /home/thsxw/cl788/wf1206/runs | wc -l
ls -ld /home/thsxw/cl788/cl1273_standin /home/thsxw/cl788/cl1273_standin/20261006 /home/thsxw/cl788/cl1273_standin/20261006/sealed
ls -l /home/thsxw/cl788/cl1273_standin/20261006/sealed
ls -ld /home/thsxw/cl788/wf1302b /home/thsxw/cl788/wfpdiff_cuda_standin 2>&1
echo '== end'; date '+%F %T %z'
