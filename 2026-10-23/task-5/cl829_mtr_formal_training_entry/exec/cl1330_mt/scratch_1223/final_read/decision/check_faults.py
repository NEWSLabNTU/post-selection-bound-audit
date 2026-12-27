"""After run_one.py with faults. Usage: check_faults.py <old seed folder> <folder> <what is expected in unrecorded, comma separated> [recorded name]
The other records have the same bytes, nothing is unfinished, the acceptance gives the same code and one HELD line more."""
import json

from setup_test import *

old, new, words = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3].split(',')
kept = sys.argv[4] if len(sys.argv) > 4 else None
J = lambda p: json.loads(p.read_bytes())
a, b = J(old / 'receipts.json'), J(new / 'receipts.json')
d.check('named and nothing else', b['handed']['unrecorded'], dict(w.split('=') for w in words))
d.check('nothing waits, nothing is held', (b['unfinished'], b['held']), ([], False))
d.check('every other record: the same bytes', [x for x in a['handed']['receipts'] if (old / x).read_bytes() != (new / x).read_bytes()], [])
d.check('every other receipt: the same', {k: v for k, v in b['handed']['receipts'].items() if not k.startswith('F_decision')}, a['handed']['receipts'])
d.check('stored under', staged.kept(b['handed']['receipts'], 'F_decision'), kept)
for x in set(p.name for p in new.iterdir()) - set(b['handed']['receipts']) - {'receipts.json'}:       # what the real store renames to <name>.unsealed
    (new / x).rename(new / (x + '.unsealed'))
r, s = check_records40.verdict(old), check_records40.verdict(new)
print('       names no record has:', s[4][:1])
clean = lambda v: [x for x in v[4] if 'no records' not in x and 'F_decision: not stored' not in x]
d.check('acceptance: code, reasons, state of C, held lines', (s[:4], clean(s), sum('F_decision: not stored' in x for x in s[4])), (r[:4], clean(r), int(kept is None)))
sys.exit(d.done())
