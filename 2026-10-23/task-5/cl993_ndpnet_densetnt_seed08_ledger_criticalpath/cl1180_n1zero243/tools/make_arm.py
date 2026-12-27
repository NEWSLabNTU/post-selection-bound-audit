"""Puts the digest of the program list on 243 (SUMS, bundle 03) into the two arm scripts. New files only."""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; s = hashlib.sha256((H / 'outputs/SUMS_03').read_bytes()).hexdigest()
for a, b in (('arm243_n1_01.body.sh', 'arm243_n1_01.sh'), ('arm243_n2_PREPARED_ONLY.body.sh', 'arm243_n2_PREPARED_ONLY.sh')):
    t = (H / 'scripts' / a).read_bytes().decode(); assert t.count('@@SUMS@@') == 1 and '\r' not in t; n = t.replace('@@SUMS@@', s); (H / 'scripts' / b).open('xb').write(n.encode()); print(hashlib.sha256(n.encode()).hexdigest(), b)
print('SUMS', s)
