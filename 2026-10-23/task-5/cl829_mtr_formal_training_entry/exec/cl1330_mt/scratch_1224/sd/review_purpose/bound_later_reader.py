"""A later reader's work on the finished made-up run plain_04: the C3 bound for S_donor, from the sealed column and label-free inputs alone.
No label file is opened: Guard refuses any path with 'labels' in it. Reads only; prints counts and made-up distances."""
import json
import sys
from pathlib import Path

import numpy as np

EXEC = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
CODE = EXEC / 'first_read_s_donor/code'
RUN = EXEC / 'scratch_1224/w/run41/v2/plain_04/root'
sys.path.insert(0, str(CODE))
import ledger41
from fit29 import cl240_core, cl243_core, cl259_core, features, native

J = lambda p: json.loads(Path(p).read_bytes())
doc = J(RUN / 'admin/RELEASE.json')
OPENED = []


class Guard(ledger41.Files):
    def get(self, path, pin):
        assert 'labels' not in Path(path).parts, path
        OPENED.append(Path(path).parts[-3:-1])
        return super().get(path, pin)


def record(p):
    line, _, rest = p.read_bytes().partition(b'\n')
    h, v = json.loads(line), {}
    for k, shape in h['arrays']:
        size = 8 * int(np.prod(shape))
        v[k], rest = np.frombuffer(rest[:size], '<f8').reshape(shape), rest[size:]
    assert not rest
    return h, v


src = ledger41.Source(Guard(), doc['inputs'], doc['ledgers'], doc['counts'], doc['science']['cv_rule'])
src.roster()
src.histories()
n = len(src.ids)
L = np.array([len(src.fixed[i].outs) for i in range(n)])
dist = lambda a, b: 1000 * np.linalg.norm(a - b, axis=-1).mean(-1)

for seed in (20261006, 20261007, 20261008):
    folder = [Path(f) for f in J(RUN / ('admin/HANDED_%d.json' % seed))['folders']]
    at = {p.name: p for f in folder for p in f.iterdir()}
    h, v = record(at['F_statistics'])
    g, a = record(at['F_acted'])
    if seed == 20261006:
        print('header keys of F_statistics', sorted(h))
        print('what the header says of the arrays:', h['arms'])
        print('is the new column explained in the header?', 'Sdonor_choice' in json.dumps({k: x for k, x in h.items() if k != 'arrays'}), '| the word donor in the header text?', 'donor' in h['arms'])
        print('header of F_acted, arms:', g['arms'])
    j = v['Sdonor_choice'].astype(int)
    src.open(seed)
    speed, YF, YC, kind, top, six = np.empty(n), [], [], [], [], []
    for i in range(n):
        m, raw, *_ = src.window(seed, 'F', None, i)
        _, ctx = features.history_columns(m.history, sum(s is not None for s in m.slots) - 1 + L[i], int(L[i]))
        speed[i] = features.history_columns(m.history, sum(s is not None for s in m.slots) - 1 + L[i], int(L[i]))[0][4]
        assert speed[i] == ledger41.context(m)[1]
        f = native.decode('MTR', m.slots, m.outs, m.physical, raw)
        m2, raw2, *_ = src.window(seed, 'C', None, i)
        c = native.decode('MTR', m2.slots, m2.outs, m2.physical, raw2)
        assert list(m.physical) == list(m2.physical)
        YF.append(f.Y), YC.append(c.Y), kind.append(np.array([p[0] for p in m.physical]))
        top.append((int(f.win[0]), int(c.win[0]))), six.append((set(f.k[0].tolist()), set(c.k[0].tolist())))
    donor = cl259_core.first_donor(cl243_core.stratum_p3(speed), np.arange(n), speed, list(src.ids), L >= 1)
    S0 = np.array([dist(YF[i][0], YC[i][0]) for i in range(n)])
    on = j >= 0
    assert np.array_equal(on, a['Sdonor|F0'] == 1)
    assert (donor[on] >= 0).all()
    swaps = [np.flatnonzero(k == 2) for k in kind]
    fits_donor = np.array([j[i] < len(swaps[donor[i]]) for i in np.flatnonzero(on)])
    fits_own = np.array([j[i] < len(swaps[i]) for i in np.flatnonzero(on)])
    literal, own_menu, short = S0.copy(), S0.copy(), 0
    for i in np.flatnonzero(on):
        d = donor[i]
        r = swaps[d][j[i]]
        assert r == 1 + (len(YF[d]) - 1 - len(swaps[d])) + j[i]
        literal[i] = S0[i] + S0[d] + dist(YF[d][r], YC[d][r])
        if j[i] < len(swaps[i]):
            q = swaps[i][j[i]]
            own_menu[i] = S0[i] + S0[d] + dist(YF[i][q], YC[i][q])
    inc_every, inc_acting = literal + S0, np.where(on, literal + S0, 0.)
    checked_by_program = max(len(s) for s in swaps)
    beyond = sum(1 for i in np.flatnonzero(on) if len(swaps[donor[i]]) < checked_by_program)
    print(seed, 'windows', n, 'replaceable', int((L >= 1).sum()), 'S_donor acts', int(on.sum()), 'windows with a donor', int((donor >= 0).sum()))
    print('   index inside the menu of the donor', int(fits_donor.sum()), 'of', int(on.sum()), '| index would also fit the own menu', int(fits_own.sum()), '| own menu size differs from the donor menu size in', sum(len(swaps[i]) != len(swaps[donor[i]]) for i in np.flatnonzero(on)))
    print('   bound on the loss, scene mean, mm %.6f | read by mistake in the own menu %.6f' % (literal.mean(), own_menu.mean()))
    print('   bound on the increment: S0 added in every window %.6f | 0 where S_donor did not act %.6f' % (inc_every.mean(), inc_acting.mean()))
    print('   S0 Top-1 raw ID differs in', sum(x != y for x, y in top), '| retained six differ in', sum(x != y for x, y in six))
    print('   acting windows whose donor has a smaller menu than the largest (an index past its end passes the check program):', beyond, 'largest', checked_by_program, 'sizes', sorted({len(s) for s in swaps}))
print('kinds of folders opened by Guard', sorted({'/'.join(x) for x in OPENED})[:20], 'files', len(OPENED))
