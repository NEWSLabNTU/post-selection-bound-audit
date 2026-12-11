"""Seal a non-self-referential manifest, and verify it and the previous delivery in place."""
import hashlib
from pathlib import Path
out = Path(__file__).resolve().parents[1]
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(p):
    lines = p.read_text(encoding="utf8").splitlines()
    for line in lines:
        wanted, rel = line.split("  ",1)
        assert sha(out/rel) == wanted, rel
    return len(lines)
original = out/"SHA256SUMS.txt"
print("first delivery verified",verify(original))
final = out/"SHA256SUMS_r2.txt"
with final.open("x",encoding="utf8",newline="\n") as f:
    for p in sorted(out.rglob("*")):
        if p != final and p.is_file():
            f.write(f"{sha(p)}  {p.relative_to(out).as_posix()}\n")
print("latest delivery verified",verify(final),"manifest sha256",sha(final))

