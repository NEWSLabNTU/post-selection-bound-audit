#!/usr/bin/env python3
"""Print the path and digest to hand over for a gated file. The only source of digests I give the user.

Why (2026-12-01 12:43): commit_gate fills {{NOW}} in place, so the file's bytes change at the gate. Twice I handed
over the digest of my local draft (before the fill); the executor computed the filled file's digest and stopped.
This reads the newest PASS receipt beside the file, takes its "draft sha256 after fill" line, recomputes the file
on disk, and prints the pair only if all three agree.

usage: python3 handover_digest.py <T5 root> <relative path of the gated file> [...]
"""
import hashlib
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
bad = 0
for rel in sys.argv[2:]:
    f = root / rel
    receipts = sorted(f.parent.glob(f'CLAIMS_{f.stem}*.txt'), key=lambda p: p.stat().st_mtime)
    receipts = [r for r in receipts if 'REFUSED' not in r.name]
    if not receipts:
        print(f'REFUSE no receipt for {rel}'); bad += 1; continue
    text = receipts[-1].read_text(encoding='utf-8', errors='replace')
    m = re.search(r'draft sha256 after fill: ([0-9a-f]{64})', text)
    passed = text.rstrip().splitlines()[-2:] and 'RESULT: PASS' in text
    disk = hashlib.sha256(f.read_bytes()).hexdigest()
    if not (m and passed and m.group(1) == disk):
        print(f'REFUSE {rel}: receipt {receipts[-1].name} pass={bool(passed)} receipt={m and m.group(1)} disk={disk}'); bad += 1; continue
    print('D:\\Codex\\2026-10-23\\task-5\\' + rel.replace('/', '\\'))
    print(disk)
    print(f'# receipt {receipts[-1].name}: RESULT: PASS, digest after fill equals file on disk')
raise SystemExit(1 if bad else 0)
