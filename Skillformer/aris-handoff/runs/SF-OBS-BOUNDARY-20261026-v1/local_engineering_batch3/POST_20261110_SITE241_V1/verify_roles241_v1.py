"""Verify the role stores copied to 241 against their own manifests (runs ON 241; read-only; test/setup only).
Each manifest's SHA must equal the original request's data_artifacts pin; every listed array and exclusions file must
exist and match its SHA. Prints one JSON summary line. usage: python3 verify_roles241_v1.py <root> <pins.json>"""
import hashlib
import json
import sys
from pathlib import Path


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def main(root, pins_path):
    root = Path(root)
    pins = json.loads(Path(pins_path).read_text())
    summary = {"manifests": 0, "files": 0, "bytes": 0, "mismatches": [], "missing": []}
    for role, kinds in pins.items():
        for kind, pin in kinds.items():
            manifest_path = root / pin["path"]
            if sha(manifest_path) != pin["sha256"]:
                summary["mismatches"].append(str(manifest_path))
                continue
            summary["manifests"] += 1
            base = manifest_path.parent
            for parent in json.loads(manifest_path.read_bytes())["parents"]:
                items = [(base / parent["directory"] / (name + ".npy"), value) for name, value in parent["files"].items()]
                if parent.get("exclusions"):
                    items.append((base / parent["exclusions"]["path"], parent["exclusions"]["sha256"]))
                for path, expected in items:
                    if not path.is_file():
                        summary["missing"].append(str(path))
                        continue
                    summary["files"] += 1
                    summary["bytes"] += path.stat().st_size
                    if sha(path) != expected:
                        summary["mismatches"].append(str(path))
    summary["ok"] = summary["manifests"] == 4 and not summary["mismatches"] and not summary["missing"]
    print(json.dumps(summary)[:4000])
    return 0 if summary["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
