"""A right release of the real read as far as this PC can show it: host, uid, POSIX and one attached kind are pretended in this process only."""
from base import *
import copy
import release41 as r
from store41 import Refused, sha, wire, put
here = folder('real')
f = lambda name: str(here / name)
table = {}
for s in SEEDS:
    for k in ('origins', 'closed', 'files', 'fit'):
        put(here / (s + '_' + k), b'x\n')
    table[s] = dict(origins=dict(path=f(s + '_origins'), sha256=sha(b'x\n')), **{k: dict(path=f(s + '_' + k)) for k in ('closed', 'files', 'fit')})
common = dict(mode='real', rehearsal=issue41.DROP, host=r.HOST, uid=r.UID, counts=r.COUNTS, tables=table, labels=dict(kind='real-kind', where='/somewhere'))


def ask(rel, pin, now=None, posix=True, kinds=()):
    r.POSIX, r.ATTACHED = posix, {k: True for k in kinds}
    try:
        return r.check(rel, pin, now_ns=now or time.time_ns(), code_root=Q / 'code', host=r.HOST, uid=r.UID, interpreter=Path(sys.executable)).mode + ' accepted'
    except Refused as e:
        return 'refused ' + str(e)


rel, pin = issue41.issue(here / 'issue', Q / 'code', PARTS, **common)
print('as it is on the site today', ask(rel, pin))
print('one attached kind, pretended', ask(rel, pin, kinds=('real-kind',)))
for name, change in dict(made_up_labels=dict(labels=PARTS['labels']), rehearsal_key=dict(rehearsal=dict(root=str(W), files='disk', module='none', args={})), other_counts=dict(counts=[25, 1, 1]),
                         made_up_tables=dict(tables=PARTS['tables'])).items():
    rel, pin = issue41.issue(here / 'issue', Q / 'code', PARTS, **dict(common, **change))
    print('real mode with', name, ask(rel, pin, kinds=('real-kind', 'made-up')))
