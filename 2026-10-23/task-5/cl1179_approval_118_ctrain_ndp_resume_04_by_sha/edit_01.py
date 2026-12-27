"""CL1179 approval: claim C03 used a bar inside its regex, which the gate cannot parse (record lines 23-26 do say 32, 31, 32, 31, none over the cap); two loose wordings corrected."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1]); t = p.read_text(encoding='utf-8')
pairs = [
    ('regex ^SEARCH NDPNet_(agent_en|de)coder.py:\\d+ calls 198 calls over the cap 0 most points within reach 3[12] cap 300$ | exactly 4',
     'regex ^SEARCH NDPNet_[a-z_]+.py:\\d+ calls 198 calls over the cap 0 most points within reach 3[12] cap 300$ | exactly 4'),
    ('你已经数了，后四处最多 32 个，不用再做 [C03]', '你已经数了，除地图那一处，另外四处最多 32 个，不用再做 [C03]'),
    ('裁定 CL1176 和你的停报是同一刻写的，结论相同 [C02]', '裁定 CL1176 是我看到你的停报之前写的，结论相同 [C02]'),
]
for a, b in pairs:
    n = t.count(a); print('found', n, 'expected 1')
    if n != 1: sys.exit(1)
    t = t.replace(a, b)
p.write_bytes(t.encode('utf-8')); print(hashlib.sha256(p.read_bytes()).hexdigest())
