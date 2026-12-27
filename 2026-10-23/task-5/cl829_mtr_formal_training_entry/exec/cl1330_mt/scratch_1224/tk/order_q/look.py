"""Keys (never values other than state words) of the acceptance and label-free receipts that speak of order or of a distance; and the order rows of the main table."""
import json, re
from pathlib import Path
M = Path(__file__).resolve().parents[3]
W = re.compile('order|perm|mm|dist|limit|line|thresh|max', re.I)


def walk(x, at=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from walk(v, at + '/' + k)
    elif isinstance(x, list):
        for v in x[:1]:
            yield from walk(v, at + '[]')
    else:
        yield at


for p in sorted((M / 'first_read_final/dress/receipts_4').glob('*.json')):
    if p.name[:5] in ('ACCEP', 'PRELA'):
        print(p.name, sorted({k for k in walk(json.loads(p.read_bytes())) if W.search(k)}))
names = (M / 'first_read_two_kept/code/TABLE_NAMES31.txt').read_text('utf-8').splitlines()
print(len(names), [n for n in names if re.search('order|O_|O[1-9]', n)][:40])
