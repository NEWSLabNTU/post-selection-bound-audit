#!/usr/bin/env python3
"""Write manifests and a deterministic .tar.gz artifact plus external hash."""

from __future__ import annotations

import gzip
import hashlib
import json
import os
import tarfile
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
PACKAGE_NAME = ROOT.name
FIXTURE = ROOT / "fixtures" / "fixture_seed_20261024.json"
INPUT_MANIFEST = ROOT / "synthetic_input_manifest.json"
CHECKSUMS = ROOT / "SHA256SUMS"
ARCHIVE = ROOT.parent / f"{PACKAGE_NAME}.tar.gz"
ARCHIVE_HASH = ROOT.parent / f"{PACKAGE_NAME}.tar.gz.sha256"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def included_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT)
        if not path.is_file():
            continue
        if "__pycache__" in relative.parts or path == CHECKSUMS:
            continue
        files.append(path)
    return sorted(files, key=lambda item: item.relative_to(ROOT).as_posix())


def write_input_manifest() -> None:
    fixture_payload: dict[str, Any] = json.loads(FIXTURE.read_text(encoding="utf-8"))
    generator = ROOT / "generate_fixture.py"
    manifest = {
        "schema_version": 1,
        "fixture": {
            "path": FIXTURE.relative_to(ROOT).as_posix(),
            "sha256": sha256(FIXTURE),
            "bytes": FIXTURE.stat().st_size,
            "fixture_version": fixture_payload["fixture_version"],
            "seed": fixture_payload["seed"],
            "dimensions": fixture_payload["dimensions"],
            "agent_ids": fixture_payload["population"]["ids"],
            "ego_id": fixture_payload["population"]["ego_id"],
            "registered_case": fixture_payload["registered_case"],
        },
        "generator": {
            "path": generator.relative_to(ROOT).as_posix(),
            "sha256": sha256(generator),
            "bytes": generator.stat().st_size,
        },
        "provenance": {
            "synthetic_only": True,
            "stdlib_only": True,
            "network_used": False,
            "user_files_used": False,
            "external_source_imports": False,
            "credentials_used": False,
            "real_data_used": False,
            "model_forward": False,
        },
        "hash_scope_note": (
            "Fixture and generator hashes are above; all other internal file hashes "
            "are in SHA256SUMS. SHA256SUMS excludes itself to avoid self-reference."
        ),
    }
    INPUT_MANIFEST.write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


def write_checksums() -> None:
    lines = [
        f"{sha256(path)}  {path.relative_to(ROOT).as_posix()}"
        for path in included_files()
    ]
    CHECKSUMS.write_text("\n".join(lines) + "\n", encoding="utf-8")


def normalized_tarinfo(path: Path, arcname: str) -> tarfile.TarInfo:
    info = tarfile.TarInfo(arcname)
    stat = path.stat()
    info.size = stat.st_size if path.is_file() else 0
    info.type = tarfile.REGTYPE if path.is_file() else tarfile.DIRTYPE
    info.mode = 0o644 if path.is_file() else 0o755
    info.uid = 0
    info.gid = 0
    info.uname = ""
    info.gname = ""
    info.mtime = 0
    return info


def write_archive() -> None:
    archive_paths = sorted(
        [path for path in ROOT.rglob("*") if "__pycache__" not in path.relative_to(ROOT).parts],
        key=lambda item: (item.relative_to(ROOT).as_posix(), not item.is_dir()),
    )
    with ARCHIVE.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as compressed:
            with tarfile.open(fileobj=compressed, mode="w", format=tarfile.GNU_FORMAT) as tar:
                root_info = normalized_tarinfo(ROOT, PACKAGE_NAME)
                tar.addfile(root_info)
                for path in archive_paths:
                    relative = path.relative_to(ROOT).as_posix()
                    info = normalized_tarinfo(path, f"{PACKAGE_NAME}/{relative}")
                    if path.is_file():
                        with path.open("rb") as handle:
                            tar.addfile(info, handle)
                    else:
                        tar.addfile(info)
    ARCHIVE_HASH.write_text(
        f"{sha256(ARCHIVE)}  {ARCHIVE.name}\n", encoding="utf-8"
    )


def main() -> None:
    write_input_manifest()
    write_checksums()
    write_archive()
    print(f"wrote {INPUT_MANIFEST}")
    print(f"wrote {CHECKSUMS}")
    print(f"wrote {ARCHIVE}")
    print(f"wrote {ARCHIVE_HASH}")


if __name__ == "__main__":
    main()

