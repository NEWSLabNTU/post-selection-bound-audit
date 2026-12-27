"""Print what the audit list of a trial record holds outside the allowed folders, grouped. Usage: python -B show_audit.py <record>"""
import collections, json, re, sys
t = open(sys.argv[1], encoding='utf-8').read(); d = json.loads(re.search(r'^AUDIT_LIST (.*)$', t, re.M)[1])
print('exit', d['exit']); print('writes', d['writes']); print('writes outside', d['writes_outside'])
g = collections.Counter('/'.join(p.split('/')[:7]) for p in d['reads_outside']); print('reads outside', dict(g))
print('reads outside and not below /home/thsxw/cl820/', [p for p in d['reads_outside'] if not p.startswith('/home/thsxw/cl820/')])
print('data files read', len(d['data_files_read'])); g = collections.Counter(p.rsplit('/', 1)[0] for p in d['data_files_read'])
for k, n in sorted(g.items()): print('  ', n, k)
