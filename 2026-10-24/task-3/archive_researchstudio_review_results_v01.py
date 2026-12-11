from __future__ import annotations

import base64
import hashlib
import io
import os
import sys
import tarfile
from pathlib import Path, PurePosixPath

import archive_supervisor_skills_review_results_v01 as core


WORKSPACE = Path(r"D:\Codex\2026-10-24\task-3")
STAGING = WORKSPACE / "researchstudio_review_results_v0_1_transport_staging"
DESTINATION = Path(
    r"D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-24"
    r"\cloud_offload\researchstudio_review_2026_10_24_v0_1_results"
)
ARCHIVE_NAME = "researchstudio_review_2026_10_24_v0_1_results.tar.gz"
EXPECTED_PART_LENGTHS = (16000, 16000, 16000, 16000, 13144)
EXPECTED_BASE64_LENGTH = 77144
EXPECTED_ARCHIVE_SIZE = 57856
EXPECTED_ARCHIVE_SHA256 = (
    "f7ea43c7d6fb80eb525984521f19e6e5910909b645d7fe3ed55036c61fc4742b"
)
EXPECTED_MAIN_ENTRIES = 16
EXPECTED_NESTED_ENTRIES = 2
NESTED_MANIFEST = PurePosixPath("generated_idea/SHA256SUMS")
EXPECTED_NESTED_TARGETS = {
    PurePosixPath("generated_idea/IDEA_PROPOSAL.md"),
    PurePosixPath("generated_idea/GENERATION_PROVENANCE.md"),
}


core.STAGING = STAGING
core.DESTINATION = DESTINATION
core.ARCHIVE_NAME = ARCHIVE_NAME
core.EXPECTED_PART_LENGTHS = EXPECTED_PART_LENGTHS
core.EXPECTED_BASE64_LENGTH = EXPECTED_BASE64_LENGTH
core.EXPECTED_ARCHIVE_SIZE = EXPECTED_ARCHIVE_SIZE
core.EXPECTED_ARCHIVE_SHA256 = EXPECTED_ARCHIVE_SHA256
core.EXPECTED_MANIFEST_ENTRIES = EXPECTED_MAIN_ENTRIES


def load_transfer() -> bytes:
    cleaned_parts: list[str] = []
    observed_lengths: list[int] = []
    for number, expected_length in enumerate(EXPECTED_PART_LENGTHS, start=1):
        part_path = STAGING / f"part_{number}_of_5.b64"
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
    archive_sha = hashlib.sha256(archive).hexdigest()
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


def verify_nested_manifest(
    regular_files: dict[PurePosixPath, bytes],
) -> None:
    if NESTED_MANIFEST not in regular_files:
        raise ValueError(f"missing nested manifest: {NESTED_MANIFEST}")
    text = regular_files[NESTED_MANIFEST].decode("utf-8-sig")
    resolved: dict[PurePosixPath, str] = {}
    for line_number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        match = core.MANIFEST_LINE.fullmatch(line)
        if match is None:
            raise ValueError(
                f"invalid nested manifest line {line_number}: {line!r}"
            )
        expected_hash, raw_target = match.groups()
        reference = core.validate_posix_path(
            raw_target, context="nested manifest target"
        )
        target = NESTED_MANIFEST.parent / reference
        if target not in regular_files:
            raise ValueError(
                f"nested manifest target missing: {target.as_posix()}"
            )
        if target == NESTED_MANIFEST:
            raise ValueError("nested manifest must not hash itself")
        if target in resolved:
            raise ValueError(
                f"duplicate nested manifest target: {target.as_posix()}"
            )
        actual = hashlib.sha256(regular_files[target]).hexdigest()
        if actual != expected_hash.casefold():
            raise ValueError(
                f"nested manifest SHA256 mismatch for {target.as_posix()}: {actual}"
            )
        resolved[target] = actual
    if len(resolved) != EXPECTED_NESTED_ENTRIES:
        raise ValueError(
            f"nested manifest entries {len(resolved)} != {EXPECTED_NESTED_ENTRIES}"
        )
    if set(resolved) != EXPECTED_NESTED_TARGETS:
        raise ValueError(
            "nested manifest coverage mismatch: "
            f"observed={sorted(path.as_posix() for path in resolved)}"
        )
    print(
        "NESTED_MANIFEST_OK",
        f"entries={len(resolved)}/{EXPECTED_NESTED_ENTRIES}",
        "targets=GENERATION_PROVENANCE.md,IDEA_PROPOSAL.md",
    )


