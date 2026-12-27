"""CL1034: check the source register of the Wayformer WOMD module v0.4 draft against the files on the PC.

usage: python -B check_sources.py MODULE.md T5_ROOT OUT.txt
For every register row (code, relative path, SHA-256): recompute the digest; then list the .md files of the same folder
that were written later than the source (names only), so that a newer governing text is seen. Reads no file content
other than hashing. Refuses to overwrite OUT.txt.
"""
import hashlib
import re
import sys
import time
from pathlib import Path

module, root, out_path = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
rows = re.findall(r"^\| (\w+) \| `([^`]+)` \| `([0-9a-f]{64})` \|$", module.read_text(encoding="utf-8"), flags=re.M)
out = ["MODULE %s sha256 %s" % (module.name, hashlib.sha256(module.read_bytes()).hexdigest()), "ROWS %d" % len(rows)]
bad = 0
for code, rel, want in rows:
    p = root / rel
    if not p.is_file():
        out.append("%-5s MISSING %s" % (code, rel)); bad += 1; continue
    got = hashlib.sha256(p.read_bytes()).hexdigest()
    state = "SAME" if got == want else "DIFFERENT observed %s expected %s" % (got, want)
    bad += got != want
    out.append("%-5s %s %s" % (code, state, rel))
    later = sorted((q for q in p.parent.glob("*.md") if q != p and q.stat().st_mtime > p.stat().st_mtime), key=lambda q: q.stat().st_mtime)
    for q in later[:12]:
        out.append("      later in folder: %s  %s" % (time.strftime("%Y-%m-%d %H:%M", time.localtime(q.stat().st_mtime)), q.name))
    if len(later) > 12:
        out.append("      ... and %d more later .md files" % (len(later) - 12))
out.append("RESULT %s (%d of %d rows not SAME)" % ("ALL_SAME" if bad == 0 else "NOT_ALL_SAME", bad, len(rows)))
with open(out_path, "x", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print("\n".join(out))
