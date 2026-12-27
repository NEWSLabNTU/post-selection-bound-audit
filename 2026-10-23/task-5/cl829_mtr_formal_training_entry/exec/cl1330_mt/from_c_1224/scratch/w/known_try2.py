import json, sys
from pathlib import Path
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
sys.path[:0] = [str(Q/'rehearsal'), str(Q/'code')]
import dress42
base = Path(sys.argv[1])
g = dress42.Generated(base/'set', n=60)
e = g.entries()
import ledger41
Real = ledger41.Files
g.get = lambda p, pin: Real().get(p, pin) if "labels" in Path(p).parts else dress42.generated41.Generated.get(g, p, pin)
ledger41.Files = lambda: g            # the made-up windows are not on the disk
known = Q/'dress'/sys.argv[3]
Path(sys.argv[2]).write_text(json.dumps(dict(inputs=e['inputs'], counts=e['counts'], labels=json.loads((base/'set/converted.json').read_bytes()))))
sys.argv = [str(known), str(Q/'code'), sys.argv[2]]
exec(compile(known.read_text('utf-8'), str(known), 'exec'), dict(__name__='__main__'))
