"""Every kind of history mask through the item 12b window step: does any raise? A raise at one window loses item 12b of the seed."""
from common2 import *
from fit29 import native
rng = np.random.default_rng(7)
m, raw, y, cv, o = d.window(20261006, 6, 6, True)
a = native.decode('MTR', m.slots, m.outs, m.physical, raw)
names, bad = {}, 0
for t in range(20000):
    seen = rng.random(21) < rng.choice([0, .05, .2, .5, .8, 1.])
    seen[20] = True if t % 4 else seen[20]
    h = {k: v.copy() for k, v in m.history.items()}
    h['s0_obj_trajs_mask'][0] = seen
    if t % 3 == 0: h['s0_obj_trajs'][0, ~seen] = 0
    try:
        r = profile33.window(a, y, h, float(rng.choice([0., 3., 8., 15., 40.])))
        assert r[0] in (0,1,2) and r[1] in (-1,0,1,2) and r[2].shape == (3,3) and np.isfinite(r[2][:2]).all()
        names[(r[1], bool(np.isnan(r[2][2,0])))] = names.get((r[1], bool(np.isnan(r[2][2,0]))), 0) + 1
    except Exception as e:
        bad += 1; names[type(e).__name__] = names.get(type(e).__name__, 0) + 1; last = (seen.astype(int).tolist(), str(e))
print('raised', bad, names)
if bad: print(last)
