# read-only: GPU1 every 5 s for 50 minutes; a line when a process comes, goes or changes by 64 MiB or more, and every 5 minutes
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv
T0=$(date +%s); last=""; beat=0
while [ $(( $(date +%s) - T0 )) -lt 3000 ]; do
  p=$(nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader,nounits | sort -n | awk -F', ' '{printf "%s:%d ", $1, $2/64}')
  n=$(date +%s)
  if [ "$p" != "$last" ] || [ $(( n - beat )) -ge 300 ]; then
    f=$(nvidia-smi -i 1 --query-gpu=memory.free --format=csv,noheader,nounits)
    echo "$(date '+%F %T') free $f | $(nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader,nounits | while IFS=', ' read -r q m; do echo -n "$q $(ps -o user:14= -p $q | cut -c1-8) $m ; "; done)"
    last="$p"; beat=$n
  fi
  sleep 5
done
date '+END %F %T %z'
