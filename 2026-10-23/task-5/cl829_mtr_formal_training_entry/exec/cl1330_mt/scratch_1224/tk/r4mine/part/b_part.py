"""Only the rows both sides have. Usage: b_part.py <two plan> <base out> <two out> <new plan>"""
import json, sys
from pathlib import Path
ids = lambda p: {json.loads(x)['id'] for x in Path(p).read_text().splitlines()}
b, t = ids(sys.argv[2]), ids(sys.argv[3])
rows = [x for x in Path(sys.argv[1]).read_text().splitlines() if (lambda s: s['id'] in t and s['of'] in b)(json.loads(x))]
Path(sys.argv[4]).write_text('\n'.join(rows) + '\n', newline='\n')
print(len(rows))
