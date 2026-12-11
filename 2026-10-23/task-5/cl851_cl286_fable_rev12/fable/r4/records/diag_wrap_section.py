"""Diagnostic only: print raw numbered-line values in the appendix between the wrap_cl168 header and the
next '## ' header, split at the config header. Usage: python -I diag_wrap_section.py <appendix>"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
lines = open(sys.argv[1], encoding="utf-8").read().splitlines()
heads = [(i, l) for i, l in enumerate(lines) if l.startswith("## ")]
for (i, h), nxt in zip(heads, heads[1:] + [(len(lines), "")]):
    nums = [int(m.group(1)) for l in lines[i:nxt[0]] for m in [re.match(r"^\s*(\d+)  ", l)] if m]
    gaps = [(a, b) for a, b in zip(nums, nums[1:]) if b != a + 1]
    print(f"SECTION line {i + 1}: {h[:60]!r} numbered {len(nums)} first {nums[:1]} last {nums[-1:]} gaps {gaps[:12]}")
