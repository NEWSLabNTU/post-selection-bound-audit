"""Retain every exact source from a completed parent's pre-run before a repair."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("record")
    args = parser.parse_args()
    record = ROOT / "records" / args.record
    assert record.parent == ROOT / "records"
    manifest = json.loads((record / "pre_run.json").read_bytes())["files"]
    destination = record / "exact_sources"
    destination.mkdir()
    for relative, expected in manifest.items():
        path = ROOT / relative
        data = path.read_bytes()
        observed = hashlib.sha256(data).hexdigest()
        print(json.dumps(dict(file=relative, expected=expected, observed=observed)), flush=True)
        assert observed == expected, relative
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as stream:
            stream.write(data)
    print("ARCHIVE_PASS", len(manifest), flush=True)


if __name__ == "__main__":
    main()
