"""CL1191 section 3, on 241 in tmux: every minute the reading of read_move_241.sh goes to the NAS folder; a row list that 133 puts there goes to its place beside the run folder of seed 08, and its digest goes back as receipt.
usage: /usr/bin/python3 -I -B share_241.py CONF_241.json
A list is placed only when its digest fits, the check of seed 08 passed, the run still waits for rows with at least 5 min left and no list is there; placed once, never replaced. No card, no labels, no signal, deletes nothing.
Ends 0 one hour after the end of the run of seed 08 was seen (133 reads it in that time), 5 after LIMIT_S."""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nas_box as box

LIMIT_S, AFTER_S = 129_600, 3_600     # 36 h: three rounds of 8 h of the waiter, the check, 3 h of waiting for rows, and the rest as margin
say = lambda *a: print(time.strftime("%Y-%m-%dT%H:%M:%S%z"), *a, flush=True)
sha = lambda b: hashlib.sha256(b).hexdigest()


def waited(reading, run):
    """Seconds since the check of seed 08 passed, by the clock of this host."""
    t = next(x for x in run if " S08_CHECK_PASS " in x).split(" ")[0]
    return int(re.search(r"^NOW08 (\d+)", reading, re.M).group(1)) - datetime.strptime(t.replace("+08:00", "+0800"), "%Y-%m-%dT%H:%M:%S%z").timestamp()


def place(doc, reading, c):
    """The receipt line for a row list that fitted its digest."""
    f, run = Path(c["rows_file"]), [x[6:] for x in reading.splitlines() if x.startswith("RUN08 ")]
    if not f.exists():
        if not c.get("dry") and (not any(" S08_CHECK_PASS " in x for x in run) or any("RUN_241_S08_END" in x or " S08_ROWS_LIMIT " in x for x in run) or waited(reading, run) > c["rows_limit_s"] - 300):
            return "ROWS_LATE %s the run of seed 08 does not wait for rows" % sha(doc)
        part = f.with_name(f.name + ".part")
        part.write_bytes(doc)
        os.rename(part, f)
    there = sha(f.read_bytes())
    return ("ROWS_PLACED " if there == sha(doc) else "ROWS_OTHER ") + there


class Share:
    def __init__(self, c):
        self.c, self.nas, self.said, self.receipt = c, Path(c["nas"]), None, None

    def once(self, what):
        if what != self.said:
            say(what)
            self.said = what

    def turn(self):
        """One reading; True when the run of seed 08 is over."""
        r = subprocess.run(self.c["read_cmd"], input=Path(self.c["read_script"]).read_bytes(), capture_output=True, timeout=120)
        text = r.stdout.decode("utf-8", "replace").replace("\r", "")
        if "\nREAD_END " not in text:
            self.once("SH_READ_INCOMPLETE rc %d" % r.returncode)
            return False
        box.put(self.nas / "READ_241.txt", text.encode())
        doc = box.get(self.nas / "ROWS_S08.json")
        if doc is not None:
            line = place(doc, text, self.c)
            if line != self.receipt:
                say("SH_ROWS", line)
                self.receipt = line
            box.put(self.nas / "RECEIPT_241.txt", (line + "\n").encode())
        self.once("SH_PUBLISHED; row list " + ("seen" if doc is not None else "none"))
        return any(x.startswith("RUN08 RUN_241_S08_END") for x in text.splitlines())

    def main(self):
        t0, over = time.monotonic(), None
        say("SH_START pid", os.getpid(), "dry" if self.c.get("dry") else "real", self.nas)
        while time.monotonic() - t0 < self.c.get("limit_s", LIMIT_S):
            try:
                if self.turn():
                    over = over or time.monotonic()
            except (OSError, ValueError, subprocess.SubprocessError) as exc:
                self.once("SH_FAILED %s, next minute again" % type(exc).__name__)
            if over and time.monotonic() - over > self.c.get("after_s", AFTER_S):
                say("SH_END the run of seed 08 is over")
                return 0
            time.sleep(self.c.get("poll_s", 60))
        say("SH_LIMIT")
        return 5


if __name__ == "__main__":
    sys.exit(Share(json.loads(Path(sys.argv[1]).read_text())).main())
