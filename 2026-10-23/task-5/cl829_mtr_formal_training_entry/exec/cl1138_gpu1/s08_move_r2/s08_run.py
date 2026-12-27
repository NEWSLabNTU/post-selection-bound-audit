"""CL1154 section 2, on 241 GPU1 inside tmux, started by wait_241_s08.py through run_241_s08.sh: zero segments of seed 08.
usage: python3 -I -B s08_run.py CONFIG_241_S08.json
  1 the 32-window zero check of this card for seed 08 (H-1: zero32.py against the formal ledger, then host_check.py; Queue.host_check() unchanged).
    Not bitwise equal: S08_CHECK_NOT_PASSED, exit 4. No row of the table on 139 has been asked for at that point.
  2 S08_CHECK_PASS, then it waits for the file ROWS_S08.json beside the run folder (sent from the PC after the rows were reserved on 139, at most ROWS_LIMIT_S).
    No rows in it: S08_NO_ROWS, exit 0, nothing is started. A row that is not one of move_rows, a row twice, a row without its claim text of 241: refused, exit 3.
  3 writes these rows as its own TABLE.txt and runs zero_queue.py's Queue over them: before every segment the receipt of step 1 is held against this card and the environment again.
A failed property stops this host only; the table of 139 is not reachable from here. Deletes nothing, signals nothing, no labels, no scoring."""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import zero_queue as Q


def rows_of(raw, allowed):
    """The rows of ROWS_S08.json, or a ValueError with the reason."""
    d = json.loads(raw)
    rows = d["rows"]
    if len(set(rows)) != len(rows) or not set(rows) <= set(allowed):
        raise ValueError("a row is twice or not one of the rows of this host: %s" % rows)
    if any(d["claims"].get(r, "").split(" ")[1:2] != ["241"] or not d["claims"][r].startswith("241-") for r in rows):
        raise ValueError("a row has no claim text of 241")
    return [r for r in allowed if r in rows]


def main(c, queue=Q.Queue):
    q, s, work = queue("241", c), c["move_seed"], Path(c["work"])
    q.log("ZQ_START host 241 pid", os.getpid())
    folder = Path(c["order"][s])
    folder.mkdir(parents=True, exist_ok=True)
    try:
        receipt = q.host_check(s, "formal", folder)
    except Q.Stop as exc:
        q.log("S08_CHECK_NOT_PASSED", str(exc)[:700], ": no row is asked for, stop and report")
        return 4
    q.log("S08_CHECK_PASS", receipt, hashlib.sha256(receipt.read_bytes()).hexdigest())
    t0, p = time.monotonic(), Path(c["rows_file"])
    while not p.exists():
        if time.monotonic() - t0 > c["rows_limit_s"]:
            q.log("S08_ROWS_LIMIT no row list came in %d s, nothing was started: report" % c["rows_limit_s"])
            return 5
        q.every("S08_WAITS_FOR_ROWS", p)
        q.sleep(c.get("poll_s", 10))
    raw = p.read_bytes()
    try:
        rows = rows_of(raw, c["move_rows"])
    except (ValueError, KeyError, TypeError, AttributeError) as exc:
        q.log("S08_ROWS_REFUSED", exc, ": report")
        return 3
    q.log("S08_ROWS", hashlib.sha256(raw).hexdigest(), rows)
    if not rows:
        q.log("S08_NO_ROWS nothing is started")
        return 0
    table = "".join(r + "\n" for r in rows).encode()
    (work / "TABLE.txt").write_bytes(table)
    return queue("241", dict(c, table_sha=hashlib.sha256(table).hexdigest())).main()


if __name__ == "__main__":
    sys.exit(main(json.loads(Path(sys.argv[1]).read_text())))
