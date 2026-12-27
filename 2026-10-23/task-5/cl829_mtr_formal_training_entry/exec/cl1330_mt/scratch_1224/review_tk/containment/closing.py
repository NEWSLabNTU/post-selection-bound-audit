"""What 'close' finds when the process is gone: last_state() on copies of the made-up run plain_06, with the new records absent, half written, without a log line, damaged."""
import json
import os
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace as NS

os.environ['OPENBLAS_NUM_THREADS'] = '1'
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
sys.path[:0] = [str(BASE / 'first_read_two_kept/code')]
import seed41

RUN = BASE / 'scratch_1224/w/run41/v2/plain_06/root'
OUT = HERE / sys.argv[1]
OUT.mkdir()
SEED = 20261006
sha = json.loads((RUN / 'admin/PRELABEL_20261006.json').read_bytes())['release']


def case(name, states=False, skip=(), rename=(), unlogged=(), damage=(), without_C=False):
    root = OUT / name
    (root / 'admin').mkdir(parents=True)
    there = root / 'records' / 'stage_01'
    there.mkdir(parents=True)
    shutil.copyfile(RUN / 'admin/PRELABEL_20261006.json', root / 'admin/PRELABEL_20261006.json')
    lines = (RUN / 'admin/STORE_20261006.jsonl').read_bytes().splitlines(True)
    gone = set(unlogged) | set(skip) | set(rename) | ({'C', 'C_product', 'C_profile'} if without_C else set())
    (root / 'admin/STORE_20261006.jsonl').write_bytes(b''.join(x for x in lines if json.loads(x).get('arm') not in gone))
    if states:
        for p in (RUN / 'admin').glob('STATE_20261006_*.json'):
            x = json.loads(p.read_bytes())
            x['folders'] = [str(there)]
            (root / 'admin' / p.name).write_bytes(seed41.wire(x))
    for p in (RUN / 'records_20261006/stage_01').iterdir():
        if p.name in skip or without_C and p.name in ('C', 'C_product', 'C_profile'):
            continue
        b = p.read_bytes()
        if p.name in damage:
            b = b[:-8] + bytes(8)[:7] + b'\x01'
        (there / (p.name + '.unsealed' if p.name in rename else p.name)).write_bytes(b)
    r = NS(admin=root / 'admin', spare=None, rel=NS(sha=sha), records=lambda s, spare=False: root / 'records', path=lambda k, s, n=None: root / 'admin' / ('%s_%s.json' % (k, s)))
    x, k = seed41.last_state(r, SEED)
    print('%-44s state %s, asks a person for: %s' % (name, 'made from the files' if k is None else k, {a: x[a] for a in ('open', 'changed', 'unlogged', 'passed_over', 'differs') if x.get(a)}))


for states in (False, True):
    w = 'states_there_' if states else 'no_state_'
    case(w + 'all', states)
    case(w + 'both_absent', states, skip=('F_gain', 'F_pick'))
    case(w + 'gain_damaged', states, damage=('F_gain',))
case('died_while_F_pick_was_written', rename=('F_pick',), without_C=True)
case('died_before_the_log_line_of_F_gain', unlogged=('F_gain',), skip=('F_pick',), without_C=True)
case('F_gain_without_its_line_else_whole', unlogged=('F_gain',))
