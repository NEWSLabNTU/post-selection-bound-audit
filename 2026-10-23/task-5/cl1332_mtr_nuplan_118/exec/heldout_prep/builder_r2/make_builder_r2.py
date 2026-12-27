"""Derive build_inputs_split_r2.py from the rehearsed builder a31b3664 by exact text replacement: each window row also carries `all_equal`,
the field the ledger program reads, true only when the member check passed.  Nothing else changes.  usage: make_builder_r2.py"""
import hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parents[3] / 'cl829_mtr_formal_training_entry/exec/mtr_heldout_prep_20261212/tools/build_inputs_split.py'
WANT = 'a31b3664a37c'
data = SRC.read_bytes()
assert hashlib.sha256(data).hexdigest().startswith(WANT), 'source differs'
text = data.decode('utf-8')
EDITS = [("        want, npz = write_window(Path(out) / 'windows' / wid, arrays, meta)\n",
          "        want, npz = write_window(Path(out) / 'windows' / wid, arrays, meta)\n        same = same_members(slots, cands, ref)\n"),
         ("members_equal_reference=same_members(slots, cands, ref), ", "members_equal_reference=same, all_equal=same, ")]
for old, new in EDITS:
    assert text.count(old) == 1, old
    text = text.replace(old, new)
out = HERE / 'build_inputs_split_r2.py'
out.write_bytes(text.encode('utf-8'))
print('SOURCE', hashlib.sha256(data).hexdigest())
print('OUT', hashlib.sha256(out.read_bytes()).hexdigest())
