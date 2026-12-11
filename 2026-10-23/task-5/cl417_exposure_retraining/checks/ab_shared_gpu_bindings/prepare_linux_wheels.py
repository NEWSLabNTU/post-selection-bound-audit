"""Unpack only the point-named CPU wheels to isolated local scratch."""
import hashlib
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
DIR = ROOT / "linux_deps"
WHEELS = (
    "torch-2.8.0+cpu-cp310-cp310-manylinux_2_28_x86_64.whl",
    "filelock-3.18.0-py3-none-any.whl",
    "typing_extensions-4.14.1-py3-none-any.whl",
    "sympy-1.14.0-py3-none-any.whl",
    "mpmath-1.3.0-py3-none-any.whl",
    "networkx-3.4.2-py3-none-any.whl",
    "jinja2-3.1.6-py3-none-any.whl",
    "markupsafe-3.0.2-cp310-cp310-manylinux_2_17_x86_64.manylinux2014_x86_64.whl",
    "fsspec-2025.7.0-py3-none-any.whl",
)
out = DIR / "runtime"
out.mkdir()
for name in WHEELS:
    wheel = DIR / name
    sha = hashlib.sha256()
    with wheel.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            sha.update(block)
    with ZipFile(wheel) as source:
        for member in source.infolist():
            path = PurePosixPath(member.filename)
            if not path.parts or path.is_absolute() or ".." in path.parts or "\\" in member.filename:
                raise ValueError(f"invalid wheel member: {member.filename}")
            source.extract(member, out)
    print(f"CPU_WHEEL {name} {wheel.stat().st_size} {sha.hexdigest()}", flush=True)
