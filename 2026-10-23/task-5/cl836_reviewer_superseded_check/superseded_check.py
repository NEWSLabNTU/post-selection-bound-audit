#!/usr/bin/env python3
"""Reviewer tool: refuse a dispatch that binds a file a newer sibling has superseded.

Why (2026-12-01 12:54): CL835 bound CANDIDATE.diff (written 02:23 UTC, before the executor fixed its fixture)
while CANDIDATE_S1.diff and CANDIDATE_F3.diff (04:33 UTC) sat in the same folder and the executor's own F3 report
bound CANDIDATE_F3.diff. I had hashed the file correctly; I had picked it from my own earlier record, not from the
folder or from the delivery's claims. The reviewing Codex session stopped at step 0. The commit gate checks that a
cited digest matches the cited file; it cannot see that the cited file is the wrong one.

A sibling is a file in the same folder with the same extension whose stem starts with the bound file's stem
(CANDIDATE.diff -> CANDIDATE_F3.diff; REPORT_X.md -> REPORT_X_r2.md), not starting with CLAIMS_. A sibling with a
newer modification time refuses, unless the draft carries a line "SUPERSEDED-OK <bound file name> <reason>".

usage: python3 superseded_check.py --t5 <T5 root> <draft.md> [...]
"""
import argparse
import re
from pathlib import Path

CLAIM = re.compile(r'^(C\d+)\s*\|\s*(?:sha|exec)\s*\|\s*(\S[^|]*?)\s*\|\s*([0-9a-f]{64})\s*$')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--t5', required=True)
    ap.add_argument('files', nargs='+')
    a = ap.parse_args()
    t5 = Path(a.t5)
    bad = checked = 0
    for f in a.files:
        text = Path(f).read_text(encoding='utf-8')
        ok = set(re.findall(r'^SUPERSEDED-OK (\S+)', text, re.M))
        for line in text.splitlines():
            m = CLAIM.match(line.strip())
            if not m:
                continue
            cid, rel = m.group(1), m.group(2)
            rel = rel[3:] if rel.startswith('T5\\') else rel
            p = t5 / rel.replace('\\', '/')
            if not p.is_file():
                print(f'REFUSE {cid} bound file missing: {rel}')
                bad += 1
                continue
            checked += 1
            newer = [s for s in p.parent.iterdir()
                     if s.is_file() and s != p and s.suffix == p.suffix and not s.name.startswith('CLAIMS_')
                     and s.stem.startswith(p.stem) and s.stat().st_mtime > p.stat().st_mtime]
            if newer and p.name not in ok:
                bad += 1
                print(f'REFUSE {cid} {p.name} has newer siblings: ' + ', '.join(sorted(s.name for s in newer)))
    print(f'SUMMARY bound={checked} refusals={bad}')
    raise SystemExit(1 if bad else 0)


if __name__ == '__main__':
    main()
