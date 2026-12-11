#!/usr/bin/env python3
"""CL802: check every packet/source line quoted in PRE_SEND_REVIEW_CL802.md against the cited line, and the verdict line.
Forms checked: packet:N "q"; src:PATH:N "q"; a bare ' :N "q"' continues the previous src PATH.
usage: python -I -B check_review_quotes_cl802.py [review_path]"""
import hashlib, re, sys
from pathlib import Path

sys.stdout.reconfigure(errors="backslashreplace")
T5 = Path("D:/Codex/2026-10-23/task-5")
HERE = T5 / "cl802_permutation_control_consultation"
REVIEW = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "PRE_SEND_REVIEW_CL802.md"
PACKET = HERE / "PACKET_CL802_r4.md"
Q = r'"((?:[^"\\]|\\.)*)"'
# r2 (supersedes check_review_quotes_cl802.py): run1 skipped continuations written after a full-width colon
# ('共用：:70', '：:134'); the lookbehind now also accepts '：'. Nothing else changed.
TOKEN = re.compile(r'packet:(\d+) ' + Q + r'|src:(\S+?\.(?:py|md|txt|json)):(\d+) ' + Q + r'|(?:(?<=\s)|(?<=：)|^):(\d+) ' + Q)
# references written without a quote: (path relative to T5, line, substring that must be on it)
EXTRA = [("cl788_wayformer_ledger_stage_b/code/prechecks_r2.py", 100, "max_probability")]
results = []


def check(name, observed, expected):
    ok = observed == expected
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {name}\n  observed={observed!r}\n  expected={expected!r}")


def line_of(path, n):
    rows = path.read_text(encoding="utf-8").splitlines()
    return rows[n - 1] if 0 < n <= len(rows) else None


text = REVIEW.read_text(encoding="utf-8")
print(f"review {REVIEW.name} sha256 {hashlib.sha256(REVIEW.read_bytes()).hexdigest()}")
last_src = None
for m in TOKEN.finditer(text):
    if m.group(1):
        path, n, quote = PACKET, int(m.group(1)), m.group(2)
        label = f"packet:{n}"
    elif m.group(3):
        last_src = T5 / m.group(3)
        path, n, quote = last_src, int(m.group(4)), m.group(5)
        label = f"src:{m.group(3)}:{n}"
    else:
        path, n, quote = last_src, int(m.group(6)), m.group(7)
        label = f"(cont) {last_src.relative_to(T5).as_posix()}:{n}"
    quote = quote.replace('\\"', '"')
    line = line_of(path, n)
    check(f"{label} contains quote", quote in (line or ""), True)
    if quote not in (line or ""):
        print(f"  cited line: {line!r}\n  quote: {quote!r}")
for rel, n, sub in EXTRA:
    check(f"extra {rel}:{n} contains {sub!r}", sub in (line_of(T5 / rel, n) or ""), True)
verdicts = [l.strip() for l in text.splitlines() if l.strip().startswith("VERDICT:")]
check("verdict lines (same rule as send_packet_cl802.py:20-21)", verdicts, ["VERDICT: CLEAN"])
print(f"TALLY {sum(results)} pass / {len(results)} items")
