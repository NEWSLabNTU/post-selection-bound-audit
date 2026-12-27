"""Exact static package inventory, independent of the live training files."""
from pathlib import Path
import hashlib,re

def verify(root,expected):
    raw=(root/'FILES.tsv').read_bytes()
    if hashlib.sha256(raw).hexdigest()!=expected:raise ValueError('source')
    seen={'FILES.tsv'}
    for line in raw.decode('ascii').splitlines():
        h,n=line.split('\t')
        p=root/n
        if n in seen or not re.fullmatch(r'(?:cl131/)?[A-Za-z_0-9]+[.](py|tsv)',n):raise ValueError('inventory')
        if p.resolve(strict=True)!=p or hashlib.sha256(p.read_bytes()).hexdigest()!=h:raise ValueError('member')
        seen.add(n)
    actual={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    if actual!=seen:raise ValueError('inventory')
