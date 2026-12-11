set -eu
python3 -B - <<'PY'
import json
from pathlib import Path
paths = [
 '/home/thsxw/cl131/cl169_posthoc_s3/store/store_s2.npz',
 '/home/thsxw/cl131/cl169_posthoc_s3/store/store_s2.sha256',
 '/home/thsxw/cl131/formal_s20261007/ledger/HEADER.json',
 '/home/thsxw/cl131/formal_s20261007/cache_v2/HEADER.json',
 '/home/thsxw/cl131/cl151_scoring/out/actions.csv',
 '/home/thsxw/cl131/cl151_scoring/out/windows.csv',
 '/home/thsxw/cl131/cl151_scoring/out/SUMMARY.json',
 '/home/thsxw/cl131/cl152_desc/out/T1_B1.csv',
 '/home/thsxw/cl131/cl152_desc/out/window_quantities.csv',
 '/home/thsxw/cl131/cl155_posthoc/out/T1_A1_good_action_width.csv',
 '/home/thsxw/cl131/cl158_posthoc2/out/T1_A_swap_vs_deletion.csv',
 '/home/thsxw/cl131/cl160_uncertainty/out/T1_spearman.csv',
]
for name in paths:
 p = Path(name)
 print(json.dumps({'path': name, 'exists': p.exists(), 'file': p.is_file(), 'bytes': p.stat().st_size if p.is_file() else None}))
PY
