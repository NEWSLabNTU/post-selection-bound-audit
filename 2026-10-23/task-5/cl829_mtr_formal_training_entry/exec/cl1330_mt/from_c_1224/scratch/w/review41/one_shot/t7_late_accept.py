"""1: the release ends between its check and the access. 2: the acceptance leaves no record and a person says accept."""
from kit import *
here = new('late')
now = time.time_ns()
path, sha = issue(here, faults={'seed_20261006': ['slow:15', 'full:CHECK:1']}, valid_from_ns=now - 10 ** 9, expires_ns=now + 12 * 10 ** 9)
root = here / 'root'
prelabelled(path, sha)
p = run41.entry(path, sha, '20261006')
until(root / 'admin/HOLD_20261006_01.json')
x = opened(here)
print('     the label source was opened %.1f s after expires_ns' % ((int(x[0][1]) - (now + 12 * 10 ** 9)) / 1e9))
h = J(root / 'admin/HOLD_20261006_01.json')
print('     HOLD', h['state'], 'rc', h['rc'], h['allowed'])
order(root, '20261006', 1, 'accept')
p.communicate()
d = J(root / 'admin/HANDED_20261006.json')
print('     entry', p.returncode, '| HANDED acceptance', d['acceptance'], 'judged', d['judged'][:8], '| CHECK records', [q.name for q in (root / 'admin').glob('CHECK*')])
