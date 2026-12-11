"""CL517 review: read-only check of PACKET_SHA256SUMS.txt against the files on disk.

Usage: python -I verify_packet_sha.py
Reads only; writes its result to stdout. Also lists files that exist under the
amendment04 tree but are not named in the sums file (not opened, only listed).
"""
import hashlib
import os
import sys

ROOT = r"D:\Codex\2026-10-23\task-5"
SUMS = os.path.join(ROOT, "cl517_cl286_final_review", "PACKET_SHA256SUMS.txt")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    listed = {}
    with open(SUMS, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            digest, rel = line.split("  ", 1)
            listed[rel] = digest
    ok = bad = missing = 0
    for rel, digest in listed.items():
        p = os.path.join(ROOT, rel.replace("/", os.sep))
        if not os.path.isfile(p):
            print("MISSING ", rel)
            missing += 1
            continue
        got = sha256(p)
        if got == digest:
            ok += 1
        else:
            print("MISMATCH", rel, "expected", digest, "got", got)
            bad += 1
    print("listed=%d ok=%d mismatch=%d missing=%d" % (len(listed), ok, bad, missing))
    print("sums file sha256:", sha256(SUMS))
    # files present in the amendment04 tree but not listed (names only)
    base = os.path.join(ROOT, "cl286_noise_controls_execution", "amendment04")
    extra = []
    for d, _dirs, files in os.walk(base):
        for name in files:
            rel = os.path.relpath(os.path.join(d, name), ROOT).replace(os.sep, "/")
            if rel not in listed:
                extra.append(rel)
    print("unlisted files under amendment04: %d" % len(extra))
    for rel in sorted(extra):
        print("  UNLISTED", rel)
    return 1 if (bad or missing) else 0


if __name__ == "__main__":
    sys.exit(main())
