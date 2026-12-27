"""CL1154 section 2, on 139: reserves zero rows of seed 08 for 241 in the one claim table of 133 and 139, with the same exclusive files as claim_row.py (O_CREAT | O_EXCL).
usage: python3 -I -B reserve_rows.py HOME TABLE_SHA take TOKEN N      rows of 08 from the END of the table, N at most; a row somebody has is passed over, never taken over
       python3 -I -B reserve_rows.py HOME TABLE_SHA back TOKEN        gives rows of this TOKEN back: the claim file is renamed into HOME/claims_given_back (nothing is deleted)
TOKEN starts with "241-". take with the same token again (an answer lost on the way) gives the same rows and no further one beyond N. A STOP_ALL or another table
digest: refused. Prints RESERVED / PASSED_OVER / GIVEN_BACK per row and one last line RESERVE_END <number> <digest of the row list>."""
import hashlib
import os
import sys
import time
from pathlib import Path


def put(path, text):   # claim_row.py put(), the same flags
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        return False
    with os.fdopen(fd, "w") as f:
        f.write(text + "\n")
        f.flush()
        os.fsync(f.fileno())
    return True


def main(home, table_sha, what, token, n=0, say=print):
    home, claims = Path(home), Path(home) / "claims"
    raw = (home / "TABLE.txt").read_bytes()
    if hashlib.sha256(raw).hexdigest() != table_sha or not token.startswith("241-") or " " in token:
        return say("RESERVE_REFUSED the table digest differs or the token is not one of 241") or 3
    rows = [r for r in raw.decode().split("\n")[:-1] if r.startswith("zero 08 ")]
    path = lambda r: claims / r.replace(" ", "__")
    mine = lambda r: path(r).is_file() and path(r).read_text().split(" ")[0] == token
    got = [r for r in rows if mine(r)]
    if what == "back":
        (home / "claims_given_back").mkdir(exist_ok=True)
        for r in got:
            os.rename(path(r), home / "claims_given_back" / ("%s.%s" % (path(r).name, time.strftime("%Y%m%dT%H%M%S"))))
            say("GIVEN_BACK", r)
    else:
        if (home / "STOP_ALL").exists():
            return say("RESERVE_REFUSED STOP_ALL is written:", (home / "STOP_ALL").read_text().strip()[:300]) or 3
        claims.mkdir(exist_ok=True)
        for r in reversed(rows):
            if len(got) >= int(n):
                break
            if r in got:
                continue
            if put(path(r), "%s 241 %s" % (token, time.strftime("%Y-%m-%dT%H:%M:%S%z"))):
                got.append(r)
            else:
                say("PASSED_OVER", r, "|", path(r).read_text().strip())
    got = [r for r in rows if r in got]
    for r in got if what == "take" else []:
        say("RESERVED", r, "|", path(r).read_text().strip())
    say("RESERVE_END", len(got), hashlib.sha256("".join(r + "\n" for r in got).encode()).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:6]))
