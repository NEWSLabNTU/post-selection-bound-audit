"""Research 11, CL1329. Print SHA-256, size and T5-relative path for every path listed in a
text file (one T5-relative path per line, # comments allowed). Reads bytes only.
Usage: python -B sha_list.py <T5 root> <list file>
"""
import hashlib, sys
from pathlib import Path

root = Path(sys.argv[1])
missing = 0
for line in Path(sys.argv[2]).read_text(encoding='utf-8').splitlines():
    rel = line.strip()
    if not rel or rel.startswith('#'):
        continue
    p = root / rel
    if not p.is_file():
        print('MISSING', rel)
        missing += 1
        continue
    b = p.read_bytes()
    print(hashlib.sha256(b).hexdigest(), len(b), 'T5\\' + rel.replace('/', '\\'))
sys.exit(1 if missing else 0)
