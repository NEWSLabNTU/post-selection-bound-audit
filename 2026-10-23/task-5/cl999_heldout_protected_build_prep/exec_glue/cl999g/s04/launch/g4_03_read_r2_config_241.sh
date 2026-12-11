set -u
umask 077
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
# CL999G supplement 04 (c4ef3f2b), g4_03: read-only. r2 rehearsal input configs (paths/digests only) and the
# exposure flag field names. Reads no data array, no label, no private root.
G=/home/thsxw/cl999_glue_rehearsal/r2/input
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "== config_loader.json"; cat "$G/config_loader.json"; echo
echo "== config_real_standin.json"; cat "$G/config_real_standin.json"; echo
echo "== exposure.json structure"
"$PY" -I -B - "$G/exposure.json" <<'PYEOF'
import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
print('top keys', sorted(d))
f = d['daily_flags']
print('n daily_flags', len(f), 'flag keys', sorted(f[0]))
print('n tight', len(d['tight_hit_keys']), 'n wide', len(d['wide_hit_keys']))
for k in sorted(f[0]):
    if k != 'day':
        vals = sorted({repr(x[k]) for x in f})
        print(k, 'distinct values', vals[:6])
PYEOF
