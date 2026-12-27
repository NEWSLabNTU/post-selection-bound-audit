nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1346_pre06_b01
date "+%F %T"; grep "kept 5858" ../cl1346_pre06_a01/console.txt | cut -c1-240
/usr/bin/python3 - <<'PY'
import json, os
d = json.load(open('/mnt/evo/thsxw/cl1346_pre06_a01/RELEASE_LABEL_FREE.json'))
root = d['inputs']['npz_root']
print(sorted(d['inputs']), root)
w = os.path.join(root, 'w')
s = [e.stat().st_size for e in os.scandir(w if os.path.isdir(w) else root)]
print('history files', len(s), 'GB %.2f' % (sum(s) / 1e9))
for p in ('601878', '601880', '601887', '601888', '601890', '601891'):
    try:
        io = dict(l.split(': ') for l in open('/proc/%s/io' % p))
        print(p, 'GB read %.2f' % (int(io['rchar']) / 1e9), 'calls', int(io['syscr']))
    except OSError as e:
        print(p, e)
PY
grep -h '"at"' run/*/root/admin/START_*.json | grep -o '"at":"[^"]*"\|"pid":[0-9]*' | paste - - | head
free -g | sed -n 2p
