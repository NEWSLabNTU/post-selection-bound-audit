"""L cut points of the apply step on the 2,915 development windows (menu sizes only): type-7 terciles of positive L and the windows per band.
usage: python -B check_cuts.py APPLY_CODE FEATURE_DIR FEATURE_MANIFEST_SHA"""
import csv
import io
import sys
from pathlib import Path

sys.path.insert(0, sys.argv[1])
import numpy as np  # noqa: E402
from actions import quintiles  # noqa: E402
from wfledger import storage as ST  # noqa: E402

feat = Path(sys.argv[2])
manifest = ST.json_verified(feat / 'MANIFEST.json', sys.argv[3])
raw = (feat / 'eval_windows.csv').read_bytes()
assert ST.digest(raw) == manifest['eval_windows.csv']['sha256']
L = np.array([int(r['L_w']) for r in csv.DictReader(io.StringIO(raw.decode('utf-8')))])
cut = np.quantile(L[L > 0], [1 / 3, 2 / 3], method='linear')
got = quintiles(np.where(L > 0, np.arange(len(L), dtype=np.float64), np.nan), L)
bands = [int(np.sum(got['L_band'] == b)) for b in (-1, 0, 1, 2)]
old = [int(np.sum(L[L > 0] <= 26)), int(np.sum((L > 26) & (L <= 52))), int(np.sum(L > 52))]
ok = cut.tolist() == [19.0, 44.0] and bands == [1000, 655, 636, 624] and got['counts'].sum(axis=0).tolist() == [655, 636, 624]
print('CUTS terciles of positive L %s; windows per band L=0 / low / middle / high %s; with 26 / 52 it would be %s' % (cut.tolist(), bands, old))
print('CUTS', 'PASS' if ok else 'FAIL')
raise SystemExit(not ok)
