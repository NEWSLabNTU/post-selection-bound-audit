"""CL739 own tooling: replace __NAME__ by base64(file) and __NAME_SHA__ by sha256(file) in a template.
usage: python -I -B tools/fill_template.py TEMPLATE OUT NAME=FILE [NAME=FILE ...]"""
import base64, hashlib, os, sys
tmpl, out = sys.argv[1], sys.argv[2]
s = open(tmpl, encoding='utf-8').read()
for kv in sys.argv[3:]:
    k, p = kv.split('=', 1)
    data = open(p, 'rb').read()
    s = s.replace('__%s_SHA__' % k, hashlib.sha256(data).hexdigest()).replace('__%s__' % k, base64.b64encode(data).decode())
if '__' in s.replace('__init__', ''):
    import re
    left = sorted(set(re.findall(r'__[A-Z0-9_]+__', s)))
    if left:
        raise SystemExit('unfilled: %s' % left)
if os.path.exists(out):
    raise SystemExit('output exists')
open(out, 'w', encoding='utf-8', newline='\n').write(s)
print(hashlib.sha256(s.encode()).hexdigest(), out)
