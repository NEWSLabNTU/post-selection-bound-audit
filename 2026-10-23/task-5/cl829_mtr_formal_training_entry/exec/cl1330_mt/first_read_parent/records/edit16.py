"""lasting: the same line given again repeats the joint step alone, in a new folder. Usage: edit16.py <folder with rehearsal/>"""
import os, sys
from pathlib import Path
p = Path(sys.argv[1]) / 'rehearsal/run41.py'
t = p.read_text('utf-8')
a = "[True, 1])\n        return\n"
assert t.count(a) == 1
t = t.replace(a, "[True, 1])\n        was = tree(root)\n        again, said, _ = call(release, sha, 'all')\n        now = tree(root)\n"
              "        check('the same line once more: the joint step alone, in a new folder, nothing old changed',\n"
              "              (again, [x['step'] for x in said if x['state'] == 'started'], sorted(p.name for p in (root / 'joint').iterdir()), {k: now.get(k) for k in was} == was, len(note.read_text().splitlines())),\n"
              "              (1, ['joint'], ['a01', 'a02'], True, 6))\n        return\n")
q = p.with_suffix('.new')
q.write_text(t, 'utf-8', newline='\n')
os.replace(q, p)
print('ok')
