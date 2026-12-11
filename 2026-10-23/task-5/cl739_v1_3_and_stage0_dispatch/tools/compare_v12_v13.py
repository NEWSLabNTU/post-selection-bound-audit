"""CL739 own check: compare the v1.3 file SHA list with the v1.2 tar extraction list (both sha256sum format)."""
import sys
def load(p):
    d = {}
    for ln in open(p, encoding='utf-8'):
        sha, name = ln.split(None, 1)
        d[name.strip().lstrip('*').lstrip('./')] = sha
    return d
a, b = load(sys.argv[1]), load(sys.argv[2])
same = sorted(k for k in a if k in b and a[k] == b[k]); changed = sorted(k for k in a if k in b and a[k] != b[k])
added = sorted(k for k in b if k not in a); removed = sorted(k for k in a if k not in b)
print('v1.2 files=%d v1.3 files=%d same=%d changed=%d added=%d removed=%d' % (len(a), len(b), len(same), len(changed), len(added), len(removed)))
for k in changed: print('CHANGED', k, a[k][:8], '->', b[k][:8])
for k in added: print('ADDED', k, b[k][:8])
for k in removed: print('REMOVED', k)
