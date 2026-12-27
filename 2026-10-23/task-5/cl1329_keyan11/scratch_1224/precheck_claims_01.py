"""Own tool (research 11, 2026-12-24): read-only pre-check of the `line` and `sha` claims of a draft, the way
commit_gate.py r3 reads them (fields split on unescaped |, contains text taken literally, line n = n-th line of
the file read as UTF-8, sha = SHA-256 of the file's bytes).  Writes nothing; prints one row per failing claim and
a total.  Not a gate and no receipt: the real gate runs after the drafts are final.
Usage: python precheck_claims_01.py T5 FILE [FILE ...]
"""
import hashlib
import re
import sys
from pathlib import Path

T5 = Path(sys.argv[1])

def fields(line):
    return [x.replace("\\|", "|").strip() for x in re.split(r"(?<!\\)\|", line)]

def local(p):
    p = p.replace("\\", "/")
    p = re.sub(r"^D:/Codex/2026-10-23/task-5/", "", p)
    p = re.sub(r"^T5/", "", p)
    return T5 / p

for name in sys.argv[2:]:
    text = Path(name).read_text(encoding="utf-8")
    start = text.rindex("```claims\n") + len("```claims\n")
    block = text[start:text.index("```", start)]
    bad = n = 0
    for c in [l for l in block.split("\n") if l.strip()]:
        parts = fields(c)
        kind = parts[1] if len(parts) > 1 else ""
        if kind not in ("line", "sha"):
            continue
        n += 1
        try:
            p = local(parts[2])
            if kind == "sha":
                ok = hashlib.sha256(p.read_bytes()).hexdigest() == parts[3]
                why = "" if ok else "sha differs"
            else:
                want = re.match(r'contains\s+"(.*)"$', parts[4]).group(1)
                got = p.read_text(encoding="utf-8", errors="replace").splitlines()[int(parts[3]) - 1]
                ok = want in got
                why = "" if ok else "line %s: %r" % (parts[3], got.strip()[:150])
        except Exception as e:
            ok, why = False, "%s: %s" % (type(e).__name__, e)
        if not ok:
            bad += 1
            print("FAIL", Path(name).name, parts[0], why)
    print("TOTAL", Path(name).name, "checked", n, "failing", bad)
