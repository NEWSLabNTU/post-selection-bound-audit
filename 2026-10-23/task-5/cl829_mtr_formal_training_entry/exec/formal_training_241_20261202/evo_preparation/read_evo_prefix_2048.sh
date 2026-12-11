set -euo pipefail
date -Iseconds
nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
ctl=/home/thsxw/mtr_formal_241/evo_switch_20261202
sha256sum "$ctl/read_evo_throughput.py"
# Known elapsed preparation and projected two-seed initialization only.
# Formal checkpoint/receipt duration is still pending; this is a budget baseline.
/usr/bin/python3 -I -S -B "$ctl/read_evo_throughput.py" /home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0002/runs/ce4b35368e6840d9924353fbc17e76af --overhead-seconds 27985.06067
