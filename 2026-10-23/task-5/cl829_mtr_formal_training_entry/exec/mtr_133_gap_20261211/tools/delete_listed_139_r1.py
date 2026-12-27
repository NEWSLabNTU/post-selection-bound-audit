"""Delete the local copies of the seed-07 0.1 m noise shards on 139 that the owner approved on 2026-12-12, file by file.

usage: python -I -B delete_listed_139_r1.py PAIR_LIST EXPECTED_SHA256 OUT_DIR check|delete [--root SRC --nas NASROOT]
PAIR_LIST rows: kind, local path, size, local sha256, NAS path, NAS sha256 (made by nas_put_139_r1.sh).
Everything is checked for every row before the first deletion; one bad row stops the whole batch (exit 3, nothing
deleted): the list digest; each path has exactly the form <root>/<one of four segments>/(n1|n1b|n2)/w/<name>.npz for DATA
rows; the NAS path is the same file under the NAS folder; the two digests are equal; the local file is a plain file, not
a link, with the listed size and, hashed again now, the listed digest; the NAS file exists with the listed size.
KEEP rows (ledger lines and receipts) are never deleted. Only os.unlink on one listed path at a time; no folder is
removed, no pattern is used. Every deleted path is appended to OUT_DIR/DELETED.tsv before the next one is taken.
"""
import argparse
import hashlib
import os
import re
import stat
import sys
import time
from concurrent.futures import ThreadPoolExecutor

SEGS = ("seg_0000_0750", "seg_0750_1500", "seg_1500_2250", "seg_2250_3000")
ROOT = "/var/tmp/thsxw_mtr_womd07_139_noise_20261212/noise"
NAS = "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212/segments"
REL = re.compile(r"(%s)/(n1|n1b|n2)/w/[0-9a-zA-Z_.-]+\.npz" % "|".join(SEGS))


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 22), b""):
            h.update(c)
    return h.hexdigest()


def check_row(row, root, nas):
    if len(row) != 6:
        return "row has %d fields" % len(row)
    kind, local, size, ls, remote, rs = row
    if kind not in ("DATA", "KEEP"):
        return "kind " + kind
    if not local.startswith(root + "/") or ".." in local:
        return "local path outside the noise folder: " + local
    rel = local[len(root) + 1:]
    if kind == "DATA" and not REL.fullmatch(rel):
        return "not a shard path: " + local
    if kind == "KEEP" and (REL.fullmatch(rel) or rel.split("/")[0] not in SEGS):
        return "KEEP row is a shard or outside the four segments: " + local
    if remote != nas + "/" + rel:
        return "NAS path does not correspond: " + remote
    if ls != rs or not re.fullmatch(r"[0-9a-f]{64}", ls):
        return "digests differ: " + local
    try:
        st, rt = os.lstat(local), os.lstat(remote)
    except OSError as e:
        return "missing: %s" % e
    if not stat.S_ISREG(st.st_mode) or not stat.S_ISREG(rt.st_mode):
        return "not a plain file: " + local
    if os.path.realpath(local) != local:
        return "path goes through a link: " + local
    if st.st_size != int(size) or rt.st_size != int(size):
        return "size differs: %s local %d nas %d listed %s" % (local, st.st_size, rt.st_size, size)
    if sha(local) != ls:
        return "local digest changed: " + local
    return None


def avail(path):
    v = os.statvfs(path)
    return v.f_bavail * v.f_frsize


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pairs"); ap.add_argument("expected"); ap.add_argument("out"); ap.add_argument("mode", choices=("check", "delete"))
    ap.add_argument("--root", default=ROOT); ap.add_argument("--nas", default=NAS)
    a = ap.parse_args()
    raw = open(a.pairs, "rb").read()
    if hashlib.sha256(raw).hexdigest() != a.expected:
        print("DELETE_REFUSED list digest differs"); return 3
    rows = [l.split("\t") for l in raw.decode("utf-8").splitlines()]
    if len({r[1] for r in rows}) != len(rows):
        print("DELETE_REFUSED a path is listed twice"); return 3
    with ThreadPoolExecutor(6) as ex:
        bad = [m for m in ex.map(lambda r: check_row(r, a.root, a.nas), rows) if m]
    if bad:
        print("DELETE_REFUSED %d bad rows, nothing deleted" % len(bad))
        for m in bad[:10]:
            print("BAD", m)
        return 3
    data = [r for r in rows if r[0] == "DATA"]
    total = sum(int(r[2]) for r in data)
    print("CHECK_OK rows %d to_delete %d bytes %d keep %d" % (len(rows), len(data), total, len(rows) - len(data)), flush=True)
    if a.mode == "check":
        return 0
    print("AVAIL_BEFORE %d %s" % (avail(a.root), time.strftime("%Y-%m-%dT%H:%M:%S%z")), flush=True)
    n = b = 0
    with open(os.path.join(a.out, "DELETED.tsv"), "x", encoding="utf-8") as log:
        for r in data:
            os.unlink(r[1])
            n += 1; b += int(r[2])
            log.write("%s\t%s\t%s\n" % (r[1], r[2], r[3])); log.flush()
        os.fsync(log.fileno())
    left = [r[1] for r in data if os.path.lexists(r[1])]
    kept = [r[1] for r in rows if r[0] == "KEEP" and not os.path.isfile(r[1])]
    print("DELETED files %d bytes %d still_present %d keep_missing %d" % (n, b, len(left), len(kept)))
    print("AVAIL_AFTER %d %s" % (avail(a.root), time.strftime("%Y-%m-%dT%H:%M:%S%z")))
    return 0 if not left and not kept else 4


if __name__ == "__main__":
    sys.exit(main())
