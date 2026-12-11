#!/usr/bin/env python3
"""CL660 pre-send review tool: compare every excerpt line in section 6 of the packet with the named source file.
Read-only. Opens only the files named in the packet (one by one). Prints observed vs expected for each line.
usage: python check_excerpts_cl660.py <packet.md>"""
import hashlib, re, sys
from pathlib import Path
T5 = Path(r"D:\Codex\2026-10-23\task-5")
UT = T5 / "cl649_three_model_tech_survey" / "repos" / "UniTraj" / "unitraj"
packet = Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
start = next(i for i, l in enumerate(packet) if l.startswith("## 6 "))
TAG = re.compile(r"\[C\d\d\]")
cache = {}
def lines_of(p):
    if p not in cache:
        cache[p] = p.read_text(encoding="utf-8", errors="replace").splitlines()
    return cache[p]
src = None; n_ok = n_bad = n_trunc = n_sha_ok = n_sha_bad = 0
for l in packet[start:]:
    m = re.match(r"source `T5/(.+?)` sha256 ([0-9a-f]{16})", l)
    if m:
        src = T5 / m.group(1)
        obs = hashlib.sha256(src.read_bytes()).hexdigest()[:16]
        ok = obs == m.group(2)
        n_sha_ok += ok; n_sha_bad += (not ok)
        print(f"SHA {'MATCH' if ok else 'DIFF '} {m.group(1)} expected {m.group(2)} observed {obs}")
        continue
    if l.startswith("**F17"):
        src = None
    m = re.match(r"- L(\d+) \| (.*)", l)
    m17 = re.match(r"- (models/mtr/\S+) L(\d+) \| (.*)", l)
    if m and src is not None:
        path, num, txt, cap = src, int(m.group(1)), TAG.sub("", m.group(2)), 900
    elif m17:
        path, num, txt, cap = UT / m17.group(1), int(m17.group(2)), m17.group(3), 160
    else:
        continue
    exp = lines_of(path)[num - 1].strip()
    trunc = len(exp) > cap
    ok = txt == exp[:cap]
    n_ok += ok; n_bad += (not ok); n_trunc += trunc
    flag = "MATCH" if ok else "DIFF "
    print(f"LINE {flag}{' TRUNCATED' if trunc else ''} {path.relative_to(T5)}:{num}")
    if not ok:
        print(f"  expected: {exp[:cap]!r}\n  observed: {txt!r}")
print(f"SUMMARY sha_match={n_sha_ok} sha_diff={n_sha_bad} lines_match={n_ok} lines_diff={n_bad} truncated={n_trunc}")
