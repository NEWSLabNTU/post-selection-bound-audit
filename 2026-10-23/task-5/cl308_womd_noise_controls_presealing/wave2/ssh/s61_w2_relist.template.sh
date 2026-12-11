nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# CL477 start condition 2 (read-only): re-list work/gates; it must hold exactly the 20 files of the plan's section 1
# with unchanged digests, plus 20261007's SEED_MANIFEST / SEED_SEAL / ACCEPT (both PASS).  Prints MATCH or MISMATCH.
T=/home/thsxw/cl131/cl308_womd_noise_w1; G=$T/work/gates; S=$T/work/status
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Ins
ls -la --time-style=full-iso $G | awk 'NR>3{print $6, $7, $5, $9}'
sha256sum $G/*
ls $S | grep -E "^STOP|^YIELD" || echo "no STOP / YIELD"
ps -o pid,args -u thsxw --no-headers | grep -E "cl308_(cpu|gpu)" | grep -v grep || echo "no cl308 worker"
$P -I - <<'PY'
import hashlib, json, os
G = '/home/thsxw/cl131/cl308_womd_noise_w1/work/gates'
exp = {}
for line in """__EXPECTED__""".strip().splitlines():
    h, n = line.split('  ', 1)
    exp[n] = h
new7 = ['SEED_MANIFEST_20261007.jsonl', 'SEED_SEAL_20261007.json', 'ACCEPT_20261007.json']
have = sorted(os.listdir(G))
want = sorted(list(exp) + new7)
extra = [x for x in have if x not in want]
missing = [x for x in want if x not in have]
changed = [n for n, h in exp.items() if n in have and hashlib.sha256(open(os.path.join(G, n), 'rb').read()).hexdigest() != h]
ok7 = all(json.load(open(os.path.join(G, n))).get('passed') is True for n in ('SEED_SEAL_20261007.json', 'ACCEPT_20261007.json') if n in have)
print('files', len(have), 'expected', len(want))
print('extra', extra); print('missing', missing); print('changed', changed); print('seed 07 seal/accept passed', ok7)
print('MATCH' if not extra and not missing and not changed and ok7 else 'MISMATCH')
PY
echo === end
