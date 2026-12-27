set -eu
# CL1172 section 3, on 139, once, after the approval: takes the last eight free rows of seed 06 (the whole 3.0 m set) out of the claim table of the 80 shared rows for 241, with the table's own lock.
# Writes eight small claim files and nothing else; refuses when one of the eight is taken already or fewer than two other rows of seed 06 would stay free. Deletes nothing, no signal.
umask 077; P=/mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212; cd $P; echo "RESERVE_START $(date -Iseconds) $(hostname)"
for r in 06__amp3_3p0m__seg_0000_0750 06__amp3_3p0m__seg_0750_1500 06__amp3_3p0m__seg_1500_2250 06__amp3_3p0m__seg_2250_3000 06__amp3_3p0m__seg_5250_5858 06__amp3_3p0m__seg_4500_5250 06__amp3_3p0m__seg_3750_4500 06__amp3_3p0m__seg_3000_3750; do [ ! -e "claims/$r" ]; done; echo "before: $(ls claims | wc -l) claims"
python3 -I -B - $P d9d693d3355884687853fe93e99e97393449fe08e02480bbf30c5be2875a7af9 take 8 2 <<'PY'
"""CL1172 section 3: takes rows of seed 06 out of the claim table of the 80 shared noise rows for 241, on 139, or gives them back. The table, the lock and the claim files are those
of claim_r1.sh (one file per row, made with O_EXCL inside the same lock), so a row has one owner and the running queues of 133 and 139 see nothing new but taken rows.
usage: python3 -I -B reserve_06.py FOLDER TABLE_SHA256 show
       python3 -I -B reserve_06.py FOLDER TABLE_SHA256 take N MIN_LEFT       the LAST N free rows of seed 06; at least MIN_LEFT free rows of seed 06 stay for 133 and 139
       python3 -I -B reserve_06.py FOLDER TABLE_SHA256 give_back ROW [..]    ROW = 06__SET__SEGMENT; only claims of 241; the file is moved to claims_given_back, nothing is deleted
Prints one line of json. Exit 0 done, 3 refused and nothing changed."""
import fcntl
import hashlib
import json
import os
import sys
import time
from pathlib import Path


def rows_of(table):
    return ["__".join(x.split()) for x in table.read_text().splitlines() if x.strip()]


def main(home, want, what, *args):
    home = Path(home)
    table, claims = home / "SHARE_TABLE.txt", home / "claims"
    if hashlib.sha256(table.read_bytes()).hexdigest() != want or not claims.is_dir():
        return 3, {"refused": "table digest or claim folder"}
    with open(home / "claims.lock", "a") as lock:
        deadline = time.monotonic() + 30
        while True:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if time.monotonic() > deadline:
                    return 3, {"refused": "the claim table is busy"}
                time.sleep(.2)
        rows = rows_of(table)
        owner = {r: (claims / r).read_text().split() for r in rows if (claims / r).exists()}
        free = [r for r in rows if r not in owner and r.startswith("06__")]
        state = {"rows": len(rows), "claimed": len(owner), "free_of_06": free, "of_241": [r for r in rows if owner.get(r, ["", ""])[1:2] == ["241"]]}
        if what == "show":
            return 0, state
        stamp = time.strftime("%Y-%m-%dT%H:%M:%S%z")
        if what == "take":
            n, left = int(args[0]), int(args[1])
            if state["of_241"]:
                return 3, dict(state, refused="241 holds rows already")
            if n < 1 or len(free) < n + left:
                return 3, dict(state, refused="%d free rows of seed 06, %d asked and %d to stay" % (len(free), n, left))
            for k, r in enumerate(free[-n:], 1):
                with os.fdopen(os.open(claims / r, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "w") as f:
                    f.write("241-%d 241 %s\n" % (k, stamp))
                    f.flush()
                    os.fsync(f.fileno())
            return 0, {"rows": [r.split("__") for r in free[-n:]], "free_of_06_left": free[:-n], "table_sha256": want, "time": stamp, "hostname": os.uname().nodename}
        if what == "give_back":
            if not args or any(owner.get(r, ["", ""])[1:2] != ["241"] for r in args):
                return 3, dict(state, refused="not a row of 241")
            back = home / "claims_given_back"
            back.mkdir(exist_ok=True, mode=0o700)
            for r in args:
                if (back / r).exists():
                    return 3, dict(state, refused="%s was given back before" % r)
            for r in args:
                os.rename(claims / r, back / r)
            return 0, {"given_back": list(args), "time": stamp}
        return 3, {"refused": "show, take or give_back"}


if __name__ == "__main__":
    rc, out = main(*sys.argv[1:])
    print("RESERVE_06", json.dumps(out, sort_keys=True), flush=True)
    sys.exit(rc)
PY
for r in 06__amp3_3p0m__seg_0000_0750 06__amp3_3p0m__seg_0750_1500 06__amp3_3p0m__seg_1500_2250 06__amp3_3p0m__seg_2250_3000 06__amp3_3p0m__seg_5250_5858 06__amp3_3p0m__seg_4500_5250 06__amp3_3p0m__seg_3750_4500 06__amp3_3p0m__seg_3000_3750; do grep -q '^241-[1-8] 241 ' "claims/$r"; done; echo "RESERVED_ALL_EIGHT after: $(ls claims | wc -l) claims $(date -Iseconds)"
