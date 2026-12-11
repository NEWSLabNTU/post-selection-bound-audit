"""Create or verify the inventory of one of this turn's two delivery roots."""

import hashlib
import sys
from pathlib import Path


SUPP02B = Path(__file__).resolve().parent
CL799 = SUPP02B.parents[1] / "cl799_cl417_positive_control/cl799_build_01"


def run(root, operation):
    manifest = root / "SHA256SUMS.txt"
    entries = []
    for path in sorted(root.rglob("*")):
        if path.resolve(strict=True) != path or path.is_symlink():
            raise ValueError(f"unexpected indirect path: {path}")
        if path.is_file() and path != manifest:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            entries.append(f"{digest}  {path.relative_to(root).as_posix()}\n")
    content = "".join(entries)
    if operation == "create":
        with manifest.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
    elif operation != "verify":
        raise ValueError(f"unknown operation: {operation}")
    if manifest.read_text(encoding="utf-8") != content:
        raise ValueError(f"file inventory or bytes differ under {root}")
    print(f"CHECKSUMS PASS {root} files={len(entries)} manifest_sha256={hashlib.sha256(manifest.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    for selected in (SUPP02B, CL799):
        run(selected, sys.argv[1])
