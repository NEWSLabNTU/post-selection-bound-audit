"""The last rows of the plan, in the order work_close.py takes them, cut in parts. Usage: tail_plan.py <plan> <rows> <parts> <name>"""
import json, sys
from pathlib import Path
rows = [json.loads(x) for x in Path(sys.argv[1]).read_text().splitlines()]
rows.sort(key=lambda x: x['spare'] != 'none')
t, n = rows[-int(sys.argv[2]):], int(sys.argv[3])
for k in range(n):
    Path('%s_%d.jsonl' % (sys.argv[4], k)).write_text('\n'.join(json.dumps(x, sort_keys=True) for x in t[k::n]) + '\n', newline='\n')
print(len(t))
