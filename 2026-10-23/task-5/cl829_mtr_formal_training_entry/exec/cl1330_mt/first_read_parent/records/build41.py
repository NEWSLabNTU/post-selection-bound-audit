"""Build one made-up set for rehearsal/run41.py. Usage: build41.py <base> <gates>"""
import json, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / 'rehearsal')]
import makeup41
t = time.time()
base, gates = Path(sys.argv[1]), sys.argv[2]
folder = base / ('data_' + gates)
parts = makeup41.build(folder, gates=gates)
(folder / 'parts.json').write_text(json.dumps(parts), 'utf-8')
print(gates, parts['counts'], round(time.time() - t), 's')
