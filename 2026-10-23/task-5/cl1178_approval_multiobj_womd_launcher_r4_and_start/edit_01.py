"""CL1178 approval: two annotation refusals of the gate.  env.sh has no copy on the PC, so its full digest stays in the bound output line; one missing tag."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1]); t = p.read_text(encoding='utf-8')
pairs = [
    ('| `a5f698b3da720bc8fca7e2fa6fe30019059bb1843de807a2eb4d0faa5a239425` [C16] |',
     '| `a5f698b3…`，全文在 `s06\\records\\AB_RUN.txt` 第 63 行 [C16] |'),
    ('上表在 241 的每个文件求一次摘要，和表里相同。', '上表在 241 的每个文件求一次摘要，和表里相同 [N01]。'),
]
for a, b in pairs:
    n = t.count(a); print('found', n, 'expected 1')
    if n != 1: sys.exit(1)
    t = t.replace(a, b)
p.write_bytes(t.encode('utf-8')); print(hashlib.sha256(p.read_bytes()).hexdigest())
