"""Window counts recorded in the PC three-lane run's E9.json (invented data): the retained n and n_eligible per seed,
as a set over the 107 rows.  Explains why the receipt's registered 5858/3247 check refuses it."""
import collections, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
q = json.loads((HERE.parent / 'runs/f4/L3/restricted/E9.json').read_bytes())
seen = collections.Counter()
for key, row in q['rows']['@pairs']:
    for a, c in row['retained']['@pairs']:
        seen[(a, c['n'], c['n_eligible'])] += 1
print(dict(seen))
