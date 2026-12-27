"""My copy of the made-up data: its parts.json names the folder it lies in now. Usage: repath.py <parts.json> <new base>"""
import json, sys
from pathlib import Path
p, new = Path(sys.argv[1]), sys.argv[2].replace('/', '\\')
t = p.read_text('utf-8')
old = json.loads(t)['inputs']['input']['path'].split('\\varied_ppp\\')[0]
q = lambda s: json.dumps(s)[1:-1]
n = t.count(q(old))
p.write_text(t.replace(q(old), q(new)), 'utf-8')
print(n, 'places,', old, '->', new)
