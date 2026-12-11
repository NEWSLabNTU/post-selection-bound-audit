from __future__ import annotations

import argparse
import base64
import hashlib
import io
import json
import re
import tarfile
from pathlib import Path, PurePosixPath


ARCHIVE_NAME = "stage2_estimand_reference_v0_1.tar.gz"
EXPECTED_PART_LENGTHS = (16000, 14940)
EXPECTED_BASE64_CHARS = 30940
EXPECTED_BYTES = 23205
EXPECTED_SHA256 = "412d5b5a9d73bde56dbe103d83fd2d37dbe429ead878d97c578ff2805d236682"
EXPECTED_MANIFEST_ENTRIES = 13
MAX_MEMBERS = 1000
MAX_UNCOMPRESSED_BYTES = 100 * 1024 * 1024
WINDOWS_RESERVED = {
    "con", "prn", "aux", "nul",
    *(f"com{i}" for i in range(1, 10)),
    *(f"lpt{i}" for i in range(1, 10)),
}


def safe_parts(name: str) -> tuple[str, ...]:
    if not name or "\x00" in name or "\\" in name:
        raise ValueError(f"unsafe archive path: {name!r}")
    pure = PurePosixPath(name)
    if pure.is_absolute() or name.startswith("/"):
        raise ValueError(f"absolute archive path rejected: {name!r}")
    parts = pure.parts
    if not parts:
        raise ValueError(f"empty archive path: {name!r}")
    for part in parts:
        if part in {"", ".", ".."} or ":" in part:
            raise ValueError(f"unsafe archive path component: {name!r}")
        if part.endswith((" ", ".")):
            raise ValueError(f"Windows-ambiguous archive path: {name!r}")
        if part.split(".", 1)[0].casefold() in WINDOWS_RESERVED:
            raise ValueError(f"Windows reserved archive path: {name!r}")
    return tuple(parts)


def manifest_target(manifest_key: str, raw_name: str) -> str:
    while raw_name.startswith("./"):
        raw_name = raw_name[2:]
    target_parts = safe_parts(raw_name)
    parent = PurePosixPath(manifest_key).parent
    combined = (*(() if str(parent) == "." else parent.parts), *target_parts)
    return "/".join(combined)


def load_archive(staging: Path) -> tuple[bytes, list[int]]:
    encoded_parts: list[str] = []
    for index, expected_length in enumerate(EXPECTED_PART_LENGTHS, 1):
        path = staging / f"part_{index}_of_2.b64"
        encoded = path.read_text(encoding="ascii")
        if any(char.isspace() for char in encoded):
            encoded = "".join(encoded.split())
        if len(encoded) != expected_length:
            raise ValueError(f"part {index} length mismatch: {len(encoded)}")
        encoded_parts.append(encoded)
    encoded = "".join(encoded_parts)
    if len(encoded) != EXPECTED_BASE64_CHARS:
        raise ValueError(f"combined Base64 length mismatch: {len(encoded)}")
    data = base64.b64decode(encoded, validate=True)
    if len(data) != EXPECTED_BYTES:
        raise ValueError(f"archive byte count mismatch: {len(data)}")
    actual_sha = hashlib.sha256(data).hexdigest()
    if actual_sha != EXPECTED_SHA256:
        raise ValueError(f"archive SHA-256 mismatch: {actual_sha}")
    return data, [len(part) for part in encoded_parts]


