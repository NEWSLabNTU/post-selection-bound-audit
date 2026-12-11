"""CL968 supplement 08 item 1: plan for the second H5 build on 241, from the supplement 07 plan with two keys changed.
usage: python -I -B make_s08_inputs.py <plan_s07.json> <out plan_s08.json (new)> [ROOT]
output_root -> ROOT/h5_b, work_dir -> ROOT/work_b (ROOT default /home/thsxw/cl968_h5rehearsal; another ROOT only for
the local rehearsal fixture); every other key
(scenes, manifest with its per-scene digests, mapping, writer, entry, guard, python, sources, batch_id) is kept.
Written with the same json layout as plan_s07.json (indent 1, sorted keys). Prints the keys changed and the digests.
"""
import hashlib, json, os, sys

src, out = sys.argv[1:3]
root = sys.argv[3] if len(sys.argv) > 3 else '/home/thsxw/cl968_h5rehearsal'
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
a = json.load(open(src, encoding='utf-8'))
b = dict(a, output_root=root + '/h5_b', work_dir=root + '/work_b')
changed = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
data = json.dumps(b, indent=1, sort_keys=True).encode()
redo = json.dumps(a, indent=1, sort_keys=True).encode()
print('source layout reproduced by the same dump: %s' % (redo == open(src, 'rb').read()))
with open(out, 'xb') as f:
    f.write(data)
print('plan keys changed: %s' % ', '.join(changed))
print('scene_manifest kept: %s' % (b['scene_manifest'] == a['scene_manifest']))
print('source %s' % hashlib.sha256(open(src, 'rb').read()).hexdigest())
print('output %s' % hashlib.sha256(data).hexdigest())
