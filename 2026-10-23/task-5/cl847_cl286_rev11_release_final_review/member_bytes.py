"""Read named review-inventory files by exact path, without tree discovery."""
from pathlib import Path
from step0 import check, digest, root

base = root / "cl286_noise_controls_execution/amendment04_revision11_candidate"
for line in (base / "CANDIDATE_SHA256SUMS_RELEASE.txt").read_text().splitlines():
    want, name = line.split(maxsplit=1)
    if "truth" in name.casefold() and name != "amendment04/cl286_truth.py":
        print("inventory-only", name, "pinned", want)
        continue
    check(name, digest(base / name), want)
