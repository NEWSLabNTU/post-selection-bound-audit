#!/usr/bin/env python3
"""Reviewer tool: compare a new candidate task root with the last reviewed one, at the root, not at a subfolder.

Why (2026-12-01 13:49, CL842): revision 09 r1's candidate root held amendment04/ and amendment04_authority/ (two
T8 authority files the release member table lists). My CL822 dispatch named only the inner folder
amendment04_revision10_candidate\\amendment04\\ as the new candidate; revisions 10 and 11 were built without the
authority folder; nobody compared the two roots, and the executor stopped when the snapshot generator found 14 of
16 members. One root-level listing would have shown it before CL822 was sent.

Lists every file under <old root>/<each top folder of old root> whose relative path is missing, or whose digest
differs, under <new root>. Files at the top of either root (reports, diffs, receipts) are ignored: they are
delivery records, not candidate members.

usage: python3 candidate_root_parity.py <old candidate root> <new candidate root>
exit 1 if any file is missing in the new root; digest differences are listed for the reviewer to account for.
"""
import hashlib
import sys
from pathlib import Path


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


old, new = Path(sys.argv[1]), Path(sys.argv[2])
missing = changed = 0
for top in sorted(d for d in old.iterdir() if d.is_dir()):
    for f in sorted(p for p in top.rglob('*') if p.is_file() and '__pycache__' not in p.parts):
        rel = f.relative_to(old)
        g = new / rel
        if not g.is_file():
            missing += 1
            print(f'MISSING {rel}')
        elif digest(f) != digest(g):
            changed += 1
            print(f'CHANGED {rel}')
print(f'SUMMARY missing={missing} changed={changed}')
raise SystemExit(1 if missing else 0)
