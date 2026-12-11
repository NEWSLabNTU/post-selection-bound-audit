"""Receive, validate and archive data; never execute archive contents."""
import argparse
import base64
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import struct
import zipfile
from datetime import datetime, timezone

WORKSPACE = Path(r'D:\Codex\2026-10-24\task-3')
STAGING = WORKSPACE / 'skillformer_researchstudio_v0_1_transport_staging'
DESTINATION = Path(r'D:\Codex\Skillformer')
ROOT_NAME = 'researchstudio_2026_10_24_v0_1'
FINAL = DESTINATION / ROOT_NAME
ZIP_NAME = ROOT_NAME + '.zip'
ZIP_PATH = DESTINATION / ZIP_NAME
SIDECAR = DESTINATION / (ZIP_NAME + '.sha256')
EXPECTED_HASH = 'c9687ef89fca59f4b4a6d5d19292bbc7cb8d7aa688aa70ffb3fd26044773a907'
EXPECTED_SIZE = 133460
EXPECTED_BASE64 = 177948
MANIFEST = 'SHA256SUMS'
RECEIPT = 'ARCHIVE_RECEIPT.txt'
RESERVED = re.compile(r'^(CON|PRN|AUX|NUL|COM[0-9]|LPT[0-9])(?:\.|$)', re.I)
SUM_LINE = re.compile(r'^([0-9A-Fa-f]{64}) [ *](.+)$')


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe_name(name):
    require(name and not name.startswith('/') and '\\' not in name, 'Unsafe ZIP path')
    require(all(ord(c) >= 32 and ord(c) != 127 for c in name), 'Control character in path')
    require(not any(c in name for c in ':<>"|?*'), 'Invalid Windows filename')
    parts = name.split('/')
    require(all(p and p not in ('.', '..') and p[-1] not in '. ' and not RESERVED.match(p)
                for p in parts), 'Unsafe path component')
    require(str(PurePosixPath(name)) == name, 'Noncanonical path')
    return parts


def no_reparse(path):
    # Inspect only metadata of the explicitly targeted path and its ancestors.
    for current in (path,) + tuple(path.parents):
        if os.path.lexists(str(current)):
            info = current.lstat()
            require(not stat.S_ISLNK(info.st_mode), 'Symbolic link in target ancestry')
            require(not (getattr(info, 'st_file_attributes', 0) & 0x400),
                    'Reparse point in target ancestry')


def target_preflight():
    require(DESTINATION.is_dir(), 'Destination parent is missing')
    no_reparse(DESTINATION)
    for path in (FINAL, ZIP_PATH, SIDECAR):
        require(not os.path.lexists(str(path)), 'Refusing to overwrite existing target: ' + str(path))
    require(FINAL.parent == DESTINATION and ZIP_PATH.parent == DESTINATION and SIDECAR.parent == DESTINATION,
            'Target boundary mismatch')


def load_archive():
    no_reparse(STAGING)
    encoded_parts = []
    for number in range(1, 13):
        path = STAGING / ('part_%02d_of_12.b64' % number)
        no_reparse(path)
        with path.open('r', encoding='ascii', newline='') as handle:
            encoded = handle.read().rstrip('\r\n')
        require(len(encoded) == (1948 if number == 12 else 16000), 'Part length mismatch')
        require(re.fullmatch(r'[A-Za-z0-9+/=]+', encoded) is not None, 'Invalid base64 characters')
        encoded_parts.append(encoded)
    joined = ''.join(encoded_parts)
    require(len(joined) == EXPECTED_BASE64, 'Total base64 length mismatch')
    package = base64.b64decode(joined, validate=True)
    require(len(package) == EXPECTED_SIZE, 'ZIP byte count mismatch')
    require(digest(package) == EXPECTED_HASH, 'ZIP SHA256 mismatch')
    require(package.startswith(b'PK\x03\x04'), 'Unexpected ZIP prefix')
    # Require an unambiguous end record, no multi-disk data or trailing content.
    eocd = package.rfind(b'PK\x05\x06')
    require(eocd >= 0 and len(package) - eocd >= 22, 'Missing ZIP end record')
    disk, cd_disk, disk_count, count, cd_size, cd_offset, comment_len = struct.unpack_from('<4H2LH', package, eocd + 4)
    require(disk == 0 and cd_disk == 0 and disk_count == count and count == 28, 'ZIP count or disk mismatch')
    require(eocd + 22 + comment_len == len(package) and cd_offset + cd_size == eocd,
            'ZIP offsets or trailing data mismatch')
    files = {}
    seen_paths = {}
    with zipfile.ZipFile(io.BytesIO(package), 'r') as archive:
        entries = archive.infolist()
        require(len(entries) == 28, 'Expected 28 ZIP files including manifest')
        require(sum(e.file_size for e in entries) <= 100 * 1024 * 1024, 'Uncompressed size exceeds bound')
        for entry in entries:
            name = entry.filename
            require(name == entry.orig_filename, 'Truncated filename')
            components = safe_name(name)
            require(len(components) >= 2 and components[0] == ROOT_NAME, 'Unexpected archive root')
            require(not entry.is_dir(), 'Unexpected explicit directory member')
            require(not entry.flag_bits & 1, 'Encrypted member')
            require(entry.compress_type in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED), 'Unsupported compression')
            require(not entry.extra, 'Unexpected ZIP extended attributes; manual review required')
            mode = (entry.external_attr >> 16) & 0xffff
            require(stat.S_IFMT(mode) in (0, stat.S_IFREG), 'Link or special ZIP member rejected')
            require(not entry.external_attr & 0x400, 'ZIP reparse flag rejected')
            require(not mode & 0o111, 'Executable member rejected')
            relative = '/'.join(components[1:])
            require(relative != RECEIPT, 'Receipt collision')
            require(relative == MANIFEST or Path(relative).suffix.lower() in ('.md', '.txt', '.json'),
                    'Unexpected source, skill or binary payload')
            require(not any(p.lower() in ('.git', '.codex', '.agents', 'skills', 'skill.md') for p in components),
                    'Repository/skill payload rejected')
            for length in range(1, len(components) + 1):
                partial = '/'.join(components[:length])
                kind = 'file' if length == len(components) else 'directory'
                folded = partial.casefold()
                old = seen_paths.get(folded)
                require(old is None or (old == (partial, kind) and kind == 'directory'),
                        'Duplicate, case collision or file/directory conflict')
                seen_paths[folded] = (partial, kind)
            data = archive.read(entry)  # Validates local header, declared size and CRC; no execution.
            require(len(data) == entry.file_size, 'Uncompressed byte count mismatch')
            files[relative] = data
    require(MANIFEST in files, 'SHA256SUMS is missing')
    checksums = {}
    for line in files[MANIFEST].decode('utf-8-sig').splitlines():
        match = SUM_LINE.fullmatch(line)
        require(match is not None, 'Invalid SHA256SUMS record')
        expected, relative = match.groups()
        if relative.startswith('./'):
            relative = relative[2:]
        safe_name(relative)
        if relative not in files and relative.startswith(ROOT_NAME + '/'):
            relative = relative[len(ROOT_NAME) + 1:]
        require(relative in files and relative != MANIFEST and relative not in checksums, 'Manifest coverage mismatch')
        require(digest(files[relative]) == expected.lower(), 'Manifest SHA256 mismatch: ' + relative)
        checksums[relative] = expected.lower()
    require(len(checksums) == 27 and set(checksums) == set(files) - {MANIFEST}, 'Manifest must cover all 27 payload files')
    return package, files, checksums


