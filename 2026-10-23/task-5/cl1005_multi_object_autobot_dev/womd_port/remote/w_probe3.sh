set -u
F=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
A=/mnt/evo/thsxw/cl436_a_dev35_02
ls -la $F/bindings $A/bindings $A/bindings/cl893 2>&1 | head -60
python3 - <<'PY'
import json, os
F='/home/thsxw/cl436_womd_reader/formal_dev35_evo20'
A='/mnt/evo/thsxw/cl436_a_dev35_02'
def show(p, depth=0):
    d = json.load(open(p))
    print('==', p, 'keys', sorted(d)[:60])
    return d
for p in (F+'/bindings/FORMAL_LAUNCH.json',):
    if os.path.exists(p):
        d = show(p)
        for k in ('search_path','environment','env','python','argv','commands','cwd','import_plans','seeds'):
            if k in d:
                print(k, json.dumps(d[k])[:1500])
for root, _, files in os.walk(F+'/bindings'):
    for f in sorted(files):
        if 'ENV' in f.upper():
            print(f, open(os.path.join(root, f)).read()[:1500])
for p in (A+'/bindings/cl893/config.json',):
    if os.path.exists(p):
        d = show(p)
        print('standin_truth', d.get('standin_truth')); print('task_root', d.get('task_root')); print('formal_root', d.get('formal_root'))
        print('real' in d, {k: (v if not isinstance(v, (dict, list)) else '...') for k, v in d.items()})
for root, _, files in os.walk(A+'/bindings'):
    for f in sorted(files):
        if 'env' in f.lower():
            print(os.path.join(root, f)); print(open(os.path.join(root, f)).read()[:2000])
PY
sha256sum $A/bindings/cl893/config.json 2>/dev/null
echo === end
