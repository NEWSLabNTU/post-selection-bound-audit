"""The later joint process on the sealed records of three seed processes, with the new writer. Compares the registered
members with the original all-in-memory route on the same made-up data.
Usage: run_joint40.py <new folder> <06> <07> <08> <reference folder> <gates, three letters p or r>"""
import json
import sys
from pathlib import Path

import made38 as d
import check_extra40
import check_records40
import check_statistics31
import staged_r10 as staged
import mtr_sink40 as sink
import mtr_parent29
import paper29
import run_sink_r1 as base
from fit29 import dual
from old_journal38 import without_fde

out, folders, ref, gates = Path(sys.argv[1]), [Path(x) for x in sys.argv[2:5]], Path(sys.argv[5]), sys.argv[6]
out.mkdir(parents=True)
J = lambda p: json.loads(Path(p).read_bytes())
rec = [J(f / 'receipts.json') for f in folders]
always = {'F', 'F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint'}
for x, g in zip(rec, gates):
    h = x['handed']
    d.check('%d: gate' % h['seed'], x['passed'], g == 'p')
    d.check('%d: records sealed, none failed' % h['seed'], (set(h['receipts']), h['unrecorded'], h['failure']),
            (always | ({'C', 'C_product', 'C_profile'} if g == 'p' else set()), {}, None))
    d.check('%d: nothing is left in the process' % h['seed'], x['unfinished'], [])
    k = d.n if g == 'p' else 0
    d.check('%d: every stream taken once from start to end' % h['seed'], x['reads'],
            {'F': d.n, 'second view': k, 'C': k, 'O_CERT': k})
opened = []


def reader(folder):
    def read(arm):
        opened.append(arm)
        return (folder / arm).read_bytes()
    return read


parts = {x['handed']['seed']: staged.restore(x['handed'], reader(f), d.index) for x, f in zip(rec, folders)}
d.check('the joint step opens the derived records only, and never the flags', sorted(set(opened)),
        sorted((always | {'C_product', 'C_profile'}) - {'F', 'F_acted'}))
r = staged.combined(parts, d.ids, d.draws, d.index)
staged.beside(r, parts, d.ids)
p = staged.paired(r, parts, d.draws)
ticks = iter(range(1000, 2000))
origin = base.Origin(out / 'aggregate')
rc, note, pins = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(), lambda: next(ticks),
                             offered=d.SEEDS, paired=p)
N = sink.NAMES
d.check('writer: status', (rc, note), (0, 'main and supplement received'))
d.check('writer: order of the members', [x for x, _ in origin.bound],
        [N[k] for k in ('primary', 'supplement', 'certificate', 'statistics', 'projection', 'profile', 'endpoint', 'exit')])
for k in ('primary', 'supplement', 'certificate'):
    d.check(N[k] + ': same bytes as the original programs', d.H((origin.root / N[k]).read_bytes()),
            d.H((ref / 'aggregate' / N[k]).read_bytes()))
d.check(N['statistics'] + ': same bytes as what the original programs held in memory',
        d.H((origin.root / N['statistics']).read_bytes()), d.H((ref / 'in_memory.json').read_bytes()))
d.check('acceptance of the statistics', check_statistics31.verdict(origin.root / N['statistics'])[0], 0)
for x, f in zip(rec, folders):
    s = str(x['handed']['seed'])
    if x['passed']:
        d.check(s + ': each C journal names its own F journal', [json.loads((g / 'C').read_bytes().split(b'\n', 1)[0])['formal'] ==
                d.H((g / 'F').read_bytes()) for g in (f, ref / s)], [True, True])
    d.check(s + ': F and C journals same bytes as the original ones without the two FDE columns',
            [(f / a).read_bytes() == without_fde((ref / s / a).read_bytes(), d.H((f / 'F').read_bytes()) if a == 'C' else None)
             for a in ('F', 'C') if (f / a).exists()],
            [True] * (2 if x['passed'] else 1))
e = J(origin.root / N['exit'])
d.check('exit record: pins and notes of the three new members, no second read',
        ([(e[k] == d.H((origin.root / N[k]).read_bytes()), e[k + '_note']) for k in ('projection', 'profile', 'endpoint')],
         e['second_read_requested']), ([(True, 'recorded')] * 3, False))
j = J(origin.root / N['projection'])
k = gates.count('p')
s = j['site']
d.check('projection: joint status, passers, site', (j['status'], j['n_passing'], j['analysis'], j['site_index']),
        ('complete', k, 'projection_sign_S7', 7))
d.check('projection: registered wording is there', (bool(j['disclosure']), bool(s['reading_text']), bool(s['tier']),
        s['label']), (True, k >= 2, k >= 2, 'two of three registered seeds passed the usability gate' if k == 2 else None))
print('       reading:', s['reading_text'], '| reason:', s['reason'])
d.check('projection: a seed whose gate failed carries no value', [j['seeds'][str(q)] for q, g in zip(d.SEEDS, gates) if g != 'p'],
        [{'status': 'archived, not interpreted'}] * (3 - k))
seeds = [(x['handed'], [f]) for x, f in zip(rec, folders)]
code, absent, held = check_extra40.verdict(origin.root, seeds)
d.check('acceptance: every member is what the sealed records give, nothing absent', (code in (0, 2), absent), (True, []))
for f, g in zip(folders, gates):
    v = check_records40.verdict(f)
    d.check(f.name + ': acceptance of its records', (v[0], v[1], v[2], v[3]), (0, [], 'accepted' if g == 'p' else 'not due', []))
print('       held back for size: %d, e.g. %s' % (len(held), held[:3]))
texts = [(origin.root / N[q]).read_bytes() for q in ('projection', 'profile', 'endpoint')] + [
    (f / a).read_bytes() for f in folders for a in ('F_projection', 'F_profile', 'F_endpoint', 'C_profile') if (f / a).exists()]
d.check('no window name in the new files or records', sum(w.encode() in t for w in d.ids for t in texts), 0)


def lists(x):
    if isinstance(x, dict):
        for v in x.values():
            yield from lists(v)
    elif isinstance(x, list):
        yield len(x)
        for v in x:
            yield from lists(v)


longest = max(q for k in ('statistics', 'projection', 'profile', 'endpoint') for q in lists(J(origin.root / N[k])))
d.check('joint files: no list longer than five, so no value or flag per window and no replicate means', (longest <= 5, d.n > 5), (True, True))
d.check('joint files: the flags of no arm of no seed, as a list, as a text or as a word per window',
        [k for k in N for f in folders for a, v in check_records40.record((f / 'F_acted').read_bytes())[1].items() for t in (v.tolist(), [bool(x) for x in v], [int(x) for x in v])
         for s_ in (json.dumps(t), json.dumps(t, separators=(',', ':')), ''.join(str(int(x)) for x in v)) if s_.encode() in (origin.root / N[k]).read_bytes()], [])
sizes = sorted({q for t in texts for q in lists(json.loads(t.split(b'\n', 1)[0]))})
d.check('no list as long as the windows, their frames or their actions: only pairs, triples, five metrics, replicates',
        set(sizes) <= {0, 1, 2, 3, 5, 1000, 2000}, True)
print('       list lengths', sizes)
sys.exit(d.done())
