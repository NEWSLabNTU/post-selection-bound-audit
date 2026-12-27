"""Review 2. One made-up seed of an unusual kind through staged_r9.seed_stage, then check_records39.verdict.
Usage: gen2.py <seed> <new folder> <large> <good|bad> <modes...>       environment WINDOWS as in made38.py
modes: menus top1 flat six (made38); nocv<k>: only k windows keep a constant velocity; improve: every deletion only improves;
still: every deletion leaves S0 in all windows; nooutside; alone<k>: only the first k windows have neighbours; no_C"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
import made30
import made38 as d
import made35
import numpy as np
from types import SimpleNamespace as NS
import staged_r9 as staged
import check_records39 as K

seed, folder, large, good, modes = int(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), sys.argv[4] == 'good', sys.argv[5:]
n = d.n
num = lambda key: next((int(m[len(key):]) for m in modes if m.startswith(key)), None)
if 'nooutside' in modes:
    for mod in (made30, made35, d):
        mod.width = lambda i, large: 0
    made30.outs.__globals__['width'] = lambda i, large: 0
base, cert = d.window, d.certificate
if any(m in ('menus', 'top1', 'flat', 'six') for m in modes):
    base, cert, _ = d.change([m for m in modes if m in ('menus', 'top1', 'flat', 'six')])
nocv, alone = num('nocv'), num('alone')


def window(i):
    m, raw, y, cv, o = base(seed, i, large, good, 'raw')
    k = sum(s is not None for s in m.slots) - 1
    kinds = np.array([t[0] for t in m.physical])
    dele = np.flatnonzero(kinds == 1)
    if nocv is not None and i >= nocv:
        seen = m.history['s0_obj_trajs_mask'].copy()
        seen[0, :20] = False
        m = NS(**dict(vars(m), history=dict(m.history, s0_obj_trajs_mask=seen)))
        cv = None
    if 'improve' in modes:
        for j in dele:                                       # nearer to the truth by 1 to 20 per cent, every path alike
            f = .01 + .19 * ((7 * j + i) % 31) / 31
            raw['traj'][j] = (y + (1 - f) * (raw['traj'][0].astype(np.float64) - y)).astype(np.float32)
            raw['kept_ids'][j], raw['probs'][j] = raw['kept_ids'][0], raw['probs'][0]
    if 'still' in modes:
        for a in ('traj', 'kept_ids', 'probs'):
            raw[a][dele] = raw[a][0]
    raw['top1'] = raw['probs'].argmax(1).astype(np.int16)
    raw['kept_traj'] = raw['traj'][np.arange(len(raw['traj']))[:, None], raw['kept_ids']]
    if alone is not None and i >= alone:
        slots = d.SLOTS[:1] + [None] * 31
        raw = {a: b[:1] for a, b in raw.items()}
        stage = dict(context=[], outside=[])
        m = NS(**dict(vars(m), slots=slots, outs=[], physical=d.native.menu(slots, []), stage=stage, objects=stage))
        o = o[:0]
    return m, raw, y, cv, o


reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
view, c, _, binding = made35.seed_inputs(seed, large, good, reads, 'raw')
rows = [window(i) for i in range(n)]
occupied = lambda m: sum(s is not None for s in m.slots) - 1


def side():
    for m, a, y, cv, o in rows:
        L = len(m.outs)
        common, ctx = d.main.features.history_columns(m.history, occupied(m) + L, L)
        yield m, a, [0.] * 18 if ctx is None else ctx, common[4], y


def small_cert(i, raw):
    out = cert(seed, i, raw) if not any(x == 'menus' for x in modes) else cert(seed, i, raw)
    return out


view.stream, view.independent = iter(rows), side()
c.stream = ((m, small_cert(i, raw)) for i, (m, raw, *_) in enumerate(rows))
binding.counts = (n, sum(len(m.physical) for m, *_ in rows), sum(occupied(m) for m, *_ in rows))
order = ((m.sid, [s for s in m.slots[1:] if s is not None], o) for m, a, y, cv, o in rows)
t = time.time()
z = staged.seed_stage(seed, d.ids, range(n), view, d.draws, None if 'no_C' in modes else c, order, d.Folder(folder), binding)
(folder / 'receipts.json').write_text(json.dumps(dict(handed=staged.handed(z), passed=bool(z.product.gate['pass']), reads=reads, faults=modes,
                                      unfinished=staged.unfinished(z), held=z.held is not None)), 'utf-8')
print('n', n, 'modes', modes, 'gate', z.product.gate['pass'], z.product.gate['n'], '| projection', z.projection['failure'], '| 12b', z.profile['failure'], '| 12b C',
      z.profile_C and z.profile_C['failure'], '| ends', z.endpoint['failure'], '| C', z.failure, z.unrecorded, '| open', staged.unfinished(z), '%.0f s' % (time.time() - t))
code, bad, state, of_C, held, line = K.verdict(folder)
print('VERDICT', code, line, '| C', state, '| REFUSED', len(bad), bad[:8], '| of C', of_C[:5], '| held', len(held))
