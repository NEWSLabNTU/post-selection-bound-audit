import argparse
import base64
import hashlib
import io
import json
import os
from pathlib import Path
import re
import tarfile


EXPECTED_BYTES = 17613
EXPECTED_SHA256 = "3124588878341b0f485a369a30c38aa8ff44e6c233df5ba4bd4b2cd547c0cca3"
ARCHIVE_NAME = "stage2_action_semantics_synthetic_v0_1.tar.gz"
MAX_FILES = 1000
MAX_UNCOMPRESSED_BYTES = 100 * 1024 * 1024
WINDOWS_DEVICES = {"CON", "PRN", "AUX", "NUL"} | {
    f"{prefix}{number}" for prefix in ("COM", "LPT") for number in range(1, 10)
}


def safe_parts(name: str) -> tuple[str, ...]:
    if not name or "\x00" in name or "\\" in name:
        raise ValueError(f"unsafe member path: {name!r}")
    clean = name[:-1] if name.endswith("/") else name
    if not clean or clean.startswith("/") or re.match(r"^[A-Za-z]:", clean):
        raise ValueError(f"unsafe member path: {name!r}")
    parts = tuple(clean.split("/"))
    for part in parts:
        if part in ("", ".", "..") or ":" in part or part.rstrip(" .") != part:
            raise ValueError(f"unsafe member path: {name!r}")
        if part.split(".", 1)[0].upper() in WINDOWS_DEVICES:
            raise ValueError(f"Windows-reserved member path: {name!r}")
    return parts


def manifest_target(manifest_key: str, listed: str) -> str:
    listed = listed.strip()
    while listed.startswith("./"):
        listed = listed[2:]
    parts = safe_parts(listed)
    base = manifest_key.rsplit("/", 1)[0] if "/" in manifest_key else ""
    combined = "/".join(filter(None, (base, *parts)))
    normalized = os.path.normpath(combined).replace("\\", "/")
    if normalized == ".." or normalized.startswith("../") or normalized.startswith("/"):
        raise ValueError(f"unsafe SHA256SUMS path: {listed!r}")
    return normalized


def choose_destination(base: Path) -> Path:
    candidate = base
    version = 2
    while candidate.exists():
        candidate = base.with_name(f"{base.name}_v{version}")
        version += 1
    return candidate


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base64", required=True, type=Path)
    parser.add_argument("--destination", required=True, type=Path)
    args = parser.parse_args()

    encoded = "".join(args.base64.read_text(encoding="ascii").split())
    data = base64.b64decode(encoded, validate=True)
    actual_sha = hashlib.sha256(data).hexdigest()
    if len(data) != EXPECTED_BYTES:
        raise ValueError(f"archive byte count mismatch: {len(data)}")
    if actual_sha != EXPECTED_SHA256:
        raise ValueError(f"archive SHA-256 mismatch: {actual_sha}")

    entries: list[tuple[tarfile.TarInfo, tuple[str, ...], bytes | None]] = []
    file_data: dict[str, bytes] = {}
    seen: set[str] = set()
    total_size = 0
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        members = tf.getmembers()
        if len(members) > MAX_FILES:
            raise ValueError(f"too many archive members: {len(members)}")
        for member in members:
            if not (member.isfile() or member.isdir()) or member.issparse():
                raise ValueError(f"non-regular archive member rejected: {member.name!r}")
            parts = safe_parts(member.name)
            folded = "/".join(parts).casefold()
            if folded in seen:
                raise ValueError(f"duplicate/colliding archive member: {member.name!r}")
            seen.add(folded)
            content = None
            if member.isfile():
                total_size += member.size
                if total_size > MAX_UNCOMPRESSED_BYTES:
                    raise ValueError("archive exceeds uncompressed size limit")
                source = tf.extractfile(member)
                if source is None:
                    raise ValueError(f"could not read regular member: {member.name!r}")
                content = source.read()
                if len(content) != member.size:
                    raise ValueError(f"short read for member: {member.name!r}")
                file_data["/".join(parts)] = content
            entries.append((member, parts, content))

    manifests = [key for key in file_data if key.rsplit("/", 1)[-1] == "SHA256SUMS"]
    if len(manifests) != 1:
        raise ValueError(f"expected exactly one SHA256SUMS, found {len(manifests)}")
    manifest_key = manifests[0]
    checks: list[tuple[str, str]] = []
    for line_number, line in enumerate(file_data[manifest_key].decode("utf-8").splitlines(), 1):
        if not line.strip():
            continue
        match = re.fullmatch(r"([0-9a-fA-F]{64})[ \t]+\*?(.+)", line)
        if not match:
            raise ValueError(f"malformed SHA256SUMS line {line_number}")
        expected = match.group(1).lower()
        key = manifest_target(manifest_key, match.group(2))
        if key not in file_data:
            raise ValueError(f"SHA256SUMS target missing: {key}")
        in_memory_sha = hashlib.sha256(file_data[key]).hexdigest()
        if in_memory_sha != expected:
            raise ValueError(f"internal SHA-256 mismatch before extraction: {key}")
        checks.append((key, expected))
    if not checks:
        raise ValueError("SHA256SUMS contains no file hashes")

    destination = choose_destination(args.destination)
    destination.mkdir(parents=True, exist_ok=False)
    package_dir = destination / "package"
    package_dir.mkdir(exist_ok=False)

    archive_path = destination / ARCHIVE_NAME
    archive_path.write_bytes(data)
    sha_path = destination / f"{ARCHIVE_NAME}.sha256"
    with sha_path.open("x", encoding="ascii", newline="\n") as output:
        output.write(f"{actual_sha} *{ARCHIVE_NAME}\n")

    for member, parts, content in entries:
        target = package_dir.joinpath(*parts)
        if member.isdir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as output:
                output.write(content)

    verified = 0
    for key, expected in checks:
        disk_path = package_dir.joinpath(*key.split("/"))
        disk_sha = hashlib.sha256(disk_path.read_bytes()).hexdigest()
        if disk_sha != expected:
            raise ValueError(f"internal SHA-256 mismatch after extraction: {key}")
        verified += 1

    receipt_path = destination / "ARCHIVE_RECEIPT.txt"
    receipt = (
        "云端合成测试包本机归档回执\n"
        f"实际路径：{destination}\n"
        f"归档文件：{archive_path.name}\n"
        f"字节数：{len(data)}\n"
        f"SHA-256：{actual_sha}\n"
        f"安全成员检查：通过（{len(entries)} 个普通文件/目录；无绝对路径、.. 逃逸、符号链接或特殊文件）\n"
        f"内部 SHA256SUMS：通过（逐条核验 {verified}/{len(checks)}）\n"
        "代码执行：未运行包内任何代码；仅解码、路径/类型检查、解包与哈希。\n"
        "数据范围：仅合成数据；无用户输入文件。\n"
        "验收说明：本包不算生产验收。\n"
    )
    with receipt_path.open("x", encoding="utf-8", newline="\n") as output:
        output.write(receipt)

    print(json.dumps({
        "destination": str(destination),
        "archive": str(archive_path),
        "bytes": len(data),
        "sha256": actual_sha,
        "members": len(entries),
        "internal_verified": verified,
        "internal_total": len(checks),
        "receipt": str(receipt_path),
        "code_executed": False,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
