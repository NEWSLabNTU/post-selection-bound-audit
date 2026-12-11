"""Publish the reviewed Wayformer amendment from its prepared local commit."""
from pathlib import Path
import hashlib
import subprocess

repo = Path(__file__).resolve().parents[1] / "cl141_timestamp_repo" / "repo"
parent = "0da8f33a8a968e529fdb1ae56c88630e4cab7e3b"
folder = "push60_2026-11-25/"
name = "AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md"
digest = "756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df"
origin = "https://github.com/YatmingLuk/agent-selection-audit-registrations.git"


def git(*args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


if __name__ == "__main__":
    assert git("symbolic-ref", "--short", "HEAD").strip() == b"main"
    assert git("remote", "get-url", "--push", "--all", "origin").decode().strip() == origin
    assert git("rev-parse", "HEAD^").decode().strip() == parent
    assert git("status", "--porcelain") == b""
    manifest = "SHA256SUMS_push60.txt"
    changes = git("diff", "--name-status", "HEAD^", "HEAD").decode().splitlines()
    assert set(changes) == {"A\t" + folder + f for f in (name, manifest)}
    assert hashlib.sha256(git("show", "HEAD:" + folder + name)).hexdigest() == digest
    assert git("show", "HEAD:" + folder + manifest) == f"{digest}  {name}\n".encode()
    git("push", "origin", "HEAD:refs/heads/main")
