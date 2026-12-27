"""delete_copy.py by main() with its own standard output. child.py <world> [odd]; odd: while the first entry goes, somebody writes a file with half a surrogate pair in its name beside the entries."""
import importlib.util
import json
import sys
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
W = HERE / sys.argv[1]
SCRIPT = HERE.parent / 'delete_copy.py'
led = json.loads((W / 'ledger.json').read_text('utf-8'))
spec = importlib.util.spec_from_file_location('delete_copy_child', SCRIPT)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.BASE, m.KEPT, m.KEPT_SHA, m.RECEIPT = str(W / 'scratch'), str(W / 'kept'), led['kept_sha'], str(W / 'RECEIPT.jsonl')
m.ENTRIES = [tuple(x) for x in led['entries']]
if 'odd' in sys.argv:
    f, done = m.remove, []

    def remove(*a):
        if not done:
            done.append(1)
            open(str(W / 'scratch' / 'half_\ud83d.txt'), 'xb').close()
        return f(*a)
    m.remove = remove
sys.exit(m.main(['delete', sha256(SCRIPT.read_bytes()).hexdigest(), str(W / 'word.txt')]))
