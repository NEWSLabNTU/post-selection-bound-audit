"""Made-up data only. Two questions on plain_04.
1  how the index can be misread: S_choice of the donor window; a row of native.menu; the own menu. And a label-free test a later reader can make:
   the stored increment of S_donor cannot be longer than the move of the donor's replacement.
2  whether the bound as C3 words it covers the real change of the loss and of the increment, with the registered fit run again on the made-up truth."""
import json, sys
from pathlib import Path
import numpy as np
EXEC = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
NEW = EXEC / 'first_read_s_donor'
RUN, DATA = EXEC / 'scratch_1224/w/run41/v2/plain_04/root', EXEC / 'scratch_1224/w/run41/v2/varied_ppp'
OUT = Path(__file__).resolve().parent / ('again_%d' % len(list(Path(__file__).resolve().parent.glob('again_*'))))
OUT.mkdir()
sys.path[:0] = [str(NEW / 'rehearsal'), str(NEW / 'code')]
import direct41 as D
from fit29 import cl298_core
dist = lambda a, b: 1000 * np.linalg.norm(a - b, axis=-1).mean(-1)
size = lambda x: 1000 * np.linalg.norm(x, axis=-1).mean(-1)

def record(p):
    line, _, rest = p.read_bytes().partition(b'\n')
    h, v = json.loads(line), {}
    for k, s in h['arrays']:
        n = 8 * int(np.prod(s)); v[k], rest = np.frombuffer(rest[:n], '<f8').reshape(s), rest[n:]
    return h, v

for seed in D.SEEDS:
    box, right = {}, cl298_core.score_ext
    def keeping(dev, X, Y0, E, acts, donor, *a, **k):
        box.update(dev=dev, acts=acts, donor=donor, E=E, Y0=Y0)
        box['fit'] = right(dev, X, Y0, E, acts, donor, *a, **k)
        return box['fit']
    cl298_core.score_ext = keeping
    try:
        D.one(str(DATA), str(RUN), str(OUT / str(seed)), seed, False)
    finally:
        cl298_core.score_ext = right
    fit, donor, acts, E, Y0 = (box[k] for k in ('fit', 'donor', 'acts', 'E', 'Y0'))
    folder = Path(D.J(RUN / ('admin/HANDED_%d.json' % seed))['folders'][-1])
    v = record(folder / 'F_statistics')[1]
    j, sch = v['Sdonor_choice'].astype(int), v['S_choice'].astype(int)
    assert np.array_equal(j, fit.donor_choice)
    spec = json.loads((RUN / 'admin/RELEASE.json').read_bytes())['ledgers'][str(seed)]
    YC = [x['traj'][np.arange(len(x['probs'])), x['probs'].argmax(1)].astype(float) for x in D.shards(spec['C'])]
    YF = [x['traj'][np.arange(len(x['probs'])), x['probs'].argmax(1)].astype(float) for x in D.shards(spec['F'])]
    on = np.flatnonzero(j >= 0)
    sums = dict(acting=len(on), same_as_S_choice_of_donor=0, donor_has_S_choice=0, menu_row_is_no_replacement=0, increment_within_move=0, own_menu_caught=0, own_menu_fits=0)
    worst = dict(loss=0., increment=0.)
    for i in range(len(j)):
        s0 = dist(YF[i][0], YC[i][0])
        e_f, cal = E[i], fit.calibration[i]
        e_c = e_f + (YC[i][0] - YF[i][0])
        base_f, base_c = size(e_f - cal), size(e_c - cal)
        lf, lc, bound = base_f, base_c, s0
        if j[i] >= 0:
            d = donor[i]
            sw = np.flatnonzero(acts[d]['kind'] == 2); r = sw[j[i]]
            mf, mc = YF[d][r] - YF[d][0], YC[d][r] - YC[d][0]
            lf, lc = size(e_f - cal + mf), size(e_c - cal + mc)
            assert abs((size(e_f) - v['Sdonor|F0'][i]) - lf) < 1e-9
            bound = s0 + dist(YF[d][0], YC[d][0]) + dist(YF[d][r], YC[d][r])
            told = abs(v['Sdonor|F0'][i] - v['baseline'][i])
            sums['same_as_S_choice_of_donor'] += int(sch[d] == j[i]); sums['donor_has_S_choice'] += int(sch[d] >= 0)
            sums['menu_row_is_no_replacement'] += int(acts[d]['kind'][j[i]] != 2)
            sums['increment_within_move'] += int(told <= size(mf) + 1e-9)
            own = np.flatnonzero(acts[i]['kind'] == 2)
            if j[i] < len(own):
                sums['own_menu_fits'] += 1
                sums['own_menu_caught'] += int(told > size(YF[i][own[j[i]]] - YF[i][0]) + 1e-9)
        assert abs(lc - lf) <= bound + 1e-9
        assert abs((base_c - lc) - (base_f - lf)) <= bound + s0 + 1e-9
        if j[i] < 0:
            assert (base_c - lc) - (base_f - lf) == 0
        worst['loss'] = max(worst['loss'], abs(lc - lf) / bound if bound else 0)
        worst['increment'] = max(worst['increment'], abs((base_c - lc) - (base_f - lf)) / (bound + s0) if bound else 0)
    print(seed, sums, 'largest share of the bound used', {k: round(float(x), 3) for k, x in worst.items()}, flush=True)
