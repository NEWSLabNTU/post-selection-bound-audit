from __future__ import annotations

import base64
import hashlib
import io
import os
import re
import stat
import tarfile
from pathlib import Path, PurePosixPath


WORKSPACE = Path(r"D:\Codex\2026-10-24\task-3")
STAGING = WORKSPACE / "supervisor_skills_review_results_v0_1_transport_staging"
DESTINATION = Path(
    r"D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-24"
    r"\cloud_offload\supervisor_skills_review_2026_10_24_v0_1_results"
)
ARCHIVE_NAME = "supervisor_skills_review_2026_10_24_v0_1_results.tar.gz"
EXPECTED_PART_LENGTHS = (16000, 16000, 16000, 14360)
EXPECTED_BASE64_LENGTH = 62360
EXPECTED_ARCHIVE_SIZE = 46769
EXPECTED_ARCHIVE_SHA256 = (
    "bd4b9e0ec5a3717f213883e26bd46e30a3f3ed9c532f05ac56e8c0988d3f48eb"
)
EXPECTED_MANIFEST_ENTRIES = 11
MAX_MEMBERS = 1000
MAX_UNCOMPRESSED_BYTES = 100 * 1024 * 1024

WINDOWS_DEVICE_NAMES = {
    "con",
    "prn",
    "aux",
    "nul",
    *(f"com{i}" for i in range(1, 10)),
    *(f"lpt{i}" for i in range(1, 10)),
}
SCRIPT_SUFFIXES = {
    ".py",
    ".pyw",
    ".sh",
    ".bash",
    ".zsh",
    ".fish",
    ".ps1",
    ".psm1",
    ".psd1",
    ".bat",
    ".cmd",
    ".js",
    ".mjs",
    ".cjs",
    ".ts",
    ".tsx",
    ".jsx",
    ".rb",
    ".pl",
    ".php",
    ".lua",
    ".r",
    ".ipynb",
    ".jar",
    ".exe",
    ".dll",
    ".so",
    ".dylib",
}
MANIFEST_LINE = re.compile(r"^([0-9A-Fa-f]{64})\s+\*?(.+?)\s*$")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_posix_path(raw_name: str, *, context: str) -> PurePosixPath:
    if not raw_name or "\x00" in raw_name or "\\" in raw_name:
        raise ValueError(f"unsafe {context}: {raw_name!r}")
    if raw_name.startswith("/") or re.match(r"^[A-Za-z]:", raw_name):
        raise ValueError(f"absolute {context}: {raw_name!r}")
    path = PurePosixPath(raw_name)
    parts = path.parts
    if not parts or any(part in {"", ".", ".."} for part in parts):
        raise ValueError(f"non-normal {context}: {raw_name!r}")
    for part in parts:
        if part.endswith((" ", ".")):
            raise ValueError(f"Windows-ambiguous {context}: {raw_name!r}")
        device_stem = part.split(".", 1)[0].casefold()
        if device_stem in WINDOWS_DEVICE_NAMES:
            raise ValueError(f"Windows device name in {context}: {raw_name!r}")
        if ":" in part:
            raise ValueError(f"colon in {context}: {raw_name!r}")
    return path


def load_transfer() -> bytes:
    cleaned_parts: list[str] = []
    observed_lengths: list[int] = []
    for number, expected_length in enumerate(EXPECTED_PART_LENGTHS, start=1):
        part_path = STAGING / f"part_{number}_of_4.b64"
        raw = part_path.read_text(encoding="ascii")
        cleaned = "".join(raw.split())
        observed_lengths.append(len(cleaned))
        if len(cleaned) != expected_length:
            raise ValueError(
                f"part {number} length {len(cleaned)} != {expected_length}"
            )
        cleaned_parts.append(cleaned)
    combined = "".join(cleaned_parts)
    if len(combined) != EXPECTED_BASE64_LENGTH:
        raise ValueError(
            f"base64 length {len(combined)} != {EXPECTED_BASE64_LENGTH}"
        )
    archive = base64.b64decode(combined, validate=True)
    if len(archive) != EXPECTED_ARCHIVE_SIZE:
        raise ValueError(
            f"archive size {len(archive)} != {EXPECTED_ARCHIVE_SIZE}"
        )
    archive_sha = sha256_bytes(archive)
    if archive_sha != EXPECTED_ARCHIVE_SHA256:
        raise ValueError(
            f"archive SHA256 {archive_sha} != {EXPECTED_ARCHIVE_SHA256}"
        )
    print(
        "TRANSFER_OK",
        f"parts={observed_lengths}",
        f"base64={len(combined)}",
        f"size={len(archive)}",
        f"sha256={archive_sha}",
    )
    return archive


