"""Print v6 sha claim lines for files given relative to T5, numbered from START.
usage: python -B claim_sha_lines.py START REL [REL ...]"""
import hashlib
import sys
from pathlib import Path

T5 = Path(__file__).resolve().parents[2]
start = int(sys.argv[1])
for i, rel in enumerate(sys.argv[2:]):
    print(f'C{start + i:02d} | sha | {rel} | {hashlib.sha256((T5 / rel).read_bytes()).hexdigest()}')
