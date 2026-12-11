"""Actions per window before and after a reading's committed-window count, from the local windows.jsonl (the 133 copy
has the same digest, records/server_01_preflight.txt). Tells whether the later part of the 06 run had larger windows.
Usage: python -B window_mix06.py <read133 record taken while 06 ran>"""
import json
import statistics
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import readings as rd  # noqa: E402
k = rd.load(sys.argv[1])['ledgers']['20261006']['snapshot']['windows']
acts = [json.loads(x)['actions'] for x in rd.WINDOWS.read_text(encoding='utf-8').splitlines() if x.strip()]
for name, part in (('windows 1..%d' % k, acts[:k]), ('windows %d..%d' % (k + 1, len(acts)), acts[k:])):
    print(f'{name}: {len(part)} windows, {sum(part):,} actions, mean {statistics.mean(part):.1f}, '
          f'median {statistics.median(part):.0f}, max {max(part)}')
