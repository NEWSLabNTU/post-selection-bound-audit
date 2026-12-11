"""Build a byte-reproducible .tar.gz and an external SHA-256 sidecar."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import io
from pathlib import Path
import tarfile


EXCLUDED_PARTS = {"__pycache__", ".pytest_cache"}


def included_files(root: Path) -> list[Path]:
    result = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(root)
        if any(part in EXCLUDED_PARTS for part in relative.parts):
            continue
        if path.suffix in {".pyc", ".tmp"}:
            continue
        result.append(path)
    return sorted(result, key=lambda item: item.relative_to(root).as_posix())


def build(root: Path, output: Path) -> str:
    root = root.resolve()
    output = output.resolve()
    if root in output.parents:
        raise ValueError("archive must be outside package root")
    with output.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", compresslevel=9, mtime=0, fileobj=raw) as gz:
            with tarfile.open(fileobj=gz, mode="w", format=tarfile.GNU_FORMAT) as archive:
                for path in included_files(root):
                    relative = Path(root.name) / path.relative_to(root)
                    data = path.read_bytes()
                    info = tarfile.TarInfo(relative.as_posix())
                    info.size = len(data)
                    info.mtime = 0
                    info.uid = 0
                    info.gid = 0
                    info.uname = ""
                    info.gname = ""
                    info.mode = 0o755 if path.stat().st_mode & 0o111 else 0o644
                    archive.addfile(info, io.BytesIO(data))
    sha256 = hashlib.sha256(output.read_bytes()).hexdigest()
    sidecar = output.with_name(output.name + ".sha256")
    sidecar.write_text(f"{sha256}  {output.name}\n", encoding="ascii")
    return sha256


def main() -> None:
    default_root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--output", type=Path, default=default_root.parent / (default_root.name + ".tar.gz"))
    args = parser.parse_args()
    digest = build(args.root, args.output)
    print(f"{digest}  {args.output}")


if __name__ == "__main__":
    main()

