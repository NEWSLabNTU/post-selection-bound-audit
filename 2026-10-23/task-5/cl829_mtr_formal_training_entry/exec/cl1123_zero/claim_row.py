"""CL1123/CL1124/CL1132: the one claim table of 133 and 139, on 139's disk. 139 runs this file directly, 133 through ssh.
usage: python3 -I -B claim_row.py take TOKEN HOST TABLE_SHA   |   claim_row.py stop HOST REASON..   |   claim_row.py show
take  prints one line: CLAIMED <row> | NONE_LEFT | STOPPED <reason> | CLAIM_REFUSED <why>. TOKEN is the host's n-th claim: asked again with the same token
      (an answer lost on the way) it gives the same row. One exclusive lock file per row (created with O_EXCL), so a row has one owner.
stop  writes the file STOP_ALL once: a property check failed, neither host takes a further row. Nothing is ever deleted or taken over."""
import hashlib
import os
import sys
import time
from pathlib import Path

H = Path(__file__).resolve().parent


def put(path, text):
    """True when this call made the file."""
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        return False
    with os.fdopen(fd, "w") as f:
        f.write(text + "\n")
        f.flush()
        os.fsync(f.fileno())
    return True


def take(token, host, table_sha, home=H):
    raw = (home / "TABLE.txt").read_bytes()
    if hashlib.sha256(raw).hexdigest() != table_sha:
        return "CLAIM_REFUSED the table digest differs"
    claims = home / "claims"
    claims.mkdir(exist_ok=True)
    rows = raw.decode().split("\n")[:-1]
    for row in rows:
        p = claims / row.replace(" ", "__")
        if p.is_file() and p.read_text().split(" ")[0] == token:
            return "CLAIMED " + row
    if (home / "STOP_ALL").exists():
        return "STOPPED " + (home / "STOP_ALL").read_text().strip()
    for row in rows:
        if put(claims / row.replace(" ", "__"), "%s %s %s" % (token, host, time.strftime("%Y-%m-%dT%H:%M:%S%z"))):
            return "CLAIMED " + row
    return "NONE_LEFT"


if __name__ == "__main__":
    if sys.argv[1] == "take":
        print(take(*sys.argv[2:5]), flush=True)
    elif sys.argv[1] == "stop":
        print("STOP_WRITTEN" if put(H / "STOP_ALL", "%s %s %s" % (sys.argv[2], time.strftime("%Y-%m-%dT%H:%M:%S%z"), " ".join(sys.argv[3:]))) else "STOP_EXISTS", flush=True)
    else:
        for p in sorted((H / "claims").glob("*")) if (H / "claims").is_dir() else []:
            print(p.name, p.read_text().strip(), flush=True)
        print("STOP_ALL", (H / "STOP_ALL").read_text().strip() if (H / "STOP_ALL").exists() else "none", flush=True)
