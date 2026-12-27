"""The hand-over keeps only the kind of the error that stopped C, so the scenario without C looks at that; a finish() that fails names the digest.
Usage: edit22.py <folder with code/ and rehearsal/>"""
import os, sys
from pathlib import Path
p = Path(sys.argv[1]) / 'rehearsal/run41.py'
t = p.read_text('utf-8')
a = "    if name in ('person', 'no_C'):\n        check('the damaged shard was refused by its digest', b'\"file_digest\"' in texts, True)\n"
b = ("    if name in ('person', 'no_C'):                      # a shard that passed the digest and broke the arithmetic would give another kind\n"
     "        check('the damaged shard was refused by its digest', b'\"file_digest\"' in texts if name == 'person' else handed[0]['handed']['failure'], True if name == 'person' else 'Refused')\n")
assert t.count(a) == 1
q = p.with_suffix('.new')
q.write_text(t.replace(a, b), 'utf-8', newline='\n')
os.replace(q, p)
print('ok')
