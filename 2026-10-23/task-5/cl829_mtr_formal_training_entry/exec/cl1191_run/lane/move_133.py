"""CL1191 section 3, on 133 in tmux: the move of zero rows of seed 08 to 241, without the PC. The order of the steps is Mover.go() of move_s08.py, unchanged; move_count.py and reserve_rows.py are unchanged.
Only the ways differ: the reading of 241 comes from the NAS (share_241.py puts it there every minute), 133 reads itself, 139 is reached with the key 133 uses for its claims, the row list goes to the NAS.
usage: /usr/bin/python3 -I -B move_133.py CONF_133.json [dry]
Rows are taken only when all of this holds: the check of seed 08 passed on 241 and its run waits for rows; all eight segments of seed 06 are marked as done; at least 30 min of the 3 h are left;
the reading of 241 changed within the last 5 min (seen with this host's own clock; the first reading after a start never counts). Started again after an interruption: the same token gives the same rows.
Rows go back only when the wait on 241 ended by its limit, no row was claimed there and no list was placed there. Ends with M3_END and 0 the receipt fits ; 2 rows given back ; 3 or 4 report ; 5 limit."""
import hashlib
import json
import re
import sys
import time
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import move_count as M
import move_s08 as V
import nas_box as box

FRESH_S, LIMIT_S = 300, 129_600     # 36 h, as share_241.py
say = lambda *a: print(time.strftime("%Y-%m-%dT%H:%M:%S%z"), *a, flush=True)
sha = lambda b: hashlib.sha256(b).hexdigest()


class Reading:
    """The newest reading of 241 and how long this host has seen it unchanged."""
    def __init__(self, path, fresh_s):
        self.path, self.fresh_s, self.key, self.seen, self.changes = path, fresh_s, None, 0.0, 0

    def get(self):
        """(text, seconds) or (None, why)"""
        b = box.get(self.path)
        if b is not None and sha(b) != self.key:
            self.key, self.seen, self.changes, self.text = sha(b), time.monotonic(), self.changes + 1, b.decode("utf-8", "replace")
        age = time.monotonic() - self.seen
        if self.changes < 2 or age > self.fresh_s:
            return None, "no reading of 241 that changed within %d s" % self.fresh_s
        return self.text, age


def eight(text):
    return len({x.split(" zero 06 ")[1].strip() for x in text.splitlines() if x.startswith("DONE06 ")})


def state(text, limit_s, age=0.0):
    """(word, why) from one reading of 241."""
    run, wait = ([x[len(k):] for x in text.splitlines() if x.startswith(k)] for k in ("RUN08 ", "WAIT08 "))
    placed = any(x.startswith("ROWS08 ") for x in text.splitlines())
    if any("S08_CHECK_NOT_PASSED" in x for x in run):
        return "REPORT", "the 32-window check of seed 08 did not pass"
    if any("RUN_241_S08_END" in x for x in run):
        if any(" S08_ROWS_LIMIT " in x for x in run) and not any(" ZQ_CLAIMED " in x for x in run) and not placed:
            return "BACK", "the wait on 241 reached its limit, no list was placed, no row claimed"
        return "REPORT", "the run of seed 08 is over: " + run[-1]
    if any(re.search(r" W_ROUNDS_END round \d rc [35]$", x) for x in wait):
        return "REPORT", "the waiter of seed 08 gave up: " + wait[-1]
    ok = [x for x in run if " S08_CHECK_PASS " in x]
    if not ok:
        return "WAIT", "the check of seed 08 has not passed yet"
    if placed or any(" S08_ROWS " in x for x in run):
        return "PLACED", "a row list is on 241"
    if not re.search("S08_WAITS_FOR_ROWS|S08_CHECK_PASS", run[-1]):
        return "WAIT", "the run of seed 08 does not wait for rows: " + run[-1][:200]
    now = int(re.search(r"^NOW08 (\d+)", text, re.M).group(1))
    if now - M.ts(ok[0].split(" ")[0]) + age > limit_s - 1800:
        return "LATE", "less than 30 min are left of the wait on 241: no row is taken"
    if eight(text) != 8:
        return "WAIT", "%d of 8 segments of seed 06 are done" % eight(text)
    return "MOVE", "the check passed, the run waits, 8 of 8 segments of seed 06 are done"


class NasMover(V.Mover):
    """move_s08.Mover with the two ways to 241 replaced."""
    reading = None

    def call(self, host, name, data, remote=None):
        if host != "241":
            return super().call(host, name, data, remote)
        self.k += 1
        if name == "read":
            text, why = self.reading.get()
            if text is None or state(text, self.c["rows_limit_s"], why)[0] != "MOVE":
                text = ""                      # no answer: asked again, then End(6)
        elif name == "rows":
            doc = (self.rec / "ROWS_S08.json").read_bytes()
            assert doc in data
            box.put(Path(self.c["nas"]) / "ROWS_S08.json", doc)
            say("M3_LIST_ON_NAS", sha(doc))
            text = wait_receipt(self.c, sha(doc))
        else:
            raise ValueError(name)
        (self.rec / ("%02d_241_%s.txt" % (self.k, name))).write_bytes(text.encode())
        return text


