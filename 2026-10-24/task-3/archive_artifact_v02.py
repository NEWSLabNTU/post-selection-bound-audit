import argparse
import base64
import hashlib
import io
import json
import os
from pathlib import Path
import re
import tarfile


EXPECTED_PART_LENGTHS = [18000, 18000, 18000, 16988]
EXPECTED_BASE64_CHARS = 70988
EXPECTED_BYTES = 53240
EXPECTED_SHA256 = "4adc1f4ae2c89bd70f9c3da06d1c0ea7700434986783f0b1a93bfd5882b320fc"
EXPECTED_MANIFEST_ENTRIES = 37
EXPECTED_TASK_SPEC_BYTES = 5371
EXPECTED_TASK_SPEC_SHA256 = "a7ce73ff458883414d3a98fa3ff669b4799239076f1923823be54bd4bbfc69c4"
ARCHIVE_NAME = "stage2_action_semantics_synthetic_v0_2.tar.gz"
MAX_MEMBERS = 1000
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


def load_archive(staging: Path) -> tuple[bytes, list[int]]:
    encoded_parts = []
    for index, expected_length in enumerate(EXPECTED_PART_LENGTHS, 1):
        path = staging / f"part_{index}_of_4.b64"
        encoded = "".join(path.read_text(encoding="ascii").split())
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


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--staging", required=True, type=Path)
    parser.add_argument("--destination", required=True, type=Path)
    args = parser.parse_args()

    if args.destination.exists():
        raise FileExistsError(f"destination already exists; refusing to overwrite: {args.destination}")

    data, part_lengths = load_archive(args.staging)
    entries: list[tuple[tarfile.TarInfo, tuple[str, ...], bytes | None]] = []
    file_data: dict[str, bytes] = {}
    seen: set[str] = set()
    total_size = 0
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        members = archive.getmembers()
        if len(members) > MAX_MEMBERS:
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
                source = archive.extractfile(member)
                if source is None:
                    raise ValueError(f"could not read regular member: {member.name!r}")
                content = source.read()
                if len(content) != member.size:
                    raise ValueError(f"short read for member: {member.name!r}")
                file_data["/".join(parts)] = content
            entries.append((member, parts, content))

    manifests = [key for key in file_data if key.rsplit("/", 1)[-1] == "SHA256SUMS.txt"]
    if len(manifests) != 1:
        raise ValueError(f"expected exactly one SHA256SUMS.txt, found {len(manifests)}")
    manifest_key = manifests[0]
    checks: list[tuple[str, str]] = []
    for line_number, line in enumerate(file_data[manifest_key].decode("utf-8").splitlines(), 1):
        if not line.strip():
            continue
        match = re.fullmatch(r"([0-9a-fA-F]{64})[ \t]+\*?(.+)", line)
        if not match:
            raise ValueError(f"malformed SHA256SUMS.txt line {line_number}")
        expected = match.group(1).lower()
        key = manifest_target(manifest_key, match.group(2))
        if key not in file_data:
            raise ValueError(f"SHA256SUMS.txt target missing: {key}")
        in_memory_sha = hashlib.sha256(file_data[key]).hexdigest()
        if in_memory_sha != expected:
            raise ValueError(f"internal SHA-256 mismatch before extraction: {key}")
        checks.append((key, expected))
    if len(checks) != EXPECTED_MANIFEST_ENTRIES:
        raise ValueError(f"SHA256SUMS.txt entry count mismatch: {len(checks)}")

    task_spec_matches = [
        key for key, content in file_data.items()
        if len(content) == EXPECTED_TASK_SPEC_BYTES
        and hashlib.sha256(content).hexdigest() == EXPECTED_TASK_SPEC_SHA256
    ]
    if len(task_spec_matches) != 1:
        raise ValueError(f"expected one matching original task spec, found {len(task_spec_matches)}")
    task_spec_key = task_spec_matches[0]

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
        disk_sha = hashlib.sha256(disk_path.read_bytes()).hexdigest()
        if disk_sha != expected:
            raise ValueError(f"internal SHA-256 mismatch after extraction: {key}")
        verified += 1

    task_spec_path = package_dir.joinpath(*task_spec_key.split("/"))
    task_spec_disk = task_spec_path.read_bytes()
    if len(task_spec_disk) != EXPECTED_TASK_SPEC_BYTES:
        raise ValueError("task spec byte count mismatch after extraction")
    if hashlib.sha256(task_spec_disk).hexdigest() != EXPECTED_TASK_SPEC_SHA256:
        raise ValueError("task spec SHA-256 mismatch after extraction")

    receipt_path = args.destination / "ARCHIVE_RECEIPT.txt"
    receipt = (
        "云端合成正式任务包 v0_2 本机归档回执\n"
        f"实际路径：{args.destination}\n"
        f"传输分片字符数：{part_lengths}；合计 {sum(part_lengths)}\n"
        f"归档文件：{archive_path.name}\n"
        f"字节数：{len(data)}\n"
        f"SHA-256：{EXPECTED_SHA256}\n"
        f"安全成员检查：通过（{len(entries)} 个普通文件/目录；无绝对路径、.. 逃逸、链接或特殊文件）\n"
        f"内部 SHA256SUMS.txt：通过（逐条核验 {verified}/{len(checks)}）\n"
        f"原任务书副本：{task_spec_key}；{len(task_spec_disk)} 字节；SHA-256 {EXPECTED_TASK_SPEC_SHA256}；通过\n"
        "代码执行：未运行包内任何代码；仅传输拼接、解码、路径/类型检查、解包与哈希。\n"
        "结果范围：包内为 2000 窗口、33724 个已检查动作与 11 项性质测试的云端合成结果说明；本次仅归档核验。\n"
        "验收说明：云端结果不是生产验收。\n"
    )
    with receipt_path.open("x", encoding="utf-8", newline="\n") as output:
        output.write(receipt)

    print(json.dumps({
        "destination": str(args.destination),
        "archive": str(archive_path),
        "bytes": len(data),
        "sha256": EXPECTED_SHA256,
        "members": len(entries),
        "internal_verified": verified,
        "internal_total": len(checks),
        "task_spec": str(task_spec_path),
        "task_spec_bytes": len(task_spec_disk),
        "task_spec_sha256": hashlib.sha256(task_spec_disk).hexdigest(),
        "receipt": str(receipt_path),
        "code_executed": False,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
