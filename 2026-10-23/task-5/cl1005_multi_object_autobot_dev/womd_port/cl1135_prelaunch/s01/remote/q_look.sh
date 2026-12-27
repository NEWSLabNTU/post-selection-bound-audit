date -Iseconds
W=/home/thsxw/cl131/cl1005_multiobj/womd; F=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
echo "== listing (names, sizes)"; find $F -maxdepth 3 -printf '%y %s %P\n' | LC_ALL=C sort -k3 | head -120
/usr/bin/python3 -I -S -B - $W/cfg_v4/config_real.json $F/bindings/config.json <<'PY'
import json, sys, hashlib
for p in sys.argv[1:]:
    b = open(p, 'rb').read(); c = json.loads(b)
    print('=====', p, hashlib.sha256(b).hexdigest())
    def show(o, pre='', d=0):
        for k, v in o.items():
            if isinstance(v, dict) and d < 2 and len(v) < 40: show(v, pre + k + '.', d + 1)
            else: print('  ' + pre + k, '=', json.dumps(v, ensure_ascii=False)[:260])
    show(c)
PY
sed -n 1,400p $F/bindings/RELEASE.json | head -c 1500
