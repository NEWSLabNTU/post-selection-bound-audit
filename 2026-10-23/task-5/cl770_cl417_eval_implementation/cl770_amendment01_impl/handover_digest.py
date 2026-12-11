"""Verify filled delivery receipts and seal/check this local delivery's files."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import stat


ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "SHA256SUMS.txt"
DOCUMENTS = (
    "REPORT_IMPLEMENTATION_r2.md",
    "DESIGN_IMPLEMENTATION_DELTA_DRAFT.md",
    "WALK_IMPLEMENTATION_DRAFT_r2.md",
    "EVIDENCE_IMPLEMENTATION_DRAFT.md",
)


def digest(path):
    before = path.stat()
    value = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            value.update(chunk)
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise RuntimeError("file changed while hashing: " + str(path))
    return value.hexdigest()


def ordinary(path):
    info = path.lstat()
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
        raise RuntimeError("symlink or reparse point: " + str(path))
    if os.path.commonpath((str(ROOT), str(path.resolve()))) != str(ROOT):
        raise RuntimeError("path escape: " + str(path))
    if not (stat.S_ISREG(info.st_mode) or stat.S_ISDIR(info.st_mode)):
        raise RuntimeError("non-ordinary entry: " + str(path))


def files():
    ordinary(ROOT)
    result = []
    for directory, children, names in os.walk(ROOT, followlinks=False):
        children.sort()
        for name in children:
            ordinary(Path(directory) / name)
        for name in sorted(names):
            path = Path(directory) / name
            ordinary(path)
            if path != MANIFEST:
                result.append(path)
    return sorted(result, key=lambda path: path.relative_to(ROOT).as_posix())


def verify_receipts():
    for name in DOCUMENTS:
        document = ROOT / name
        receipt = ROOT / ("CLAIMS_" + document.stem + ".txt")
        text = receipt.read_text(encoding="utf-8-sig")
        if text.rstrip().splitlines()[-1] != "RESULT: PASS":
            raise RuntimeError("receipt is not PASS: " + str(receipt))
        matches = re.findall(r"^draft sha256 after fill: ([0-9a-f]{64})$", text, re.M)
        if len(matches) != 1 or digest(document) != matches[0]:
            raise RuntimeError("filled document and receipt disagree: " + name)
        if "{{NOW}}" in document.read_text(encoding="utf-8-sig"):
            raise RuntimeError("unfilled document: " + name)
        print("HANDOVER", matches[0], document.stat().st_size, name, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seal", action="store_true", help="create the manifest once")
    args = parser.parse_args()
    verify_receipts()
    paths = files()
    observed = {path.relative_to(ROOT).as_posix(): digest(path) for path in paths}
    if args.seal:
        with MANIFEST.open("x", encoding="utf-8", newline="\n") as target:
            for name, value in observed.items():
                target.write(value + "  " + name + "\n")
    expected = {}
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        value, name = line.split("  ", 1)
        if not re.fullmatch(r"[0-9a-f]{64}", value) or name in expected:
            raise RuntimeError("invalid manifest row: " + line)
        expected[name] = value
    if expected != observed:
        differing = sorted(set(expected) ^ set(observed))
        differing += [name for name in expected.keys() & observed.keys()
                      if expected[name] != observed[name]]
        raise RuntimeError("manifest mismatch: " + repr(differing[:10]))
    print("MANIFEST_PASS", len(observed), digest(MANIFEST), flush=True)


if __name__ == "__main__":
    main()
