"""CL1154 section 3 (NOT RELEASED: the NAS is closed for 241 until 科研（8） says otherwise): copies finished and verified product folders of 241 to the NAS and has another host read them back.
on 241 (sshfs mount, inside tmux):  python3 -I -B nas_copy.py copy LIST.json SENT.json
on 133 (its own mount):             python3 -I -B nas_copy.py readback LIST.json SENT.json READ.jsonl
LIST.json: [[folder on 241, folder on the NAS], ..]; only folders with their receipt (SEG_VERIFIED / ORDER_VERIFIED / ORDERCERT_VERIFIED) are copied, others are named NOT_HERE.
copy      file by file into <name>.copying: the bytes read from the disk of 241 must have the digest of the folder's SHA256SUMS.txt, then they are written and synced. Called again after an
          interruption it goes on: a file that is complete already (size and digest) is left, an incomplete one is written again. SENT.json gets the digest of every SHA256SUMS.txt and
          receipt as they are on 241. Nothing has its final name after this step: a host that reads its own writes back can be answered from its own memory.
readback  on a host that never held these bytes: every file of <name>.copying is read whole and compared (pull_139.check_copy, the check of the copies of 139), the digests of SHA256SUMS.txt
          and of the receipt must be those of SENT.json, then the folder is renamed to its final name; one line per folder in READ.jsonl.
Needs FLOOR bytes free on the NAS beyond the folders. Deletes nothing on either side; the products stay on 241. Exit 0 all folders, 4 a difference or a refusal: report."""
import hashlib
import json
import os
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pull_139 import RECEIPTS, check_copy, sha_file

FLOOR = 500_000_000_000


def log(*a):
    print(time.strftime("%Y-%m-%dT%H:%M:%S%z"), *a, flush=True)


def files_of(src):
    """(relative name, digest) of everything that travels: the listed files, SHA256SUMS.txt and the receipt; the receipt must name this SHA256SUMS.txt."""
    receipt = [p for p in src.iterdir() if p.name in RECEIPTS]
    sums = src / "SHA256SUMS.txt"
    if len(receipt) != 1 or json.loads(receipt[0].read_text())["sha256sums_sha256"] != sha_file(sums):
        raise ValueError("the receipt does not name this SHA256SUMS.txt")
    rows = [tuple(reversed(x.split("  ", 1))) for x in sums.read_text().splitlines()]
    return rows + [("SHA256SUMS.txt", sha_file(sums)), (receipt[0].name, sha_file(receipt[0]))]


def put(src, dst, digest):
    h = hashlib.sha256()
    dst.parent.mkdir(parents=True, exist_ok=True)
    with open(src, "rb") as f, open(dst, "wb") as g:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
            g.write(chunk)
        g.flush()
        os.fsync(g.fileno())
    if h.hexdigest() != digest:
        raise ValueError("the file on 241 has not the digest of its list: " + src.name)
    return src.stat().st_size


def copy(pairs, sent_path):
    bad, sent = 0, {}
    here = [(Path(a), Path(b)) for a, b in pairs if Path(a).is_dir() and any(p.name in RECEIPTS for p in Path(a).iterdir())]
    for a, b in pairs:
        if (Path(a), Path(b)) not in here:
            log("COPY_NOT_HERE", a)
    need = sum(p.stat().st_size for a, _ in here for p in a.rglob("*") if p.is_file())
    root = next(p for p in Path(pairs[0][1]).parents if p.exists())
    free = shutil.disk_usage(root).free
    log("COPY_START folders", len(here), "bytes", need, "free", free)
    if free < need + FLOOR:
        log("COPY_REFUSED not enough space: report")
        return 4
    for src, dst in here:
        part, t, wrote, kept = dst.with_name(dst.name + ".copying"), time.monotonic(), 0, 0
        try:
            rows = files_of(src)
            if dst.exists():
                log("COPY_EXISTS", dst, ": left alone")
            else:
                for name, digest in rows:
                    to = part / name
                    if to.is_file() and to.stat().st_size == (src / name).stat().st_size and sha_file(to) == digest:
                        kept += 1
                        continue
                    wrote += put(src / name, to, digest)
                log("COPY_WRITTEN", part, "files", len(rows), "kept", kept, "bytes", wrote, "seconds", round(time.monotonic() - t, 1))
            sent[str(dst)] = {"from": str(src), "host": os.uname().nodename if hasattr(os, "uname") else "PC", "files": len(rows) - 2, "sha256sums_sha256": rows[-2][1], "receipt": rows[-1][0], "receipt_sha256": rows[-1][1]}
        except (ValueError, OSError, KeyError) as exc:
            bad += 1
            log("COPY_BAD", src, exc, ": report")
    Path(sent_path).write_text(json.dumps(sent, indent=1, sort_keys=True) + "\n")
    log("COPY_END", "bad" if bad else "ok", "folders", len(sent), "SENT", sha_file(sent_path))
    return 4 if bad else 0


def readback(pairs, sent_path, out_path):
    sent, bad, done = json.loads(Path(sent_path).read_text()), 0, 0
    for _, b in pairs:
        dst, want = Path(b), sent.get(b)
        if not want:
            continue
        part, t = dst.with_name(dst.name + ".copying"), time.monotonic()
        try:
            if part.exists() == dst.exists():
                raise ValueError("both or neither of <name>.copying and <name> exist")
            r = check_copy(part if part.exists() else dst)
            differ = [k for k in ("files", "sha256sums_sha256", "receipt", "receipt_sha256") if r[k] != want[k]]
            if differ:
                raise ValueError("not what 241 sent: " + ", ".join(differ))
            if part.exists():
                os.rename(part, dst)
            done += 1
            with open(out_path, "a") as f:
                f.write(json.dumps(dict(r, path=b, read_on=os.uname().nodename if hasattr(os, "uname") else "PC", made_on=want["host"], time=time.strftime("%Y-%m-%dT%H:%M:%S%z"), seconds=round(time.monotonic() - t, 1)), sort_keys=True) + "\n")
            log("READBACK_PASS", dst, "files", r["files"], "bytes", r["bytes"], "seconds", round(time.monotonic() - t, 1))
        except (ValueError, OSError, KeyError) as exc:
            bad += 1
            log("READBACK_BAD", dst, exc, ": report, not renamed")
    log("READBACK_END", "bad" if bad else "ok", "folders", done, "of", len(sent))
    return 4 if bad or done != len(sent) else 0


if __name__ == "__main__":
    lst = json.loads(Path(sys.argv[2]).read_text())
    sys.exit(copy(lst, sys.argv[3]) if sys.argv[1] == "copy" else readback(lst, sys.argv[3], sys.argv[4]))
