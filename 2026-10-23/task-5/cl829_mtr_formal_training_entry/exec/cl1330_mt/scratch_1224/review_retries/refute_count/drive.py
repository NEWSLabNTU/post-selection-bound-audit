"""Starts seed_try.py through parent41.start()/finish(), answers with watch/answer41.py as the session may, and looks with watch/look41.py. Usage: drive.py <new folder> <case>"""
import json, os, sys, threading, time, traceback
from pathlib import Path
from types import SimpleNamespace as NS
M = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
sys.path[:0] = [str(M / 'first_read_final/watch'), str(M / 'first_read_final/code'), str(M / 'first_read_fields')]
import answer41, look41, parent41
import common41 as c
from store41 import put, sha, wire

here, case, S = Path(sys.argv[1]).resolve(), sys.argv[2], '20261006'
root = here / 'root'
for p in ('admin', 'orders'):
    (root / p).mkdir(parents=True)
for s in c.SEEDS:
    (root / ('records_%d' % s)).mkdir()
doc = dict(code_root=str(M / 'first_read_final/code'), root=str(root), spare_root='none', run='made', kind='made', poll_seconds=.1, expires_ns=time.time_ns() + 10 ** 15,
           ledgers={S: dict(F=0, C=0, O=0, O_CERT=0)}, access_log=dict(path='made'))
put(root / 'admin/RELEASE.json', wire(doc))
rel = NS(mode='made-up', free=False, doc=doc, sha=sha((root / 'admin/RELEASE.json').read_bytes()))
r = c.Run(rel)
child = parent41.start(r, S, Path(__file__).with_name('seed_try.py'), str(root / 'admin/RELEASE.json'), rel.sha, S, case, str(here))
a = root / 'admin'


def person():
    if case == 'dead':
        while not (here / 'asked.jsonl').exists() or sum(json.loads(x)[1] > 1 for x in (here / 'asked.jsonl').read_text().splitlines()) < 3:
            time.sleep(.05)
        child['p'].kill()
        return
    for k, word, who in ((1, 'stage', 'session'), (2, 'end', None)):
        h = a / ('HOLD_%s_%02d.json' % (S, k))
        while not h.exists():
            time.sleep(.05)
        time.sleep(.5)
        x = json.loads(h.read_bytes())
        print('hold', k, x['state'], x['allowed'], x['fault']['kind'], x['fault']['category'], '->', word)
        if k == 1:
            print(' look41 while it holds:')
            print('\n'.join('   ' + l for l in look41.look(root)[0] if 'asked for again' in l or 'stage:' in l))
        if who:
            answer41.main(str(root), h.name, word, who)
        else:                                            # ends the test, not a part of the finding
            put(root / 'orders' / h.name.replace('HOLD', 'ORDER'), wire(dict(seed=int(S), hold=sha(h.read_bytes()), action=word, by='test')))


t = threading.Thread(target=person)
t.start()
rc = parent41.finish(r, child)
t.join()
print('== case', case, '| rc', rc)
print('ACCESS, behind the access record:')
for x in (a / ('ACCESS_%s.jsonl' % S)).read_bytes().split(b'\n')[1:]:
    print('   ', x.decode())
print('.out of the seed:')
for x in (a / ('%s_01.out' % S)).read_text().splitlines():
    print('   ', x[:260])
print('.err of the seed:', (a / ('%s_01.err' % S)).read_text()[-600:] or 'empty')
n = {}
for x in (here / 'asked.jsonl').read_text().splitlines():
    k, v = json.loads(x)
    n[k] = v
print('asked for at the file system:', n, '| again', sum(n.values()) - len(n))
print('look41 at the end, exit', look41.main(root))
if case == 'dead':
    try:
        parent41.step(r, rel, S, ())
    except Exception as e:
        print('the same line again:', type(e).__name__, e)
