"""Supplement 04: check the dispatch against the digest given with it, list its folder, print it.  Read-only.

usage: verify_prompt.py PATH SHA256       compares one item: the dispatch's digest.
"""
import hashlib
import pathlib
import sys

P = pathlib.Path(sys.argv[1])
got = hashlib.sha256(P.read_bytes()).hexdigest()
print('SAME' if got == sys.argv[2] else 'DIFFERENT', got)
if got != sys.argv[2]:
    sys.exit(1)
for f in sorted(P.parent.iterdir()):
    print('  ', f.name, hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else '(dir)')
print('================ dispatch')
print(P.read_text(encoding='utf-8'))
