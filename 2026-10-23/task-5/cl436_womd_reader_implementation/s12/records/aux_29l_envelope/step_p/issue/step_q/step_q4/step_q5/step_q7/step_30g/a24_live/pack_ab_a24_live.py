"""Build the ordinary-code-only A24 30G stage archive."""

import csv
from hashlib import sha256
import io
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


LOADER_PIN = "cd7ea7975b25385f224ae3f0b431b1a2cf831f1a112bea7a5540c4e4f069cea1"
MANIFEST_PIN = "c5a8e1abd1aeb52eca3620988791fe10c0398fdcc7d20b7d8da54b549aabc203"
CONFIG_PIN = "1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1"
WORKER_PIN = "ce968b19ca7a6366c332dd9845b5f5326783105e13dc8f3e0c2e82596f5b4a10"
LAUNCH_PIN = "603739c7ed95b77c54b9bf732fa7cd934c454c421b582f38c4758be446bb6161"


def checked(path, digest):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError(f"ordinary input digest: {path}")
    return raw


def main(root):
    here = Path(__file__).resolve().parent
    old = here.parent.parent / "step_30d"
    config = (root / "cl436_womd_reader_implementation/s12/records/cl436_formal_presign"
              / "issued_20261206/config.json")
    manifest = old / "MODULES_AB_A24_30D.tsv"
    manifest_raw = checked(manifest, MANIFEST_PIN)
    members = {
        "run_ab_a24_live.py": checked(here / "run_ab_a24_live.py", WORKER_PIN),
        "launch_ab_a24_30g.sh": checked(here / "launch_ab_a24_30g.sh", LAUNCH_PIN),
        "ab_a24_selective_30d.py": checked(old / "ab_a24_selective_30d.py", LOADER_PIN),
        manifest.name: manifest_raw,
        "config.json": checked(config, CONFIG_PIN),
    }
    for row in csv.DictReader(io.StringIO(manifest_raw.decode()), delimiter="\t"):
        name = row["T5_relative_source"]
        members["software/" + name] = checked(root / name, row["sha256"])
    if len(members) != 23:
        raise ValueError("stage member count")
    target = here / "A24_AB_30G_STAGE.zip"
    with ZipFile(target, "x") as z:
        for name, raw in members.items():
            info = ZipInfo(name)
            info.compress_type = ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = (0o100600 << 16)
            z.writestr(info, raw)
    with ZipFile(target) as z:
        if z.namelist() != list(members) or any(z.read(k) != v for k, v in members.items()):
            raise ValueError("stage archive readback")
    print("ordinary stage members expected=23 observed=23")
    print("RESULT: PASS")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(strict=True))
