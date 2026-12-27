"""Array names in the made-up seed records."""
import json, sys
from pathlib import Path
for f in ('s06', 's07_refused'):
    for arm in ('F_product', 'F_statistics', 'C_product'):
        p = Path(sys.argv[1]) / f / arm
        if p.exists():
            h = json.loads(p.read_bytes().partition(b'\n')[0])
            print(f, arm, h['arrays'], sorted(h))
