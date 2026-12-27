"""Usage: check_rest.py joint <new folder>  |  check_rest.py finish <new folder>  |  check_rest.py store <new folder>. Made-up seeds only.
joint   the eight members with the new record, without it, and with a failed one; restore() never asks for it; a member that carries it is refused
finish  F_acted and F_decision both fail: the process waits for F_acted alone, finish() then stores both; F_decision alone: nothing waits
store   the real private store takes the name, on disk with its log lines; a write fault leaves <name>.unsealed"""
import json

from setup_test import *

what, out = sys.argv[1], Path(sys.argv[2])
out.mkdir(parents=True)
J = lambda p: json.loads(p.read_bytes())
O = Q / 'out'
arrays = lambda f, arm: check_records40.record((f / arm).read_bytes())


def stage(sink, seed=20261006):
    view, cert, order, binding = d.seed_inputs(seed, 6, True, {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}, 'raw')
    return staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, cert, order, sink, binding)


if what == 'joint':
    import check_extra40 as X
    asked, right = [], staged.restore
    staged.restore = lambda state, read, index: right(state, lambda arm: (asked.append(arm), read(arm))[1], index)

    def members(*folders):
        files = X.rebuild([(J(O / f / 'receipts.json')['handed'], [O / f]) for f in folders], d.SEEDS)
        files.pop('')
        return files
    a, b, c = members('old06', 'old07', 'old08'), members('new06', 'new07', 'new08'), members('w2', 'new07', 'tk' if 0 else 'new08')
    d.check('eight members', len(a), 8)
    d.check('the same bytes with the record, and with a failed one', ([k for k in a if a[k] != b[k]], [k for k in a if a[k] != c[k]]), ([], []))
    d.check('the joint step never asks for the record, the flags or a journal', sorted({x for x in asked if x in ('F', 'C') or x.startswith(('F_acted', 'F_decision'))}), [])
    d.check('no member names it', [k for k in b if any(w in b[k] for w in (b'F_decision', b'residual_N6', b'residual_S', b'"projection":['))], [])
    h, v = arrays(O / 'new06', 'F_decision')
    for kind in ('statistics', 'projection', 'profile', 'endpoint'):
        x = json.loads(b[X.N[kind]])
        d.check(kind + ': as it is', X.contents(kind, x, set(d.ids)), [])
        d.check(kind + ': with the projection of each window it is refused', bool(X.contents(kind, dict(x, decision=v['projection'].tolist()), set(d.ids))), True)
        d.check(kind + ': by window name it is refused', bool(X.contents(kind, dict(x, decision=dict(zip(d.ids, v['projection'].tolist()))), set(d.ids))), True)
elif what == 'finish':
    z = stage(d.Folder(out / 'first', ['F_acted', 'F_acted_2', 'F_decision', 'F_decision_2']))
    d.check('waits for F_acted alone', (staged.unfinished(z), z.held is not None, sorted(z.unrecorded)), (['F_acted'], True, ['F_acted', 'F_acted_2', 'F_decision', 'F_decision_2']))
    left = staged.finish(z, d.Folder(out / 'later', ['F_decision_3', 'F_decision_4']), d.draws)
    d.check('finish() stores F_acted; F_decision fails again and nothing waits', (left, z.held is None, sorted(p.name for p in (out / 'later').iterdir()), staged.kept(z.receipts, 'F_decision')),
            ([], True, ['F_acted_3', 'F_decision_3', 'F_decision_4'], None))
    z = stage(d.Folder(out / 'second', ['F_acted', 'F_acted_2', 'F_decision', 'F_decision_2']))
    left = staged.finish(z, d.Folder(out / 'later2'), d.draws)
    d.check('finish() stores both', (left, sorted(p.name for p in (out / 'later2').iterdir())), ([], ['F_acted_3', 'F_decision_3']))
    rest = lambda f, arm: (lambda b: b[b.index(b'\n'):])((f / arm).read_bytes())
    d.check('with the same numbers', rest(out / 'later2', 'F_decision_3') == rest(O / 'new06', 'F_decision'), True)
    for f in ('F_acted', 'F_acted_2', 'F_decision', 'F_decision_2'):
        (out / 'second' / f).rename(out / 'second' / (f + '.unsealed'))
    v = check_records40.verdict(out / 'second', out / 'later2')
    d.check('acceptance over both folders', (v[:4], any('F_decision' in x and 'unsealed' not in x for x in v[4])), ((0, [], 'accepted', []), False))
else:
    import store41
    log = []
    z = stage(store41.Sink(store41.fresh(out, 'stage_1'), log.append))
    d.check('real store: records', (len(z.receipts), z.unrecorded, staged.unfinished(z)), (11, {}, []))
    d.check('real store: the bytes of the stand-in', [p.name for p in (O / 'new06').iterdir() if p.name != 'receipts.json' and p.read_bytes() != (out / 'stage_1' / p.name).read_bytes()], [])
    d.check('real store: log line', [e['sha256'] == z.receipts['F_decision'] for e in log if e.get('arm') == 'F_decision' and e['event'] == 'sealed'], [True])
    log, sink = [], store41.Sink(store41.fresh(out, 'stage_2'), lambda e: log.append(e))
    plain = store41.Handle.write
    store41.Handle.write = lambda self, b: (_ for _ in ()).throw(OSError(28, 'made-up')) if self.arm.startswith('F_decision') else plain(self, b)
    z = stage(sink)
    store41.Handle.write = plain
    d.check('real store, disk full for this record: named, not waiting', (staged.unfinished(z), z.unrecorded, z.held), ([], {'F_decision': 'OSError', 'F_decision_2': 'OSError'}, None))
    d.check('real store: what lies there', sorted(p.name for p in (out / 'stage_2').iterdir() if 'F_decision' in p.name), ['F_decision.unsealed', 'F_decision_2.unsealed'])
    v = check_records40.verdict(out / 'stage_2')
    d.check('acceptance', (v[:4], sum('F_decision: not stored' in x for x in v[4])), ((0, [], 'accepted', []), 1))
sys.exit(d.done())
