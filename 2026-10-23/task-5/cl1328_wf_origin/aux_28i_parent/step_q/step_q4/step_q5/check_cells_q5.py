"""Only the new Q5 memory callback. No files of data, shards, scores, draws or live receiver."""
from contextlib import redirect_stdout, redirect_stderr
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import importlib
import sys
import traceback

D = Path(__file__).resolve().parent
T = D.parents[4]
LOCK = '6a1375b9db383c4c80842f787835dbf39859e7281547de04a8d019606dd80fc0'


def check(name, got, want):
    print(name, 'observed', got, 'expected', want, flush=True)
    if got != want:
        raise AssertionError(name)


def pin(label):
    return sha256(label.encode()).hexdigest()


def main():
    raw = (D / 'LOCK_Q5.tsv').read_bytes()
    check('source lock', sha256(raw).hexdigest(), LOCK)
    table = [line.split('\t') for line in raw.decode().splitlines()[1:]]
    check('program count', len(table), 13)
    for _, rel, digest in table:
        src = T / rel
        check('before ' + src.name, sha256(src.read_bytes()).hexdigest(), digest)
        sys.path.insert(0, str(src.parent))
    for _, rel, _ in table:
        src = T / rel
        mod = importlib.import_module(src.stem)
        check('source ' + src.name, Path(mod.__file__).resolve() == src.resolve(), True)

    import wf_cells_q5 as new
    q = new.q
    m = q.m
    keys = ('off', 'toy')
    blank = m.Window('off', m.cell_k.fold_of('off'), False, 5, 0, 6, 'absent')
    active = m.Window('toy', m.cell_k.fold_of('toy'), True, 31, 1, 63, 'menu')
    axis = dict(scheme='nd-key-rank-v1', ordered_sha=m.axis_nd.ordered_sha(keys), rank=[0, 1])
    layout = ('cl787-ledger-v1', 'formal', 128, 'full', 31, 32, 'Wayformer', 150)
    members = ((0, 'toy', pin('wid'), 'menu', 63, pin('fixture')),)
    seeds = []
    for number in q.SEEDS:
        f = (pin('header'+number), pin('index'+number), pin('code'), pin('cache'))
        old = (17, pin('J'+number), (1, int(number), 17, 2, 3))
        seeds.append(q.Seed(int(number), int(number), True, (pin('full'), pin('prefix')),
                   old, 'fictional', f, f+(f[0],), layout, ((blank, None), (active, None)), members))

    def forbidden(*args):
        raise AssertionError('shard requested')

    held = q.Held('test', pin('f'), pin('cache'), axis, None, 1, tuple(seeds), None, forbidden)
    pos = (0,) + tuple(range(32, 63))
    original = ((0, 'S0', -1, -1),) + tuple((32+i, 'R', i+1, 0) for i in range(31))
    fp, jp = ('windows', 0, 'actions'), (9, 1, 2)
    seed = q.SEEDS[0]
    expected = object()
    for case, result in (('ok', 'projected'), ('F-commit', 'row-binding'),
                         ('J-ordinal', 'row-binding'), ('slot', 'physical-order')):
        trace, f_calls, j_calls = [], [], []

        def f_at(offset, name):
            f_calls.append((offset, name))
            fields = {'kind': 'S0' if not offset else 'R',
                      'slot': -1 if not offset else offset - 31,
                      'candidate': -1 if not offset else 0}
            if case == 'slot' and offset == 32:
                fields['slot'] = 2
            return fields[name]

        def j_at(offset):
            j_calls.append(offset)
            return float(offset)

        def lookup(s, path):
            trace.append((s, path))
            if path == fp:
                row = new.Cells(seed, pin('index'+seed), fp, 'toy', 'menu', 63, pin('wid'), f_at)
                return replace(row, source_sha=pin('other')) if case == 'F-commit' else row
            if path == jp:
                row = new.Cells(seed, pin('J'+seed), jp, 'toy', 'menu', 63, None, j_at)
                return replace(row, path=(9, 0, 2)) if case == 'J-ordinal' else row
            raise AssertionError('unrequested column')

        loan = new._Loan(expected, held, lookup)
        check(case+' start', loan.bind_once(expected, loan.source, loan.scope), True)
        try:
            if case == 'slot':
                rows = q.p._rows(loan.source, loan.scope, seed, loan)
                check('inactive untouched', next(rows), m.Row(blank))
                next(rows)
            else:
                route = loan.route(seed, 'toy')
                check(case+' observed labels', route.actions, original)
                field = loan.take_error(seed, 'toy')
                check('type', (field.kind, field.value.dtype.name, field.value.flags.writeable),
                      ('error_mm', 'float64', False))
                check('same positions', (field.rows, tuple(field.value.tolist())),
                      (pos, tuple(float(i) for i in pos)))
                check('pending', loan.pending, (seed, pin('wid')))
        except ValueError as exc:
            outcome = str(exc)
        else:
            outcome = 'projected'
        check(case+' outcome', outcome, result)
        check(case+' lookup', trace, [(seed, fp)] + ([(seed, jp)] if case in ('ok','J-ordinal') else []))
        check(case+' F offsets and columns', f_calls, [] if case=='F-commit' else
              [(p, f) for p in pos for f in ('kind','slot','candidate')])
        check(case+' J offsets', j_calls, list(pos) if case=='ok' else [])
    for _, rel, digest in table:
        check('after ' + Path(rel).name, sha256((T / rel).read_bytes()).hexdigest(), digest)
    print('PASS Q5 callback only, one positive and three isolated negative cases. No production approval.')


if __name__ == '__main__':
    with (D / 'records' / 'check_cells_q5.txt').open('x', encoding='utf-8', newline='\n') as stream:
        with redirect_stdout(stream), redirect_stderr(stream):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
