"""Seal the local CL826 delivery after its report claims pass."""

import argparse
import hashlib
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent


def digest(path):
    output = hashlib.sha256()
    with path.open("rb") as stream:
        for data in iter(lambda: stream.read(1024 * 1024), b""):
            output.update(data)
    return output.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    report = args.report.resolve(strict=True)
    if report.parent != ROOT:
        raise ValueError("report is outside CL826 delivery")
    receipt = ROOT / f"CLAIMS_{report.stem}.txt"
    lines = receipt.read_text(encoding="utf-8").splitlines()
    if lines[-1] != "RESULT: PASS" or lines[1] != f"draft sha256 after fill: {digest(report)}":
        raise ValueError("report and claims receipt differ")
    manifest = ROOT / "SHA256SUMS.txt"
    files = []
    for path in ROOT.rglob("*"):
        if path.is_symlink() or not path.resolve(strict=True).is_relative_to(ROOT):
            raise ValueError("outside path in CL826 delivery")
        if path.is_file() and path != manifest:
            files.append(path)
    names = sorted(path.relative_to(ROOT).as_posix() for path in files)
    with manifest.open("x", encoding="utf-8", newline="\n") as output:
        for name in names:
            output.write(f"{digest(ROOT / name)}  {name}\n")
    written = manifest.read_text(encoding="utf-8").splitlines()
    if len(written) != len(names):
        raise ValueError("manifest size differs")
    for row, name in zip(written, names):
        match = re.fullmatch(r"([a-f0-9]{64})  (.+)", row)
        if match is None or match[2] != name or digest(ROOT / name) != match[1]:
            raise ValueError("manifest verification differs: " + name)
    print(f"CL826_DELIVERY_PASS files={len(names)} report_sha256={digest(report)} manifest_sha256={digest(manifest)}")


if __name__ == "__main__":
    main()
