"""s0_shift41.py on the made-up set of 25 windows against the receipts of the changed label-free pass, against plain numpy written here, and with
wrong pins. Usage: test_s0.py <code folder> <varied_ppp> <admin folder of a changed run> <new folder>"""
import hashlib
import json
import statistics
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CODE, DATA, ADMIN, OUT = (Path(x).resolve() for x in sys.argv[1:5])
J = lambda p: json.loads(Path(p).read_bytes())
OUT.mkdir()
parts, ok = J(DATA / 'parts.json'), True


def call(doc, name, seed, windows=25, pin=None):
    p = OUT / (name + '.json')
    p.write_text(json.dumps(doc))
    r = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(HERE / 's0_shift41.py'), str(CODE), str(p), pin or hashlib.sha256(p.read_bytes()).hexdigest(), str(seed), str(windows)], capture_output=True)
    return r.returncode, r.stdout.decode().strip(), r.stderr.decode().strip().splitlines()[-1:]


for seed in (20261006, 20261007, 20261008):
    rc, said, err = call(dict(mode='made-up', inputs=parts['inputs'], ledgers=parts['ledgers']), 'doc_%d' % seed, seed)
    print(rc, said, err)
    rows = {a: [json.loads(x) for x in (Path(parts['ledgers'][str(seed)][a]['root']) / 'LEDGER.jsonl').read_bytes().splitlines()] for a in 'FC'}
    far = []
    for f, c in zip(rows['F'], rows['C']):
        path = []
        for a, r in (('F', f), ('C', c)):
            with np.load(Path(parts['ledgers'][str(seed)][a]['root']) / r['file']) as z:
                best = max(range(64), key=lambda k: (float(z['probs'][0, k]), -k))
                path.append([[float(v) for v in q] for q in z['traj'][0, best]])
        far.append(1000 * sum(((x[0] - y[0]) ** 2 + (x[1] - y[1]) ** 2) ** .5 for x, y in zip(*path)) / 30)
    mine = dict(windows=len(far), mean=sum(far) / len(far), median=statistics.median(far), largest=max(far))
    receipt = J(ADMIN / ('PRELABEL_%d.json' % seed))['S0_F_to_C_mm']
    same = rc == 0 and all(abs(mine[k] - receipt[k]) < 1e-9 for k in mine) and 'mean %.6f median %.6f largest %.6f' % tuple(receipt[k] for k in ('mean', 'median', 'largest')) in said
    print('three ways the same' if same else 'NOT THE SAME', mine)
    ok &= same
doc = dict(mode='made-up', inputs=parts['inputs'], ledgers=json.loads(json.dumps(parts['ledgers'])))
for name, arm, key in (('wrong_pin', 'C', 'LEDGER.jsonl'), ):
    doc['ledgers']['20261006'][arm]['pins'][key] = 'ab' * 32
    r = call(doc, name, 20261006)
    print('must refuse', name, r)
    ok &= r[0] == 1 and r[2] == ['store41.Refused: ' + dict(wrong_pin='file_digest', F_given_as_C='ledger_role', other_count='roster_windows', other_document='document_digest', real_without_unit='ledger_frame')[name]]
doc = dict(mode='made-up', inputs=parts['inputs'], ledgers=json.loads(json.dumps(parts['ledgers'])))
doc['ledgers']['20261006']['C'] = doc['ledgers']['20261006']['F']
for name, d, more in (('F_given_as_C', doc, {}), ('real_without_unit', dict(inputs=parts['inputs'], ledgers=parts['ledgers']), {}), ('other_count', dict(mode='made-up', inputs=parts['inputs'], ledgers=parts['ledgers']), dict(windows=24)), ('other_document', doc, dict(pin='ab' * 32))):
    r = call(d, name, 20261006, **more)
    print('must refuse', name, r)
    ok &= r[0] == 1 and r[2] == ['store41.Refused: ' + dict(wrong_pin='file_digest', F_given_as_C='ledger_role', other_count='roster_windows', other_document='document_digest', real_without_unit='ledger_frame')[name]]
print('ALL AS EXPECTED' if ok else 'NOT AS EXPECTED')
sys.exit(0 if ok else 1)