def receipt(c):
    b = box.get(Path(c["nas"]) / "RECEIPT_241.txt")
    return b.decode().strip() if b else ""


def wait_receipt(c, want):
    """The receipt line for this very list; "" when none came in the time."""
    t = time.monotonic()
    while time.monotonic() - t < c.get("receipt_s", 240):
        r = receipt(c)
        if r.startswith("ROWS_OTHER ") or r.split(" ")[:2] == ["ROWS_PLACED", want]:
            return r.replace("ROWS_OTHER", "ROWS_PLACED") + "\n"       # another digest: go() ends with 3
        time.sleep(c.get("poll_s", 60) / 4)
    return ""


def end(rc, *why):
    say("M3_END", rc, *why)
    return rc


def main(c, rec):
    t0, said, k, nas = time.monotonic(), None, 0, Path(c["nas"])
    say("M3_START", c["token"], nas)
    NasMover.reading = Reading(nas / "READ_241.txt", c.get("fresh_s", FRESH_S))
    while time.monotonic() - t0 < c.get("limit_s", LIMIT_S):
        nap = c.get("poll_s", 60)
        try:
            text, age = NasMover.reading.get()
            word, why = ("WAIT", age) if text is None else state(text, c["rows_limit_s"], age)
            sent = box.get(nas / "ROWS_S08.json")
            if (word, why) != said:
                say("M3_LOOK", word, "|", why, "| list on the NAS:", sha(sent) if sent else "none")
                said = (word, why)
            if word == "REPORT":
                return end(3, why, ": report")
            k += 1
            if word == "BACK":
                m = NasMover(c, rec / ("back_%s_%02d" % (time.strftime("%H%M%S"), k)))
                return end(2, "given back: %d" % len(m.reserve("back", 0)), "|", why, ": report")
            if sent and word in ("MOVE", "PLACED", "LATE"):       # a start after an interruption, or the receipt came late
                r = receipt(c)
                if r.split(" ")[:2] == ["ROWS_PLACED", sha(sent)]:
                    return end(0, "the list is on 241:", r)
                if r.startswith("ROWS_OTHER "):
                    return end(3, "241 holds another row list", r, ": report")
            elif word == "PLACED":
                return end(3, "a list is on 241 that this program did not send : report")
            elif word == "MOVE":
                try:
                    NasMover(c, rec / ("go_%s_%02d" % (time.strftime("%H%M%S"), k))).go()
                except V.End as e:
                    if e.code == 0:
                        return end(0, "rows sent, the receipt fits")
                    if e.code != 6:
                        return end(e.code, "see MOVE_END above : report")
                    nap = c.get("again_s", 300)
        except (OSError, ValueError, AttributeError, V.subprocess.SubprocessError) as exc:
            say("M3_FAILED", type(exc).__name__, str(exc)[:200], ": next look again")
        time.sleep(nap)
    return end(5, "limit reached : report")


def dry(c, rec):
    """Through all three real machines without taking a row: fresh reading from the NAS, the own logs, the tables on 139, the count, and a false list there and back."""
    r, t = Reading(Path(c["nas"]) / "READ_241.txt", FRESH_S), time.monotonic()
    while r.get()[0] is None and time.monotonic() - t < 400:
        time.sleep(5)
    text, age = r.get()
    if text is None:
        return end(5, "DRY", age)
    say("DRY_READ_241 bytes", len(text), "unchanged for %.0f s" % age, "| state:", *state(text, c["rows_limit_s"], age), "| done of 06:", eight(text))
    m = V.Mover(c, rec / time.strftime("dry_%H%M%S"))
    t133, t139 = m.read("133"), m.read("139")
    p = M.parse(t139)
    say("DRY_READ_133 lines", len(t133.splitlines()), "| DRY_READ_139 table fits", ("TABLE_SHA " + c["table_sha"]) in t139, "rows", len(p["ZERO_ROW"]), "claims", len(p["ZERO_CLAIM"]), "share claims", len(p["SHARE_CLAIM"]), "STOP_ALL", *p["STOP_ALL"])
    say("DRY_COUNT", *M.main(M.parse(text), M.parse(t133), p))
    doc = (json.dumps({"rows": [], "claims": {}, "note": "false list of the dry run", "at": time.time()}) + "\n").encode()
    box.put(Path(c["nas"]) / "ROWS_S08.json", doc)
    say("DRY_LIST_ON_NAS", sha(doc))
    got = wait_receipt(c, sha(doc)).split()
    say("DRY_RECEIPT", *got)
    return end(0 if got[:2] == ["ROWS_PLACED", sha(doc)] else 5, "DRY")


if __name__ == "__main__":
    conf = json.loads(Path(sys.argv[1]).read_text())
    sys.exit((dry if sys.argv[2:] == ["dry"] else main)(conf, Path(conf["rec"])))
