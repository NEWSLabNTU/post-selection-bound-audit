"""On 133, inside tmux: copies what 139 finished and checked (zero segments, order ledgers, certificate twins) to the NAS.
usage: python3 -I -B pull_139.py CONFIG.json     One listing connection per look, every PULL_S seconds. A folder is copied when its receipt exists on 139:
to <name>.copying, every file against its SHA256SUMS.txt, number of files, then renamed; one line per folder in NAS_COPIES.jsonl. Deletes nothing.
Ends when the queue of 139 has ended (ZQ_DONE or ZQ_STOP) and nothing is left to copy."""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

RECEIPTS = {"SEG_VERIFIED.json", "ORDER_VERIFIED.json", "ORDERCERT_VERIFIED.json"}
SKIP = RECEIPTS | {"SHA256SUMS.txt"}


def log(*a):
    print(time.strftime("%Y-%m-%dT%H:%M:%S%z"), *a, flush=True)


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def wanted(c):
    """folder on 139 -> folder on the NAS"""
    out = {}
    for s in c["zero139"]:
        for lo in range(0, 5858, 750):
            n = "zero/seg_%04d_%04d" % (lo, min(lo + 750, 5858))
            out["%s/%s" % (c["zero139"][s], n)] = Path(c["zero"][s]) / n
        out[c["order139"][s] + "/ledger"] = Path(c["order"][s]) / "ledger"
        out[c["ordercert139"][s] + "/ledger"] = Path(c["ordercert"][s]) / "ledger"
    return out


def check_copy(d):
    """Files, bytes and the digest of SHA256SUMS.txt of a complete, correct copy; raises ValueError otherwise."""
    lines = [x.split("  ", 1) for x in (d / "SHA256SUMS.txt").read_text().splitlines()]
    files = {p.relative_to(d).as_posix(): p for p in d.rglob("*") if p.is_file() and p.name not in SKIP}
    if {n for _, n in lines} != set(files) or len(lines) != len(files):
        raise ValueError("files on the copy and in SHA256SUMS.txt differ")
    for digest, n in lines:
        if sha_file(files[n]) != digest:
            raise ValueError("digest of " + n)
    receipt = [p for p in d.iterdir() if p.name in RECEIPTS]
    if len(receipt) != 1 or json.loads(receipt[0].read_text())["sha256sums_sha256"] != sha_file(d / "SHA256SUMS.txt"):
        raise ValueError("receipt")
    return {"files": len(files), "bytes": sum(p.stat().st_size for p in files.values()), "sha256sums_sha256": sha_file(d / "SHA256SUMS.txt"), "receipt": receipt[0].name, "receipt_sha256": sha_file(receipt[0])}


def copy(c, src, dst):
    part = dst.with_name(dst.name + ".copying")
    if part.exists():
        raise ValueError("an earlier %s exists" % part.name)
    part.mkdir(parents=True)
    a = subprocess.Popen(c["ssh139"] + ["tar -C %s -cf - ." % src], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
    b = subprocess.run(["tar", "-C", str(part), "--no-same-owner", "--no-same-permissions", "-xf", "-"], stdin=a.stdout)
    a.stdout.close()
    if a.wait() != 0 or b.returncode != 0:
        raise ValueError("tar or connection rc %d %d" % (a.returncode, b.returncode))
    r = check_copy(part)
    os.rename(part, dst)
    return r


def main():
    c = json.loads(Path(sys.argv[1]).read_text())
    home, want, bad = Path(c["home"]), wanted(c), {}
    log("PULL_START pid", os.getpid(), "folders", len(want))
    while True:
        cmd = "ls -d %s 2>/dev/null; grep -hE ' ZQ_(DONE|STOP) ' %s | tail -n 1" % (" ".join("%s/*_VERIFIED.json" % s for s in want), c["queue_log139"])
        try:
            r = subprocess.run(c["ssh139"] + [cmd], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=120)
            lines = r.stdout.splitlines() if r.returncode != 255 else None
        except subprocess.TimeoutExpired:
            lines = None
        if lines is not None:
            ended, left = [x for x in lines if " ZQ_" in x], 0
            for src in sorted({x.rsplit("/", 1)[0] for x in lines if x.startswith("/")}):
                dst = want.get(src)
                if dst is None or dst.exists() or src in bad:
                    continue
                try:
                    log("PULL_COPY", src)
                    got = copy(c, src, dst)
                    with open(home / "NAS_COPIES.jsonl", "a") as f:
                        f.write(json.dumps({"from": "139:" + src, "to": str(dst), "time": time.strftime("%Y-%m-%dT%H:%M:%S%z"), **got}, sort_keys=True) + "\n")
                    log("PULL_PLACED", dst, got["files"], got["bytes"])
                except (ValueError, OSError) as exc:
                    bad[src] = str(exc)
                    left += 1
                    log("PULL_BAD", src, exc, ": report")
            if ended and not left:
                return log("PULL_DONE bad", json.dumps(bad), "139:", ended[-1])
        time.sleep(c.get("pull_s", 600))


if __name__ == "__main__":
    main()
