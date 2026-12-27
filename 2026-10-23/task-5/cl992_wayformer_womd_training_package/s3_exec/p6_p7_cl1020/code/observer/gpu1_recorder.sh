#!/bin/bash
# Read-only recorder for 241 GPU1, in tmux.  usage: gpu1_recorder.sh LOG SECONDS
# One line when a compute process comes, goes or changes by 64 MiB or more, and at least every 60 s: time, free MiB, then pid user MiB of every process.
# It starts nothing on the card, sends no signal, and writes only LOG.  It ends after SECONDS, or when a file LOG.end is put beside the log.
L=$1; T0=$(date +%s); last=none; beat=0
echo "# start $(date '+%F %T %z') pid $$ seconds $2" >> "$L"
while [ $(( $(date +%s) - T0 )) -lt "$2" ] && [ ! -e "$L.end" ]; do
  a=$(timeout 60 nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader,nounits 2>&1); r=$?
  f=$(timeout 60 nvidia-smi -i 1 --query-gpu=memory.free --format=csv,noheader,nounits 2>&1)
  n=$(date +%s); now=$(date '+%F %T')
  if [ $r -ne 0 ]; then echo "$now ERROR rc $r" >> "$L"; sleep 5; continue; fi
  k=$(echo "$a" | sort -n | awk -F', ' 'NF==2{printf "%s:%d ", $1, $2/64}')
  if [ "$k" != "$last" ] || [ $(( n - beat )) -ge 60 ]; then
    echo "$now free $f |$(echo "$a" | sort -n | while IFS=', ' read -r q m; do [ -n "$q" ] && echo -n " $q $(ps -o user:20= -p "$q" 2>/dev/null || echo gone) $m;"; done)" >> "$L"
    last=$k; beat=$n
  fi
  sleep 5
done
echo "# end $(date '+%F %T %z')" >> "$L"
