set -u
date -Iseconds; uptime; nproc; free -g | head -2
echo "== GPUs"; nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.used,memory.free,memory.total,utilization.gpu --format=csv,noheader
echo "== compute apps"; nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader | while IFS=, read b p m; do echo "bus=$b pid=$p mem=$m user=$(ps -o user= -p $p 2>/dev/null) etime=$(ps -o etime= -p $p 2>/dev/null) cmd=$(ps -o args= -p $p 2>/dev/null | cut -c1-120)"; done
echo "== df"; df -B1 /home /mnt/evo | tail -2
F=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
for s in 20261006 20261007 20261008; do
  case $s in 20261008) L=/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_$s;; *) L=/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_$s;; esac
  echo "== ledger $s $L"; ls $L | head -8; ls $L/w 2>/dev/null | wc -l; du -sb $L 2>/dev/null | cut -f1
  for f in HEADER.json INDEX.jsonl ACTION_IDENTITIES.jsonl DONE*; do [ -f $L/$f ] && sha256sum $L/$f; done
  python3 - "$L" <<'PY'
import json, sys, glob, os
p = os.path.join(sys.argv[1], 'HEADER.json')
h = json.load(open(p))
def walk(o, pre=''):
    for k, v in (o.items() if isinstance(o, dict) else []):
        if isinstance(v, dict):
            walk(v, pre + k + '.')
        elif any(t in k.lower() for t in ('checkpoint', 'ckpt', 'seed', 'store', 'batch', 'precision', 'format', 'unitraj', 'sha')) and not isinstance(v, (list, dict)):
            print('  %s%s = %s' % (pre, k, str(v)[:160]))
walk(h)
PY
done
echo "== checkpoints"; for c in $(python3 -c "
import json
for s,d in (('20261006','phase_b_r3'),('20261007','phase_b_r3'),('20261008','phase_b_s3')):
    h=json.load(open('/mnt/evo/thsxw/womd_eval/formal_v1/%s/ledger_%s/HEADER.json'%(d,s)))
    def f(o):
        for k,v in o.items():
            if isinstance(v,dict): f(v)
            elif isinstance(v,str) and v.endswith('.ckpt'): print(v)
    f(h)
"); do ls -la "$c"; nice -n 19 sha256sum "$c"; done
echo "== formal run root"; ls -la $F/run-root $F/run-root/run $F/run-root/joint 2>&1 | head -40
for s in 20261006 20261007 20261008; do ls -la $F/run-root/seed/$s; nice -n 19 sha256sum $F/run-root/seed/$s/SEED_AGGREGATES.json $F/run-root/seed/$s/ARM_GAINS.csv $F/run-root/seed/$s/FINAL_IDS.json $F/run-root/run/ACCESS_$s.jsonl; done
echo "== forward scripts on 241"; ls -la /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ 2>&1 | grep -E '\.py|\.json$' | head -20
echo === end