def archive_to_destination(package, files, checksums):
    target_preflight()
    receipt = '\n'.join([
        'SkillFormer ResearchStudio archive receipt',
        'Archived UTC: ' + datetime.now(timezone.utc).isoformat(),
        'Destination: ' + str(FINAL),
        'Package: ' + str(ZIP_PATH),
        'Package bytes: ' + str(len(package)),
        'Package SHA256: ' + EXPECTED_HASH,
        'Transport: 12/12 base64 parts; 177948 characters',
        'ZIP files: 28 (including SHA256SUMS)',
        'SHA256SUMS: 27/27 verified; exact payload coverage',
        'Safety: rooted canonical paths; no traversal, links, special files, duplicate paths,',
        'case collisions, executable members, extended attributes or encrypted members.',
        'Payload extensions: Markdown, text, JSON, plus SHA256SUMS.',
        'No skill/repository source/model weights; no archive content executed.',
        'No server connection; no credentials accessed; no research content analysis.',
        'Package data preserved unchanged; no double-nested archive root.',
        'Archive files SHA256 (including manifest):',
    ] + [digest(files[name]) + '  ' + name for name in sorted(files)] + [''])
    # All data has passed validation before creating the final directory.
    FINAL.mkdir(exist_ok=False)
    for name, data in files.items():
        path = FINAL.joinpath(*name.split('/'))
        require(os.path.commonpath((str(path), str(FINAL))) == str(FINAL), 'Extraction escaped final root')
        path.parent.mkdir(parents=True, exist_ok=True)
        no_reparse(path.parent)
        with path.open('xb') as handle:
            handle.write(data)
    with ZIP_PATH.open('xb') as handle:
        handle.write(package)
    with SIDECAR.open('x', encoding='ascii', newline='\n') as handle:
        handle.write(EXPECTED_HASH + '  ' + ZIP_NAME + '\n')
    with (FINAL / RECEIPT).open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(receipt)
    require(digest(ZIP_PATH.read_bytes()) == EXPECTED_HASH, 'Stored ZIP verification failed')
    for name, data in files.items():
        path = FINAL.joinpath(*name.split('/'))
        no_reparse(path)
        require(digest(path.read_bytes()) == digest(data), 'Stored payload verification failed: ' + name)
    actual_files = {p.relative_to(FINAL).as_posix() for p in FINAL.rglob('*') if p.is_file()}
    require(actual_files == set(files) | {RECEIPT}, 'Stored file coverage mismatch')
    return {'destination': str(FINAL), 'package': str(ZIP_PATH), 'sidecar': str(SIDECAR),
            'receipt': str(FINAL / RECEIPT), 'disk_files': len(actual_files), 'verified': True}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    target_preflight()
    package, files, checksums = load_archive()
    result = {'status': 'preflight_passed', 'base64_characters': EXPECTED_BASE64,
              'zip_bytes': len(package), 'zip_sha256': digest(package), 'zip_files': len(files),
              'manifest_verified': len(checksums), 'uncompressed_bytes': sum(map(len, files.values())),
              'archive_members': sorted(files)}
    if args.write:
        result.update(archive_to_destination(package, files, checksums))
        result['status'] = 'archive_complete'
    print(json.dumps(result, ensure_ascii=True, indent=2))


if __name__ == '__main__':
    main()
