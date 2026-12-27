"""Times between the runs of rehearsal 04 (production intervals), from RUNS.jsonl as read into records/READ_LONG_241.txt."""
import json
from pathlib import Path
t = (Path(__file__).resolve().parents[1] / 'records/READ_LONG_241.txt').read_text(encoding='utf-8').splitlines()
runs = [json.loads(x) for x in t[t.index('RUNS') + 1:] if x.startswith('{') and '"start"' in x]
runs.sort(key=lambda r: r['start'])
for a, b in zip(runs, runs[1:]):
    print('%s ends -> %s starts: %.1f s' % (a['name'], b['name'], b['start'] - a['end']))
