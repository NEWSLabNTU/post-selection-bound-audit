nvidia-smi -L >/dev/null
S=/home/thsxw/cl464/venv310/lib/python3.10/site-packages
ps -eo stat,user:16,comm | awk '$1 ~ /^D/ {n[$2" "$3]++} END {for (k in n) print n[k], k}' | sort -rn | head -8
ls -lS $S/torch/lib/*.so* | awk '{s+=$5; if (NR<9) print $5, $9} END {print "torch lib bytes", s}'
ls -lS $S/nvidia/*/lib/*.so* 2>/dev/null | awk '{s+=$5; if (NR<6) print $5, $9} END {print "nvidia lib bytes", s}'
free -g | head -2
t0=$(date +%s)
for f in $(ls -S $S/torch/lib/*.so*); do
  a=$(date +%s)
  timeout 100 cat $f > /dev/null
  echo "rc $? $(stat -c %s $f) $(( $(date +%s) - a ))s $(basename $f)"
  [ $(( $(date +%s) - t0 )) -gt 100 ] && break
done
q=$(pgrep -u thsxw -f 'walk_02/service/phase142.py s2026100' | tail -n 1)
ps -o pid,stat,etimes,time,rss,wchan:30 -p $q