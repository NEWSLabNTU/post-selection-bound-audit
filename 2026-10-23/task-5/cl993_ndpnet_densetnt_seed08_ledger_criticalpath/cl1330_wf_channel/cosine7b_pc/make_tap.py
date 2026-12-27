"""Build a separate, single-change PC copy, never edit the v2 entry."""
from pathlib import Path
from hashlib import sha256
import difflib
import sys

here = Path(__file__).resolve().parent
raw = (here.parent / 'transfer7b_pc/transfer7b_r3.py').read_bytes()
assert sha256(raw).hexdigest() == '3df4dbe17292d1779ce6f600757499533a2e831b96e01ac4fb6299289c15327e'
mark = b'    def finish(self, bindings):'
assert raw.count(mark) == 1
tap = b'''        # Private same-pass references only. No added scoring or output.
        self.v2_rows = (meta, mask, windows, losses, gain, h, missing)

'''
out = raw.replace(mark, tap+mark)
diff = ''.join(difflib.unified_diff(raw.decode().splitlines(True), out.decode().splitlines(True),
                                    'transfer7b_r3.py', 'transfer_tap.py')).encode()
for name, data in [('transfer_tap.py',out), ('tap.diff',diff)]:
    if sys.argv[1:] == ['--create']:
        with (here/name).open('xb') as f:
            f.write(data)
    if (here/name).read_bytes()!=data:
        raise ValueError(name)
    print(name, sha256(data).hexdigest())
