"""Build and check the reproducible CL286 amendment 01 release (Python standard library)."""
import hashlib
import io
import json
from pathlib import Path
import tarfile

TASK = Path(__file__).resolve().parent
ROOT = TASK / "amendment01"
FILES = (
    "cl286_analysis.py", "cl286_constructed.py", "cl286_controller.py", "cl286_roles.py",
    "cl286_runtime.py", "cl286_truth.py", "config.json",
    "tests/acceptance.py", "tests/fixture.py", "tests/matrix.py", "tests/sitecustomize.py",
    "vendor/wrap_cl168.py", "vendor/cl168_cross.py",
    "authority/CODE_FREEZE_CL286.md", "authority/SPEC_CL286_AMENDMENT_01_v1_0.md",
    "authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md",
    "authority/RULINGS_2026-11-19_1658_addendum03_freeze.md",
)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def publish_or_compare(path, content):
    if path.exists():
        if path.read_bytes() != content:
            raise ValueError(f"existing release differs: {path}")
    else:
        with path.open("xb") as stream:
            stream.write(content)

def main():
    entries = {name: (ROOT/name).read_bytes() for name in FILES}
    hashes = {name: sha(data) for name,data in entries.items()}
    entries["manifest.json"] = (json.dumps(hashes, sort_keys=True, indent=2)+"\n").encode()
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w", format=tarfile.USTAR_FORMAT) as archive:
        for name,data in sorted(entries.items()):
            member = tarfile.TarInfo(name)
            member.size = len(data)
            member.mode = 0o644
            archive.addfile(member, io.BytesIO(data))
    publish_or_compare(ROOT/"manifest.json", entries["manifest.json"])
    release = TASK/"amendment01_deploy.tar"
    publish_or_compare(release,buf.getvalue())
    with tarfile.open(release,"r:") as archive:
        assert archive.getnames() == sorted(entries)
        for member in archive.getmembers():
            assert member.isfile() and archive.extractfile(member).read() == (ROOT/member.name).read_bytes()
    print(sha(release.read_bytes()),release.name,len(buf.getvalue()),len(entries))
    print(sha(entries["manifest.json"]),"manifest.json")

if __name__ == "__main__":
    main()
