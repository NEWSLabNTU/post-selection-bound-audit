"""Made-up data only: where the two fits of one seed part. Usage: diag01.py <data folder> <seed>"""
import json, sys
from pathlib import Path
from types import SimpleNamespace as NS
HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE / 'code')]
import numpy as np
import ledger41
from fit29 import main, native, independent, features_v1
parts, seed = json.loads((Path(sys.argv[1]) / 'parts.json').read_text()), int(sys.argv[2])
src = ledger41.Source(ledger41.Files(), parts['inputs'], parts['ledgers'], parts['counts'], 'last_two_valid')
src.roster(); src.histories(); src.open(seed)
lib = main.library()
main_x, second_x = [], []
for i in range(len(src.ids)):
    m = src.meta(i)
    L = len(m.outs); k = sum(s is not None for s in m.slots) - 1
    common, ctx = main.features.history_columns(m.history, k + L, L)
    c2, v2 = ledger41.context(m)
    main_x.append(np.r_[ctx if L else np.zeros(18), common]); second_x.append(np.r_[c2, common])
a, b = np.array(main_x), np.array(second_x)
print('largest difference', np.abs(a - b).max())
has = [i for i, m in enumerate(src.fixed) if m.outs]
print('windows with candidates', len(has))
for j, n in enumerate([*features_v1.CTX_NAMES]):
    x, y = a[has, j], b[has, j]
    print('%-26s main sd %.3g range %.3g | second sd %.3g range %.3g | diff %.3g' % (n, x.std(), np.ptp(x), y.std(), np.ptp(y), np.abs(x - y).max()))
