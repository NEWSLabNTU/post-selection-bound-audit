date -Iseconds
W=/home/thsxw/cl131/cl1005_multiobj/womd
/usr/bin/python3 -I -S -B - $W/cfg_v4/config_real.json <<'PY'
import collections, hashlib, json, sys
c = json.load(open(sys.argv[1]))
e = c['excluded']; p = e[0] if isinstance(e, list) else e['path']
b = open(p, 'rb').read()
print('excluded file', p, hashlib.sha256(b).hexdigest(), 'bound', e)
rows = [json.loads(l) for l in b.decode().splitlines() if l.strip()]
for k, v in collections.Counter((r['exception_type'], r['message'], r['file'].split('/')[-1], r['function'], r['line'], r['producer_terminal_function']) for r in rows).items(): print(v, k)
PY
echo "=== end"
