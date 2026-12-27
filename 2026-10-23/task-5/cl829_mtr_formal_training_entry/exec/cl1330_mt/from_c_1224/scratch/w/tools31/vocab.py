"""Names used in each record of all made-up seeds, longest text, and which seeds lack a name."""
import json, sys
from collections import defaultdict
from pathlib import Path
W = Path(sys.argv[1])
voc, longest = defaultdict(lambda: defaultdict(set)), defaultdict(int)
def walk(x, arm, f):
    if isinstance(x, dict):
        for k, v in x.items():
            voc[arm][k].add(f); walk(v, arm, f)
    elif isinstance(x, list):
        for v in x: walk(v, arm, f)
    elif isinstance(x, str):
        longest[arm] = max(longest[arm], len(x))
folders = [p for p in sorted(W.iterdir()) if (p / 'receipts.json').exists()]
for f in folders:
    for p in f.iterdir():
        arm = p.name.removesuffix('_2')
        if arm in ('F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile'):
            try: h = json.loads(p.read_bytes().partition(b'\n')[0])
            except Exception as e: print('unreadable', p.parent.name, p.name, type(e).__name__); continue
            walk(h, arm, f.name)
for arm, d in voc.items():
    print('#', arm, len(d), 'names, longest text', longest[arm])
    print('   ', ' '.join(sorted(k for k in d if not (arm in ('F_profile', 'C_profile') and k.split('_')[0] in ('mean64', 'top1', 'CV')))))
