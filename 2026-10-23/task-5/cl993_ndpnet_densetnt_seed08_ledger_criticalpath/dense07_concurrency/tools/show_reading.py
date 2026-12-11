"""Print a read133 record in short form: top-level fields, and per seed every field with long values cut.

Usage: python -B show_reading.py <record path>
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import readings as rd  # noqa: E402

r = rd.load(sys.argv[1])


def short(v, n=300):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + f'... ({len(s)} chars)'


for k, v in r.items():
    if k != 'ledgers':
        print(f'{k}: {short(v)}')
for seed, led in r.get('ledgers', {}).items():
    print(f'=== {seed}')
    for k, v in led.items():
        print(f'  {k}: {short(v)}')
