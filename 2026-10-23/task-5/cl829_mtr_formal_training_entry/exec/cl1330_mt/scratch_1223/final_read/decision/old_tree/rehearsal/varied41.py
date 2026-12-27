"""The made-up set of makeup41.py with one difference: the windows in ONE have one outside candidate, not two.
Reason: among 25 windows some training subsets of the fits hold only windows with the same number of candidates. The mean of that column is
then off by one rounding, its spread is 3e-18 and not 0, the large window is standardised to 9e16, and the two separately written fits part in
their last digits. The real set has no such subset; tolerance 1e-8 mm can stay. Usage: varied41.py <base folder> <gates> [...]"""
import json
import sys
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parent))
import makeup41
from fit29 import native

ONE = (3, 4, 9, 10, 13, 14, 16, 17, 19, 20)
KEEP = list(range(32)) + list(range(32, 94, 2))


def varied(change):
    def inner(kinds):
        window, certificate, more = change(kinds)

        def one(seed, i, *a, **k):
            m, raw, y, cv, o = window(seed, i, *a, **k)
            if i in ONE and len(m.outs) == 2:
                outs = list(m.outs[:1])
                stage = dict(m.stage, outside=m.stage['outside'][:1])
                raw = {key: v[KEEP] if hasattr(v, "shape") else [v[j] for j in KEEP] for key, v in raw.items()}
                m = NS(**dict(vars(m), outs=outs, physical=native.menu(m.slots, outs), stage=stage, objects=stage))
            return m, raw, y, cv, o
        return one, certificate, more
    return inner


def build(folder, gates):
    right = makeup41.d.change
    makeup41.d.change = varied(right)
    try:
        parts = makeup41.build(folder, gates=gates)
    finally:
        makeup41.d.change = right
    (Path(folder) / 'parts.json').write_text(json.dumps(parts), 'utf-8')
    return parts


if __name__ == '__main__':
    for g in sys.argv[2:]:
        print(g, build(Path(sys.argv[1]) / ('varied_' + g), g)['counts'])
