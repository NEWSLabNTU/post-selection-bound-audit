"""Make the 07 launcher as a copy of the 06 launcher with the seed changed, and print every changed line.

The 06 launcher's digest is read from claim C03 of the walk, not typed. The only edit is the text 20261006 -> 20261007
(the PYTHONPATH target dense06_np1264 does not contain that text and stays the same, as property 2 requires).
Usage: python -B make_launch07.py <T5 root> <output path>   (refuses to overwrite)
"""
import hashlib
import re
import sys
from pathlib import Path

t5 = Path(sys.argv[1])
dest = Path(sys.argv[2])
walk = (t5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/WALK_DENSE07_CONCURRENCY_133_20261207.md').read_text(encoding='utf-8')
m = re.search(r'^C03 \| sha \| (\S+) \| ([0-9a-f]{64})$', walk, re.M)
src = t5 / m.group(1).replace('T5\\', '').replace('\\', '/')
raw = src.read_bytes()
observed = hashlib.sha256(raw).hexdigest()
print(f'06 launcher {src}: sha256 observed {observed} expected {m.group(2)}')
assert observed == m.group(2)
text = raw.decode('utf-8').replace('\r\n', '\n')
new = text.replace('20261006', '20261007')
old_lines, new_lines = text.split('\n'), new.split('\n')
assert len(old_lines) == len(new_lines)
changed = [(i + 1, a, b) for i, (a, b) in enumerate(zip(old_lines, new_lines)) if a != b]
for n, a, b in changed:
    print(f'line {n}:\n  - {a}\n  + {b}')
print(f'changed lines {len(changed)}; occurrences replaced {text.count("20261006")}; '
      f'remaining 20261006 in new {new.count("20261006")}')
with dest.open('xb') as f:
    f.write(new.encode('utf-8'))
print(f'wrote {dest} sha256 {hashlib.sha256(new.encode("utf-8")).hexdigest()}')