def inspect_archive(archive: bytes) -> tuple[dict[PurePosixPath, bytes], PurePosixPath]:
    regular_files: dict[PurePosixPath, bytes] = {}
    directories: set[PurePosixPath] = set()
    casefold_names: dict[str, PurePosixPath] = {}
    total_size = 0

    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as bundle:
        members = bundle.getmembers()
        if len(members) > MAX_MEMBERS:
            raise ValueError(f"too many archive members: {len(members)}")
        for member in members:
            path = validate_posix_path(member.name, context="archive path")
            folded = path.as_posix().casefold()
            if folded in casefold_names:
                raise ValueError(
                    f"duplicate/case-colliding archive path: {path.as_posix()}"
                )
            casefold_names[folded] = path

            if "repo_snapshot" in folded:
                raise ValueError(f"prohibited repo_snapshot content: {path.as_posix()}")
            if path.name.casefold() == "skill.md":
                raise ValueError(f"prohibited SKILL.md content: {path.as_posix()}")
            if path.suffix.casefold() in SCRIPT_SUFFIXES:
                raise ValueError(f"prohibited script-like content: {path.as_posix()}")
            if getattr(member, "sparse", None):
                raise ValueError(f"sparse archive member rejected: {path.as_posix()}")
            if member.islnk() or member.issym():
                raise ValueError(f"link archive member rejected: {path.as_posix()}")
            if member.isdir():
                directories.add(path)
                continue
            if not member.isreg():
                raise ValueError(f"special archive member rejected: {path.as_posix()}")
            if member.size < 0:
                raise ValueError(f"negative member size: {path.as_posix()}")
            total_size += member.size
            if total_size > MAX_UNCOMPRESSED_BYTES:
                raise ValueError("archive exceeds uncompressed-size limit")
            extracted = bundle.extractfile(member)
            if extracted is None:
                raise ValueError(f"could not read regular member: {path.as_posix()}")
            data = extracted.read(MAX_UNCOMPRESSED_BYTES + 1)
            if len(data) != member.size:
                raise ValueError(f"member size mismatch: {path.as_posix()}")
            if data.startswith(b"#!"):
                raise ValueError(f"prohibited shebang content: {path.as_posix()}")
            regular_files[path] = data

    file_names = {path.as_posix().casefold() for path in regular_files}
    all_names = file_names | {path.as_posix().casefold() for path in directories}
    for file_path in regular_files:
        file_folded = file_path.as_posix().casefold()
        for candidate in all_names:
            if candidate.startswith(file_folded + "/"):
                raise ValueError(
                    f"file used as parent path: {file_path.as_posix()}"
                )
        for parent in file_path.parents:
            if parent == PurePosixPath("."):
                continue
            if parent.as_posix().casefold() in file_names:
                raise ValueError(
                    f"file parent collision: {file_path.as_posix()}"
                )

    manifests = [
        path
        for path in regular_files
        if path.name.casefold() == "deliverable_sha256sums.txt"
    ]
    if len(manifests) != 1:
        raise ValueError(f"expected one DELIVERABLE_SHA256SUMS.txt, found {len(manifests)}")
    manifest_path = manifests[0]
    verify_manifest(regular_files, manifest_path)
    print(
        "ARCHIVE_PREFLIGHT_OK",
        f"members={len(regular_files) + len(directories)}",
        f"regular_files={len(regular_files)}",
        f"directories={len(directories)}",
        f"uncompressed_bytes={total_size}",
        f"manifest_entries={EXPECTED_MANIFEST_ENTRIES}",
        "links=0 special=0 scripts=0 prohibited_names=0",
    )
    return regular_files, manifest_path


def verify_manifest(
    regular_files: dict[PurePosixPath, bytes], manifest_path: PurePosixPath
) -> None:
    text = regular_files[manifest_path].decode("utf-8-sig")
    resolved_entries: dict[PurePosixPath, str] = {}
    for line_number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        match = MANIFEST_LINE.fullmatch(line)
        if match is None:
            raise ValueError(f"invalid manifest line {line_number}: {line!r}")
        expected_hash, raw_target = match.groups()
        reference = validate_posix_path(raw_target, context="manifest target")
        candidates = [reference]
        if manifest_path.parent != PurePosixPath("."):
            candidates.append(manifest_path.parent / reference)
        matching = [candidate for candidate in candidates if candidate in regular_files]
        if len(matching) != 1:
            raise ValueError(
                f"manifest target does not resolve uniquely: {raw_target!r}"
            )
        target = matching[0]
        if target == manifest_path:
            raise ValueError("manifest must not hash itself")
        if target in resolved_entries:
            raise ValueError(f"duplicate manifest target: {target.as_posix()}")
        actual_hash = sha256_bytes(regular_files[target])
        if actual_hash != expected_hash.casefold():
            raise ValueError(
                f"manifest SHA256 mismatch for {target.as_posix()}: {actual_hash}"
            )
        resolved_entries[target] = actual_hash

    if len(resolved_entries) != EXPECTED_MANIFEST_ENTRIES:
        raise ValueError(
            f"manifest entries {len(resolved_entries)} != {EXPECTED_MANIFEST_ENTRIES}"
        )
    expected_coverage = set(regular_files) - {manifest_path}
    if set(resolved_entries) != expected_coverage:
        missing = sorted(
            path.as_posix() for path in expected_coverage - set(resolved_entries)
        )
        extra = sorted(path.as_posix() for path in set(resolved_entries) - expected_coverage)
        raise ValueError(f"manifest coverage mismatch; missing={missing}; extra={extra}")


