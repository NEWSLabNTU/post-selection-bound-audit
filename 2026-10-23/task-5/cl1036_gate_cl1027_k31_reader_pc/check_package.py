"""CL1036: verify the CL1027 delivery's PACKAGE_SHA256SUMS.txt against the files on the PC.

usage: python -B check_package.py SUMS.txt T5_ROOT OUT.txt
Each line is '<sha256> <path relative to T5>'. Recomputes every digest, prints observed beside expected for
any row that differs, and totals. Reads no file content other than hashing. Refuses to overwrite OUT.txt.
"""
import hashlib
import sys
from pathlib import Path

sums, root, out_path = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
out = ["SUMS %s sha256 %s" % (sums.name, hashlib.sha256(sums.read_bytes()).hexdigest())]
rows = same = 0
for line in sums.read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    want, rel = line.split(" ", 1)
    rel = rel.strip().lstrip("*")
    rows += 1
    p = root / rel
    if not p.is_file():
        out.append("MISSING %s" % rel)
        continue
    got = hashlib.sha256(p.read_bytes()).hexdigest()
    if got == want:
        same += 1
    else:
        out.append("DIFFERENT %s observed %s expected %s" % (rel, got, want))
out.append("ROWS %d SAME %d" % (rows, same))
out.append("RESULT %s" % ("ALL_SAME" if rows and rows == same else "NOT_ALL_SAME"))
with open(out_path, "x", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print("\n".join(out))