def inspect_archive(
    archive: bytes,
) -> tuple[dict[PurePosixPath, bytes], PurePosixPath]:
    regular_files, main_manifest = core.inspect_archive(archive)
    verify_nested_manifest(regular_files)
    return regular_files, main_manifest


def write_new_archive(
    archive: bytes,
    regular_files: dict[PurePosixPath, bytes],
    main_manifest: PurePosixPath,
) -> None:
    if DESTINATION.exists():
        raise FileExistsError(f"destination already exists: {DESTINATION}")
    if not DESTINATION.parent.is_dir():
        raise FileNotFoundError(
            f"destination parent is missing: {DESTINATION.parent}"
        )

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
    if core.sha256_file(archive_path) != EXPECTED_ARCHIVE_SHA256:
        raise RuntimeError("on-disk archive SHA256 verification failed")
    for member_path, expected_data in regular_files.items():
        output_path = package_root.joinpath(*member_path.parts)
        if output_path.is_symlink() or not output_path.is_file():
            raise RuntimeError(f"unexpected extracted file type: {output_path}")
        if core.sha256_file(output_path) != hashlib.sha256(expected_data).hexdigest():
            raise RuntimeError(f"on-disk extracted hash mismatch: {output_path}")

    receipt_lines = [
        "ARCHIVE_RECEIPT",
        "archive_task: researchstudio_review_2026_10_24_v0_1_results",
        f"destination: {DESTINATION}",
        f"archive: {ARCHIVE_NAME}",
        f"archive_size_bytes: {EXPECTED_ARCHIVE_SIZE}",
        f"archive_sha256: {EXPECTED_ARCHIVE_SHA256}",
        f"base64_length: {EXPECTED_BASE64_LENGTH}",
        f"transfer_parts: {len(EXPECTED_PART_LENGTHS)}",
        f"regular_files_extracted: {len(regular_files)}",
        f"main_manifest: package/{main_manifest.as_posix()}",
        f"main_manifest_entries_verified: {EXPECTED_MAIN_ENTRIES}/{EXPECTED_MAIN_ENTRIES}",
        "main_manifest_coverage: complete_for_all_regular_files_except_main_manifest",
        f"generated_manifest: package/{NESTED_MANIFEST.as_posix()}",
        f"generated_manifest_entries_verified: {EXPECTED_NESTED_ENTRIES}/{EXPECTED_NESTED_ENTRIES}",
        "generated_manifest_coverage: IDEA_PROPOSAL.md_and_GENERATION_PROVENANCE.md",
        "generated_draft_original_unmodified: yes_byte_exact_archive_extraction",
        "path_safety: passed_no_absolute_no_traversal_no_backslash_no_collision",
        "member_types: passed_no_links_no_special_no_sparse",
        "prohibited_content: passed_no_repo_snapshot_no_SKILL.md_no_script_like_files_no_shebang",
        "skill_source_in_archive: no",
        "skill_downloaded_or_installed_locally: no",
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
        f"archive_sha256={core.sha256_file(archive_path)}",
        f"main_manifest_entries={EXPECTED_MAIN_ENTRIES}/{EXPECTED_MAIN_ENTRIES}",
        f"generated_manifest_entries={EXPECTED_NESTED_ENTRIES}/{EXPECTED_NESTED_ENTRIES}",
        f"package_files={len(regular_files)}",
    )


def main() -> None:
    archive = load_transfer()
    regular_files, main_manifest = inspect_archive(archive)
    if len(sys.argv) == 2 and sys.argv[1] == "--preflight":
        if DESTINATION.exists():
            raise FileExistsError(f"destination already exists: {DESTINATION}")
        if not DESTINATION.parent.is_dir():
            raise FileNotFoundError(
                f"destination parent is missing: {DESTINATION.parent}"
            )
        print(
            "PREFLIGHT_ONLY_OK",
            f"destination_absent={not DESTINATION.exists()}",
            f"parent_exists={DESTINATION.parent.is_dir()}",
        )
        return
    if len(sys.argv) == 2 and sys.argv[1] == "--write":
        write_new_archive(archive, regular_files, main_manifest)
        return
    raise SystemExit("usage: script.py --preflight | --write")


if __name__ == "__main__":
    main()
