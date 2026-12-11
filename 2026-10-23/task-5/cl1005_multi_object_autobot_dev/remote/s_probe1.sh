set -u
date -Iseconds
uptime; nproc; free -g | head -2
nvidia-smi --query-gpu=index,pci.bus_id,name,memory.used,memory.total,utilization.gpu,mig.mode.current --format=csv,noheader
echo "== compute apps"
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader | while IFS=, read b p m; do echo "bus=$b pid=$p mem=$m user=$(ps -o user= -p $p 2>/dev/null) cmd=$(ps -o args= -p $p 2>/dev/null | cut -c1-140)"; done
echo "== df"; df -B1 /home /mnt/evo
for s in 20261006 20261007 20261008; do
  echo "== ledger $s"
  python3 - "$s" <<'PY'
import json, sys
s = sys.argv[1]
h = json.load(open('/home/thsxw/cl131/formal_s%s/ledger/HEADER.json' % s))
print({k: h[k] for k in h if k != 'model'})
print(h['model'])
PY
  ls -la /home/thsxw/cl131/formal_s$s/code/*.json 2>/dev/null | head -5
  ls /home/thsxw/cl131/formal_s$s/ledger/w | wc -l
done
echo "== target dir"; ls -ld /home/thsxw/cl131/cl1005_multiobj 2>&1
echo "== cl259 out"; ls -la /home/thsxw/cl131/cl259_dirprior/real/out/ 2>&1 | head
echo "== check_split"; ls -la /home/thsxw/cl131/formal_s20261007/code/cl131/common.py; grep -n "def check_split" -A 25 /home/thsxw/cl131/formal_s20261007/code/cl131/common.py | head -40
echo === end