def inspect_archive(data: bytes):
    entries: list[tuple[tarfile.TarInfo, tuple[str, ...], bytes | None]] = []
    file_data: dict[str, bytes] = {}
    seen: set[str] = set()
    total_size = 0
    file_keys: set[str] = set()
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        members = archive.getmembers()
        if len(members) > MAX_MEMBERS:
            raise ValueError(f"too many archive members: {len(members)}")
        for member in members:
            if not (member.isfile() or member.isdir()):
                raise ValueError(f"link or special archive member rejected: {member.name!r}")
            if getattr(member, "sparse", None):
                raise ValueError(f"sparse archive member rejected: {member.name!r}")
            parts = safe_parts(member.name)
            key = "/".join(parts)
            folded = key.casefold()
            if folded in seen:
                raise ValueError(f"duplicate/colliding archive member: {member.name!r}")
            for index in range(1, len(parts)):
                if "/".join(parts[:index]).casefold() in file_keys:
                    raise ValueError(f"archive path descends through a file: {member.name!r}")
            if member.isdir() and any(existing.startswith(folded + "/") for existing in file_keys):
                raise ValueError(f"directory collides with file path: {member.name!r}")
            seen.add(folded)
            content = None
            if member.isfile():
                file_keys.add(folded)
                total_size += member.size
                if member.size < 0 or total_size > MAX_UNCOMPRESSED_BYTES:
                    raise ValueError("archive exceeds uncompressed size limit")
                source = archive.extractfile(member)
                if source is None:
                    raise ValueError(f"could not read regular member: {member.name!r}")
                content = source.read()
                if len(content) != member.size:
                    raise ValueError(f"short read for member: {member.name!r}")
                file_data[key] = content
            entries.append((member, parts, content))

    manifests = [
        key for key in file_data
        if PurePosixPath(key).name.casefold() in {"sha256sums", "sha256sums.txt"}
    ]
    if len(manifests) != 1:
        raise ValueError(f"expected exactly one SHA256SUMS manifest, found {len(manifests)}")
    manifest_key = manifests[0]
    try:
        manifest_text = file_data[manifest_key].decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("SHA256SUMS manifest is not UTF-8") from exc
    checks: list[tuple[str, str]] = []
    checked_keys: set[str] = set()
    for line_number, line in enumerate(manifest_text.splitlines(), 1):
        if not line.strip():
            continue
        match = re.fullmatch(r"([0-9a-fA-F]{64})[ \t]+\*?(.+)", line)
        if not match:
            raise ValueError(f"malformed SHA256SUMS line {line_number}")
        expected = match.group(1).lower()
        key = manifest_target(manifest_key, match.group(2))
        folded = key.casefold()
        if folded in checked_keys:
            raise ValueError(f"duplicate SHA256SUMS target: {key}")
        checked_keys.add(folded)
        if key not in file_data:
            raise ValueError(f"SHA256SUMS target missing: {key}")
        actual = hashlib.sha256(file_data[key]).hexdigest()
        if actual != expected:
            raise ValueError(f"internal SHA-256 mismatch before extraction: {key}")
        checks.append((key, expected))
    if len(checks) != EXPECTED_MANIFEST_ENTRIES:
        raise ValueError(f"SHA256SUMS entry count mismatch: {len(checks)}")
    return entries, file_data, manifest_key, checks, total_size


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--staging", required=True, type=Path)
    parser.add_argument("--destination", required=True, type=Path)
    args = parser.parse_args()

    if args.destination.exists():
        raise FileExistsError(f"destination already exists; refusing to overwrite: {args.destination}")

    data, part_lengths = load_archive(args.staging)
    entries, file_data, manifest_key, checks, total_size = inspect_archive(data)

    args.destination.mkdir(parents=True, exist_ok=False)
    package_dir = args.destination / "package"
    package_dir.mkdir(exist_ok=False)

    archive_path = args.destination / ARCHIVE_NAME
    with archive_path.open("xb") as output:
        output.write(data)
    sha_path = args.destination / f"{ARCHIVE_NAME}.sha256"
    with sha_path.open("x", encoding="ascii", newline="\n") as output:
        output.write(f"{EXPECTED_SHA256} *{ARCHIVE_NAME}\n")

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
        actual = hashlib.sha256(disk_path.read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f"internal SHA-256 mismatch after extraction: {key}")
        verified += 1

    receipt_path = args.destination / "ARCHIVE_RECEIPT.txt"
    receipt = (
        "stage2_estimand_reference_v0_1 本机归档回执\n"
        f"实际路径：{args.destination}\n"
        f"传输分片字符数：{part_lengths}；合计 {sum(part_lengths)}\n"
        f"归档文件：{archive_path.name}\n"
        f"字节数：{len(data)}\n"
        f"SHA-256：{EXPECTED_SHA256}\n"
        f"安全成员检查：通过（{len(entries)} 个普通文件/目录；无绝对路径、.. 逃逸、链接、稀疏或特殊文件）\n"
        f"解包普通文件合计字节数：{total_size}\n"
        f"内部清单：{manifest_key}；逐条核验 {verified}/{len(checks)} 通过\n"
        "包内容范围：代码、固定 seed、输入 manifest、结果与简报。\n"
        "代码执行：未运行、导入或调用包内任何代码；本机未复跑 tests。\n"
        "操作范围：仅分片拼接、Base64 解码、归档路径/类型检查、安全解包与哈希核验；未连接服务器。\n"
        "验收说明：云端测试结果随包归档，本次归档本身不构成生产验收。\n"
    )
    with receipt_path.open("x", encoding="utf-8", newline="\n") as output:
        output.write(receipt)

    print(json.dumps({
        "destination": str(args.destination),
        "archive": str(archive_path),
        "part_lengths": part_lengths,
        "base64_chars": sum(part_lengths),
        "bytes": len(data),
        "sha256": EXPECTED_SHA256,
        "members": len(entries),
        "regular_files": len(file_data),
        "uncompressed_file_bytes": total_size,
        "manifest": manifest_key,
        "internal_verified": verified,
        "internal_total": len(checks),
        "receipt": str(receipt_path),
        "package_code_executed": False,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
