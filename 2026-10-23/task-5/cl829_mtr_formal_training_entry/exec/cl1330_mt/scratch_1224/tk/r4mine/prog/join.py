"""One file of answers for every row of the plan, once each: the reviewer's own run as far as it is there, my tail for the rest; rows that both have must be equal.
Usage: join.py <plan> <reviewer's out> <my out>... <joined>"""
import json, sys
from pathlib import Path
want = [json.loads(x)['id'] for x in Path(sys.argv[1]).read_text().splitlines()]
got, twice = {}, 0
for p in sys.argv[2:-1]:
    for x in Path(p).read_text().split('\n')[:-1]:      # a line on its way has no end yet
        r = json.loads(x)
        if r['id'] in got:
            twice += 1
            assert got[r['id']] == r, r['id']
        got[r['id']] = r
missing = [i for i in want if i not in got]
print('rows', len(want), 'missing', len(missing), 'answered twice and equal', twice)
if not missing:
    Path(sys.argv[-1]).write_text('\n'.join(json.dumps(got[i], sort_keys=True) for i in want) + '\n', newline='\n')
