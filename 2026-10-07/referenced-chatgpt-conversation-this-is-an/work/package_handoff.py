from pathlib import Path
import hashlib
import zipfile
root = Path("outputs/research_handoff")
files = sorted(p for p in root.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt")
manifest = "\n".join(hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.relative_to(root).as_posix() for p in files) + "\n"
(root / "SHA256SUMS.txt").write_text(manifest, encoding="utf-8")
target = Path("outputs/SkillFormer_研究交接包_20261007.zip")
with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(root.rglob("*")):
        if p.is_file():
            z.write(p, "research_handoff/" + p.relative_to(root).as_posix())
with zipfile.ZipFile(target) as z:
    assert z.testzip() is None
    assert len(z.namelist()) == len(set(z.namelist()))
    for line in manifest.splitlines():
        expected, relative = line.split("  ", 1)
        assert hashlib.sha256(z.read("research_handoff/" + relative)).hexdigest() == expected
print("ZIP entries:", len(z.namelist()))
print("ZIP bytes:", target.stat().st_size)
print("ZIP SHA256:", hashlib.sha256(target.read_bytes()).hexdigest())

