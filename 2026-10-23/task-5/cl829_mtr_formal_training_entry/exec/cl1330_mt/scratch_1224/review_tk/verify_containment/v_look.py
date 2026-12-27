"""Finding 6: what look41.look() says of a seed whose F_gain and F_pick were not kept, or are there and not to be used. Copies of the administrative files of plain_06, changed as the program itself would have written them.
Writes only below argv[1]."""
import json
import os
import shutil
import sys
from pathlib import Path

os.environ['OPENBLAS_NUM_THREADS'] = '1'
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
W = BASE / 'first_read_two_kept'
sys.path[:0] = [str(W / 'watch'), str(W / 'code')]
import check_records42 as K
import look41
from store41 import wire

RUN = BASE / 'scratch_1224/w/run41/v2/plain_06/root'
OUT = HERE / sys.argv[1]
OUT.mkdir()
J = lambda p: json.loads(Path(p).read_bytes())
S = '20261006'


def case(name, gone=(), flip=()):
    root, recs = OUT / name, OUT / (name + '_records')
    (root / 'admin').mkdir(parents=True)
    (root / 'orders').mkdir()
    recs.mkdir()
    for p in (RUN / 'records_20261006/stage_01').iterdir():
        if p.name not in gone:
            b = bytearray(p.read_bytes())
            if p.name in flip:
                b[-1] ^= 0x40
            (recs / p.name).write_bytes(bytes(b))
    code, f, state, c, held, line = K.verdict(recs)
    text = '\n'.join([line] + ['REFUSED ' + x for x in f] + ['C: ' + x for x in c] + ['HELD ' + x for x in held] + ['F %s, C %s' % ('REFUSED' if f else 'ACCEPTED', state)]) + '\n'
    for p in (RUN / 'admin').iterdir():
        if S in p.name or p.name == 'RELEASE.json':
            shutil.copyfile(p, root / 'admin' / p.name) if p.name not in ('STORE_%s.jsonl' % S, 'CHECK_%s_01.json' % S, 'HANDED_%s.json' % S) else None
    rows = []
    for x in map(json.loads, (RUN / ('admin/STORE_%s.jsonl' % S)).read_bytes().splitlines()):
        rows += [x] if x['arm'] not in gone else [dict(event='failed', arm=a, kind='MemoryError', at=x['at']) for a in (x['arm'], x['arm'] + '_2')]
    (root / ('admin/STORE_%s.jsonl' % S)).write_bytes(b''.join(map(wire, rows)))
    (root / ('admin/CHECK_%s_01.json' % S)).write_bytes(wire(dict(J(RUN / ('admin/CHECK_%s_01.json' % S)), rc=code, out=text)))
    h = J(RUN / ('admin/HANDED_%s.json' % S))
    h['acceptance'] = code
    h['handed']['receipts'] = {k: v for k, v in h['handed']['receipts'].items() if k not in gone}
    h['handed']['unrecorded'] = {k: 'MemoryError' for a in gone for k in (a, a + '_2')}
    (root / ('admin/HANDED_%s.json' % S)).write_bytes(wire(h))
    lines, codes, _ = look41.look(root)
    print('\n== %s: acceptance %d; HELD lines on the two: %s' % (name, code, [x[:90] for x in held if 'F_gain' in x or 'F_pick' in x]))
    print('   codes of the watch', codes)
    for x in lines:
        if S in x and 'step' not in x[:5]:
            print('   |', x[:260])
    print('   F_gain in what the watch prints:', any('F_gain' in x for x in lines), '; "NOT TO BE USED" or "absent":', any('NOT TO BE USED' in x or 'absent' in x for x in lines))


case('both_kept')
case('neither_kept', gone=('F_gain', 'F_pick'))
case('gain_wrong', flip=('F_gain',))
