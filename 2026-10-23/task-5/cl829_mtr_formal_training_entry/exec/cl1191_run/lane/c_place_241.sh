set -eu
# 241, CL1191 section 3: places the program that hands the readings to 133 through the NAS, and starts its dry run (ends by itself after 7 min). No card, no labels, deletes nothing
umask 077; mkdir /home/thsxw/mtr_formal_241/cl1138_gpu1/s08_share; cd /home/thsxw/mtr_formal_241/cl1138_gpu1/s08_share; mkdir dry; mkdir /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_move_20261214; mkdir /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_move_20261214/dry; echo "PLACE $(date -Iseconds)"
cat > nas_box.py <<'FILEEND'
"""CL1191 section 3: one small file handed from one server to the other through the NAS. First line "BOX1 <sha256> <bytes>", then the content. It is written under another name, read back, then renamed,
so a half-written file never has the final name; what does not fit its own first line is no file (None)."""
import hashlib
import os
from pathlib import Path


def put(path, body):
    path, data = Path(path), b"BOX1 %s %d\n" % (hashlib.sha256(body).hexdigest().encode(), len(body)) + body
    part = path.with_name(path.name + ".part")
    with open(part, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    if part.read_bytes() != data:
        raise OSError("the part file reads back differently: %s" % part)
    os.replace(part, path)


def get(path):
    try:
        raw = Path(path).read_bytes()
    except OSError:
        return None
    head, _, body = raw.partition(b"\n")
    w = head.split(b" ")
    return body if len(w) == 3 and w[0] == b"BOX1" and w[1].decode("ascii", "replace") == hashlib.sha256(body).hexdigest() and w[2] == b"%d" % len(body) else None
FILEEND
[ "$(sha256sum < nas_box.py | cut -d' ' -f1)" = 7fc994803d59dbec99611d9d421587a8b27bccdc0372e4c9c5ab23032f5007e2 ]
cat > share_241.py <<'FILEEND'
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
FILEEND
[ "$(sha256sum < share_241.py | cut -d' ' -f1)" = e3fecadc2a37a5981bb012b1b5ab7adaee664652aea594726609cea425d2e4d1 ]
cat > read_move_241.sh <<'FILEEND'
# CL1154 section 2, reading only, on 241: the finished run of seed 06 (its times) and the state of the run of seed 08.
R=/home/thsxw/mtr_formal_241/cl1138_gpu1
[ -f $R/run_s06/queue.log ] && grep -E ' ZQ_(CLAIMED|NO_ROW|DONE|STOP) |^RUN_241_END' $R/run_s06/queue.log | cut -c1-300 | sed 's/^/ZQ /'
for w in gpu0 gpu1b; do [ -f $R/run_s06_$w/queue.log ] && grep -E ' ZQ_(CLAIMED|NO_ROW|DONE|STOP) |^RUN_241_' $R/run_s06_$w/queue.log | cut -c1-300 | sed "s/^/ZQ_$w /"; done
for w in "" _gpu0 _gpu1b; do D=$R/run_s06$w; [ -f $D/queue.log ] || continue
  grep -E ' ZQ_(STEP|STEP_END) 06_seg_[0-9]+_[0-9]+ ' $D/queue.log | cut -c1-110 | sed "s#^#STEP06 run_s06$w #"; grep -E ' ZQ_ROW_DONE zero 06 ' $D/queue.log | sed 's/^/DONE06 /'
  for l in $D/logs/06_seg_[0-9]*_[0-9][0-9].log; do case "$l" in *hostcheck*) ;; *) [ -f "$l" ] && grep '^NOISE_END ' "$l" | tail -n 1 | sed "s#^#NEND06 run_s06$w $(basename "$l") #" ;; esac; done; done
[ -f $R/s08/wait.log ] && tail -n 5 $R/s08/wait.log | cut -c1-400 | sed 's/^/WAIT08 /'
[ -f $R/s08/run_s08/queue.log ] && cut -c1-500 $R/s08/run_s08/queue.log | sed 's/^/RUN08 /'
[ -f $R/s08/ROWS_S08.json ] && echo "ROWS08 $(sha256sum < $R/s08/ROWS_S08.json | cut -d' ' -f1)"
echo "NOW08 $(date +%s)"; echo "READ_END $(date -Iseconds)"
FILEEND
[ "$(sha256sum < read_move_241.sh | cut -d' ' -f1)" = aa449dcb4ea71329757de9650d48a2188bc61fbe526b98d286aeefd775337216 ]
cat > CONF_241.json <<'FILEEND'
{
 "nas": "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_move_20261214",
 "read_cmd": [
  "bash",
  "--noprofile",
  "--norc",
  "-s"
 ],
 "read_script": "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08_share/read_move_241.sh",
 "rows_file": "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08/ROWS_S08.json",
 "rows_limit_s": 10800
}
FILEEND
[ "$(sha256sum < CONF_241.json | cut -d' ' -f1)" = 44e51e10e366ec981d449a3ca4365ae87ad23ee8e365d5568d066c05ce655d81 ]
cat > CONF_241_DRY.json <<'FILEEND'
{
 "dry": true,
 "limit_s": 420,
 "nas": "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_move_20261214/dry",
 "poll_s": 15,
 "read_cmd": [
  "bash",
  "--noprofile",
  "--norc",
  "-s"
 ],
 "read_script": "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08_share/read_move_241.sh",
 "rows_file": "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08_share/dry/ROWS_DRY.json",
 "rows_limit_s": 10800
}
FILEEND
[ "$(sha256sum < CONF_241_DRY.json | cut -d' ' -f1)" = b949efdf998a874e80ed8db67500955b8507fdc70c8bfc78bd68bcb47574b747 ]
echo DIGESTS_OK 5
tmux new-session -d -s mtr08_share_dry -c /home/thsxw/mtr_formal_241/cl1138_gpu1/s08_share '/usr/bin/python3 -I -B share_241.py CONF_241_DRY.json 2>&1 | tee dry.log'
sleep 20; cat dry.log; ls -l --time-style=full-iso /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_move_20261214/dry; echo "PLACE_END $(date -Iseconds)"
