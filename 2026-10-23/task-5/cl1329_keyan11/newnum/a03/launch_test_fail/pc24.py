"""Stand-in for the operator kit, used to test launch_a03_01.py. Checks the digests it is given. Sends nothing."""
import hashlib, sys
from pathlib import Path
H = Path(__file__).resolve().parent
op, rel, pin, *extra = sys.argv[1:]
with (H / 'calls.txt').open('a', encoding='utf-8') as f:
    f.write('pc24 %s %s extra=%s\n' % (op, rel, [e[:20] for e in extra]))
assert hashlib.sha256((H / rel).read_bytes()).hexdigest() == pin
if op == 'bind':
    assert hashlib.sha256((H / extra[0]).read_bytes()).hexdigest() == extra[1]
if op == 'issue':
    assert extra == ['ab' * 32]
if (H / 'fail.txt').exists() and (H / 'fail.txt').read_text().strip() == 'pc24 ' + op:
    raise SystemExit('stand-in failure')
