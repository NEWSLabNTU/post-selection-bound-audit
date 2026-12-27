"""Synthetic only: rerun the 'ok' case of synthetic_join.py in a new folder and show which part of validate_join
refuses its return (synthetic values only). usage (from T5): diag_join_01.py <new folder> <request.sh of a run>"""
import json
import subprocess
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import validate_join as v  # noqa: E402

folder = Path(sys.argv[1])
folder.mkdir()
p = subprocess.run([sys.executable, '-I', '-B', str(HERE / 'synthetic_join.py'), 'case', 'ok', str(folder),
                    sys.argv[2]], capture_output=True)
line = [ln for ln in p.stdout.decode('utf8').splitlines() if ln.startswith('CASE ')][0]
r = json.loads(line[5:])
print('rc', r['rc'], 'stdout head', r['stdout'][:60])
g = json.loads(r['stdout'][5:-1])['groups']
for part in ('projection', 'summary', 'record'):
    try:
        getattr(v, part)(g[part])
        print(part, 'ok')
    except Exception:
        print(part, 'REFUSED')
        traceback.print_exc(limit=3)
print(json.dumps(g['projection'])[:1500])
print(json.dumps(g['record']))
for s, row in g['summary'].items():
    print(s, json.dumps(row)[:600])
