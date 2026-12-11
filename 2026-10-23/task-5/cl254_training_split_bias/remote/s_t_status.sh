date -Iseconds; uptime
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
N=/mnt/disk1/thsxw/cl254_trainbias; cd $N
for f in inventory.started inventory.done inventory.rc; do echo "$f: $(cat $f 2>/dev/null)"; done
tail -n 25 inventory.stderr | cut -c1-330
ls -la $N $N/inventory 2>/dev/null | head -60
for d in pathcheck dry real; do test -d $N/$d && { echo "== $d"; ls -la $N/$d | head -30; }; done
for f in $N/*.rc $N/*/*.rc; do test -f $f && echo "$f: $(cat $f)"; done
for f in $N/dry/run.stderr $N/pathcheck.stderr $N/real.stderr; do test -f $f && { echo "== $f"; tail -n 30 $f | cut -c1-400; }; done