def write_new_archive(
    archive: bytes,
    regular_files: dict[PurePosixPath, bytes],
    manifest_path: PurePosixPath,
) -> None:
    if DESTINATION.exists():
        raise FileExistsError(f"destination already exists: {DESTINATION}")
    if not DESTINATION.parent.is_dir():
        raise FileNotFoundError(f"destination parent is missing: {DESTINATION.parent}")

    os.mkdir(DESTINATION)
    package_root = DESTINATION / "package"
    os.mkdir(package_root)

    archive_path = DESTINATION / ARCHIVE_NAME
    with archive_path.open("xb") as handle:
        handle.write(archive)
    sha_path = DESTINATION / f"{ARCHIVE_NAME}.sha256"
    with sha_path.open("x", encoding="ascii", newline="\n") as handle:
        handle.write(f"{EXPECTED_ARCHIVE_SHA256}  {ARCHIVE_NAME}\n")

    for member_path in sorted(regular_files, key=lambda item: item.as_posix()):
        output_path = package_root.joinpath(*member_path.parts)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("xb") as handle:
            handle.write(regular_files[member_path])

    if archive_path.stat().st_size != EXPECTED_ARCHIVE_SIZE:
        raise RuntimeError("on-disk archive size verification failed")
    if sha256_file(archive_path) != EXPECTED_ARCHIVE_SHA256:
        raise RuntimeError("on-disk archive SHA256 verification failed")
    for member_path, expected_data in regular_files.items():
        output_path = package_root.joinpath(*member_path.parts)
        if output_path.is_symlink() or not output_path.is_file():
            raise RuntimeError(f"unexpected extracted file type: {output_path}")
        if sha256_file(output_path) != sha256_bytes(expected_data):
            raise RuntimeError(f"on-disk extracted hash mismatch: {output_path}")

    receipt_lines = [
        "ARCHIVE_RECEIPT",
        "archive_task: supervisor_skills_review_2026_10_24_v0_1_results",
        f"destination: {DESTINATION}",
        f"archive: {ARCHIVE_NAME}",
        f"archive_size_bytes: {EXPECTED_ARCHIVE_SIZE}",
        f"archive_sha256: {EXPECTED_ARCHIVE_SHA256}",
        f"base64_length: {EXPECTED_BASE64_LENGTH}",
        f"transfer_parts: {len(EXPECTED_PART_LENGTHS)}",
        f"regular_files_extracted: {len(regular_files)}",
        f"manifest: package/{manifest_path.as_posix()}",
        f"manifest_entries_verified: {EXPECTED_MANIFEST_ENTRIES}/{EXPECTED_MANIFEST_ENTRIES}",
        "manifest_coverage: complete_for_all_regular_files_except_manifest",
        "path_safety: passed_no_absolute_no_traversal_no_backslash_no_collision",
        "member_types: passed_no_links_no_special_no_sparse",
        "prohibited_content: passed_no_repo_snapshot_no_SKILL.md_no_script_like_files_no_shebang",
        "skill_downloaded_or_installed: no",
        "skill_executed_locally: no",
        "package_code_executed: no",
        "server_connection: none",
        "credentials_accessed: none",
        "write_policy: additive_only_new_directory_no_overwrite",
        "status: verified_and_archived",
        "",
    ]
    receipt_path = DESTINATION / "ARCHIVE_RECEIPT.txt"
    with receipt_path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(receipt_lines))

    print(
        "ARCHIVE_WRITE_OK",
        f"destination={DESTINATION}",
        f"archive_size={archive_path.stat().st_size}",
        f"archive_sha256={sha256_file(archive_path)}",
        f"manifest_entries={EXPECTED_MANIFEST_ENTRIES}/{EXPECTED_MANIFEST_ENTRIES}",
        f"package_files={len(regular_files)}",
    )


def main() -> None:
    archive = load_transfer()
    regular_files, manifest_path = inspect_archive(archive)
    write_new_archive(archive, regular_files, manifest_path)


if __name__ == "__main__":
    main()
