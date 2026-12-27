"""Texts kept in release41 against their sources, byte for byte."""
import hashlib, re, sys
from pathlib import Path
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
sys.path.insert(0, str(Q / 'code'))
import release41 as r
D = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md')
R = Path('D:/Codex/2026-10-23/task-5/cl1177_nine_excluded_windows_closed_and_mtr_read_release_text/RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md')
b = D.read_bytes()
print('delivery', hashlib.sha256(b).hexdigest())
t = b.decode('utf-8-sig').splitlines()
at = [i for i, x in enumerate(t) if '放行件里请加五条' in x]
print('headline at', [i + 1 for i in at])
five = [x for x in t[at[0] + 1:at[0] + 12] if re.match(r'\d\. ', x)]
print('five lines', len(five), 'kept', len(r.CONDITIONS), 'equal', five == r.CONDITIONS)
b = R.read_bytes()
print('ruling', hashlib.sha256(b).hexdigest())
line = b.decode('utf-8-sig').splitlines()[30]
print('line 31 starts', repr(line[:12]), 'equal', line == '> ' + r.ORDER_CONTROL)
print(r.DISCLOSURES)
