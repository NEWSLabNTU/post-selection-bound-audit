nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read-only: which header fields differ between the two cards in the 06 two-card control; process and memory limits for a second card
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
cat > /dev/null <<'NOTE'
the reader below prints names and values of differing fields only
NOTE
$PY -B - $O/gpu1_formal_off_s06 $O/gpu0_formal_off_s06 $O/gpu1_cert_off_s06 $O/gpu0_cert_off_s06 $L/prod_certificate_s07 <<'PYEOF'
import json, sys
h = [json.load(open(p + '/HEADER.json')) for p in sys.argv[1:]]
r = [json.load(open(p + '/RESULT.json')) for p in sys.argv[1:]]
for i, j in ((0, 1), (2, 3)):
    print('PAIR', sys.argv[1 + i].split('/')[-1], sys.argv[1 + j].split('/')[-1])
    for k in sorted(set(h[i]) | set(h[j])):
        a, b = h[i].get(k), h[j].get(k)
        if a == b:
            continue
        if isinstance(a, dict):
            for m in sorted(set(a) | set(b)):
                if a.get(m) != b.get(m):
                    print('  DIFF', k + '.' + m, str(a.get(m))[:110], '|', str(b.get(m))[:110])
        else:
            print('  DIFF', k, str(a)[:90], '|', str(b)[:90])
print('MODEL_FIELDS', sorted(h[0]['model']))
for p, x in zip(sys.argv[1:], r):
    print('RESULT', p.split('/')[-1], 'actions', x['actions'], 'since_go_s', x['since_go_s'], 'workers', len(x['workers']), 'peak_GiB', [round(e['peak_reserved'] / 2 ** 30, 2) for e in x['workers']], 'windows', [e['windows'] for e in x['workers']])
PYEOF
nproc
free -g | sed -n 2p
uptime
echo READ_DONE
