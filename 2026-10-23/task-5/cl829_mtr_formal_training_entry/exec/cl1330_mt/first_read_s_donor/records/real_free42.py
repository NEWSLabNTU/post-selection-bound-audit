"""release41.check() on a label-free release in mode 'real'. The PC is not 241, so in this process alone the names of the host, the user, the counts
and the two label places are replaced; the logic is the file's own. Nothing is started. Also: every new file parses as python 3.10.
Usage: test_real_free.py <tree> <varied_ppp> <new folder> <more .py files ...>"""
import ast
import json
import socket
import sys
import time
from pathlib import Path

TREE, DATA, OUT = (Path(x).resolve() for x in sys.argv[1:4])
sys.path[:0] = [str(TREE / 'rehearsal'), str(TREE / 'code')]
import issue41
import release41

OUT.mkdir(mode=0o700)
parts, LOG = json.loads((DATA / 'parts.json').read_bytes()), []
release41.POSIX, release41.HOST, release41.UID, release41.COUNTS = True, socket.gethostname(), 0, parts['counts']
release41.LABEL_PLACES = tuple(str(OUT / k) for k in ('causal_labels.tfrecord', 'converted'))
some = parts['tables']['20261006']['fit']
tables = {s: dict(origins=some, closed=dict(path=some['path']), files=dict(path=some['path']), fit=dict(path=some['path'])) for s in parts['tables']}
drop = {k: issue41.DROP for k in (*release41.SIGNED, 'rehearsal')}
good = dict(drop, mode='real', kind='MTR_WOMD_LABEL_FREE_PASS', labels=dict(kind='none', closed=list(release41.LABEL_PLACES)), tables=tables)
npz = parts['inputs']['npz_root']
for name, want, changes in (
        ('good', None, {}), ('one label place is missing', 'labels', dict(labels=dict(kind='none', closed=[release41.LABEL_PLACES[0]]))),
        ('an input below a closed place', 'input_below_a_closed_place', dict(labels=dict(kind='none', closed=[*release41.LABEL_PLACES, npz]))),
        ('a label source named beside it', 'labels', dict(labels=dict(good['labels'], seeds={'20261006': 'x'}))),
        ('the kind of the read without a source', 'kind', dict(kind='MTR_WOMD_FIRST_READ')),
        ('the read with a source nobody attached', 'keys', dict(kind='MTR_WOMD_FIRST_READ', labels=dict(kind='causal')))):
    path, pin = issue41.issue(OUT / 'issue', TREE / 'code', parts, **dict(good, **changes))
    try:
        rel = release41.check(path, pin, now_ns=time.time_ns(), code_root=TREE / 'code', host=socket.gethostname(), uid=0, interpreter=Path(sys.executable))
        got = None if rel.free and rel.mode == 'real' else 'accepted otherwise'
    except Exception as e:
        got = str(e)
    LOG.append(got == want)
    print('ok  ' if LOG[-1] else 'FAIL', name, '|', got)
t = release41.TEMPLATE(True)
LOG.append(not set(t) & release41.SIGNED and t['labels']['closed'] == list(release41.LABEL_PLACES) and set(release41.TEMPLATE()) - set(t) == release41.SIGNED)
print('ok  ' if LOG[-1] else 'FAIL', 'template label-free')
for p in [*map(Path, sys.argv[4:]), *(TREE / 'code').glob('*41.py'), *(TREE / 'rehearsal').glob('*41.py')]:
    ast.parse(p.read_bytes(), feature_version=(3, 10))
print('all parse as 3.10')
print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
sys.exit(1 if LOG.count(False) else 0)
