#!/usr/bin/env python3
"""Create deterministic tar.gz and integrity sidecars, refusing archive overwrite."""
import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path
import tarfile


ROOT = Path(__file__).resolve().parent


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=ROOT.parent / (ROOT.name + ".tar.gz"))
    args = parser.parse_args()
    archive = args.archive.resolve()
    sidecar = Path(str(archive) + ".sha256")
    metadata = Path(str(archive) + ".manifest.json")
    if archive == ROOT or ROOT in archive.parents:
        parser.error("archive must be outside the artifact directory")
    if any(p.exists() for p in (archive, sidecar, metadata)):
        parser.error("refusing to overwrite existing archive or sidecar; select a new path")
    record = json.loads((ROOT / "RESULT.json").read_text())
    if not record["tests"]["passed"]:
        parser.error("RESULT.json does not record successful tests")
    if sha((ROOT / "INPUT_MANIFEST.json").read_bytes()) != record["input_manifest_sha256"]:
        parser.error("input manifest changed since the run; rerun run_reference.py")
    input_manifest = json.loads((ROOT / "INPUT_MANIFEST.json").read_text())
    for entry in input_manifest["files"]:
        if sha((ROOT / entry["path"]).read_bytes()) != entry["sha256"]:
            parser.error(f"input asset changed: {entry['path']}; rerun run_reference.py")
    for name, expected in record["source_sha256"].items():
        if sha((ROOT / name).read_bytes()) != expected:
            parser.error(f"source changed: {name}; rerun run_reference.py")
    if sha((ROOT / "TEST_RESULTS.txt").read_bytes()) != record["test_results_sha256"]:
        parser.error("test log changed since the run; rerun run_reference.py")
    files = sorted(p for p in ROOT.rglob("*") if p.is_file()
                   and "__pycache__" not in p.parts and p.suffix != ".pyc"
                   and p.name != "SHA256SUMS.txt")
    lines = [f"{sha(p.read_bytes())}  {p.relative_to(ROOT).as_posix()}" for p in files]
    (ROOT / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    files = sorted(files + [ROOT / "SHA256SUMS.txt"])
    # Canonical mtime/uid/gid/mode/order and gzip header; no local filenames/times in gzip.
    with archive.open("xb") as destination:
        with gzip.GzipFile(filename="", mode="wb", fileobj=destination, mtime=0, compresslevel=9) as compressed:
            with tarfile.open(fileobj=compressed, mode="w", format=tarfile.USTAR_FORMAT) as tar:
                for path in files:
                    data = path.read_bytes()
                    info = tarfile.TarInfo((Path(ROOT.name) / path.relative_to(ROOT)).as_posix())
                    info.size = len(data)
                    info.mode = 0o644
                    info.mtime = info.uid = info.gid = 0
                    info.uname = info.gname = ""
                    tar.addfile(info, io.BytesIO(data))
    digest = sha(archive.read_bytes())
    sidecar.write_text(f"{digest}  {archive.name}\n", encoding="utf-8")
    summary = {
        "archive": archive.name, "bytes": archive.stat().st_size, "sha256": digest,
        "internal_hash_entries": len(lines), "archive_file_entries": len(files),
        "tests": record["tests"], "evidence_scope": record["evidence_scope"],
        "local_transfer_status": "not established by this cloud packaging script",
    }
    metadata.write_text(json.dumps(summary, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
