#!/usr/bin/env python3
"""CL665 writer's own check: every reference of the form "F12 L41", "F07 L9-12, L14" or "(L27-28)" after a block id in the
body must point at lines that are present in section 8 of the packet. Prints each reference with observed/expected and,
with --show, the referenced excerpt text, so that each rendering can be read against its source lines.
usage: check_body_refs_cl665.py <packet.md> [--show]"""
import re, sys
text = open(sys.argv[1], encoding="utf-8").read().split("\n")
show = "--show" in sys.argv
start = next(i for i, l in enumerate(text) if l.startswith("## 8 "))
have = {}
cur = None
for l in text[start:]:
    m = re.match(r"\*\*(F\d\d) ", l)
    if m:
        cur = m.group(1); have[cur] = {}
    if l.startswith("**M"):
        cur = None
    m = re.match(r"- L(\d+) \| (.*)$", l)
    if m and cur:
        have[cur][int(m.group(1))] = m.group(2)
REF = re.compile(r"\b(F\d\d)((?:\s+L\d+(?:-\d+)?(?:,\s*(?=L\d))?)+)")
n_ref = n_bad = 0
for i, l in enumerate(text[:start], 1):
    # a block id may be set once and followed by bare "(L4)" items, as in the F34 bullet
    last = None
    for m in re.finditer(r"\b(F\d\d)\b|\bL(\d+)(?:-(\d+))?", l):
        if m.group(1):
            last = m.group(1); continue
        if last is None:
            n_bad += 1; print(f"BAD  body line {i}: line reference without a block id: {m.group(0)}"); continue
        a = int(m.group(2)); b = int(m.group(3) or a)
        blanks_ok = [k for k in range(a, b + 1) if k in have.get(last, {})]
        n_ref += 1
        ok = last in have and a in have[last] and b in have[last]
        n_bad += (not ok)
        print(f"{'OK  ' if ok else 'BAD '} body line {i}: {last} L{a}-{b} observed_present={len(blanks_ok)} expected_endpoints_present=True")
        if show:
            for k in blanks_ok:
                print(f"       L{k} | {have[last][k][:400]}")
print(f"SUMMARY blocks={len(have)} references={n_ref} bad={n_bad}")
