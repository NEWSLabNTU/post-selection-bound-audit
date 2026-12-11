"""Hash all stopped-delivery files and verify the saved entries immediately."""
from pathlib import Path
from hashlib import sha256

out = Path(__file__).resolve().parents[1]
manifest = out / "SHA256SUMS.txt"
with manifest.open("x", encoding="utf8") as f:
    for p in sorted(out.rglob("*")):
        if p != manifest and p.is_file():
            f.write(f"{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(out).as_posix()}\n")
lines = manifest.read_text(encoding="utf8").splitlines()
for line in lines:
    digest, path = line.split("  ",1)
    if sha256((out/path).read_bytes()).hexdigest() != digest:
        raise ValueError(path)
print(f"verified={len(lines)} manifest_sha256={sha256(manifest.read_bytes()).hexdigest()}")

