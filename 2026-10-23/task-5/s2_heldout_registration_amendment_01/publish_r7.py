"""Publish the reviewed AutoBot S2 amendment from its prepared local commit."""
from pathlib import Path
import hashlib
import subprocess

repo = Path(__file__).resolve().parents[1] / "cl141_timestamp_repo" / "repo"
parent = "58f2d772728b97190cc16f2065a4ba0e796cfa15"
folder = "push61_2026-11-25/"
name = "S2_AMENDMENT_01_r7.md"
digest = "655fcea9716bc3b9a3faa7154d96cb1daddef3a549ebb6cc74a9d1f23773633f"
origin = "https://github.com/YatmingLuk/agent-selection-audit-registrations.git"


def git(*args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


if __name__ == "__main__":
    assert git("symbolic-ref", "--short", "HEAD").strip() == b"main"
    assert git("remote", "get-url", "--push", "--all", "origin").decode().strip() == origin
    assert git("rev-parse", "HEAD^").decode().strip() == parent
    assert git("status", "--porcelain") == b""
    manifest = "SHA256SUMS_push61.txt"
    changes = git("diff", "--name-status", "HEAD^", "HEAD").decode().splitlines()
    assert set(changes) == {"A\t" + folder + f for f in (name, manifest)}
    assert hashlib.sha256(git("show", "HEAD:" + folder + name)).hexdigest() == digest
    assert git("show", "HEAD:" + folder + manifest) == f"{digest}  {name}\n".encode()
    git("push", "origin", "HEAD:refs/heads/main")
