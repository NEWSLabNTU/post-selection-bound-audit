set -eu
# 133, CL1191 section 3: places the program of the move and runs it dry: no row is taken. No card, no labels, deletes nothing
umask 077; mkdir /var/tmp/thsxw_mtr08_move_133_20261214; cd /var/tmp/thsxw_mtr08_move_133_20261214; echo "PLACE $(date -Iseconds)"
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
cat > move_133.py <<'FILEEND'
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
FILEEND
[ "$(sha256sum < move_133.py | cut -d' ' -f1)" = 4a524a88263795c92aa7d7dcedac5c6abdb872a6f0420f0b5fc05dc0244e40bb ]
cat > move_s08.py <<'FILEEND'
"""CL1154 section 2, on the PC, started by hand after 241 wrote S08_CHECK_PASS: reads, counts with the formula, reserves on 139, sends the rows to 241. Every answer is kept.
usage: python -I -B move_s08.py CONF.json NEW_RECORD_FOLDER [back]
  1 reads 241. Goes on only when the 32-window check of seed 08 passed there and the run waits for its rows with at least 30 min left.
  2 reads 133 and 139 (read_move_*.sh), N = move_count.py. Rows that carry the token of 241 already (an earlier, interrupted call): they are used, nothing is counted again.
  3 N > 0: reserve_rows.py on 139 takes N rows at most; a row another host has is not obtained. No answer: asked again with the same token, which gives the same rows.
  4 sends ROWS_S08.json to 241 (also when it holds no row: then the run there ends and nothing is started) and compares the digest 241 read back.
back: only when the run on 241 is over and never claimed a row: the reserved rows are given back to the table (claim files renamed, nothing deleted).
Exit 0 done; 3 not the moment, or refused; 4 the check on 241 did not pass; 6 an answer is missing: call again (safe) or report."""
import hashlib
import json
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import move_count as M

sha = lambda raw: hashlib.sha256(raw).hexdigest()


class End(SystemExit):
    def __init__(self, rc, *why):
        print("MOVE_END", rc, *why, flush=True)
        super().__init__(rc)


class Mover:
    def __init__(self, conf, rec):
        self.c, self.rec, self.k = conf, rec, 0
        rec.mkdir(parents=True)

    def call(self, host, name, data, remote=None):
        """One connection; the answer is stored as it came. 241 goes through ssh_log.py, 133 and 139 through ssh.exe."""
        self.k += 1
        if host == "241":
            f = self.rec / ("%02d_241_%s.sh" % (self.k, name))
            f.write_bytes(data)
            cmd, data = self.c["cmd241"] + ["--script", str(f), "--timeout", "120"], None
        else:
            cmd = self.c["cmd" + host] + [remote or "bash -s"]
        try:
            r = subprocess.run(cmd, input=data, capture_output=True, timeout=180, stdin=None if data is not None else subprocess.DEVNULL)
            out = r.stdout + r.stderr
        except subprocess.TimeoutExpired:
            out = b"TIMEOUT"
        (self.rec / ("%02d_%s_%s.txt" % (self.k, host, name))).write_bytes(out)
        time.sleep(self.c.get("gap_s", 20))
        return out.decode("utf-8", "replace").replace("\r", "")

    def read(self, host):
        for _ in range(self.c.get("tries", 4)):
            t = self.call(host, "read", (H / ("read_move_%s.sh" % host)).read_bytes())
            if re.search(r"^READ_END ", t, re.M):
                return t
            time.sleep(self.c.get("retry_s", 60))
        raise End(6, host, "did not answer")

    def run08(self, t):
        """(lines of the run of seed 08 on 241, seconds since its check passed)"""
        lines = [x[6:] for x in t.splitlines() if x.startswith("RUN08 ")]
        ok = [x for x in lines if " S08_CHECK_PASS " in x]
        now = int(re.search(r"^NOW08 (\d+)", t, re.M).group(1))
        return lines, now - M.ts(ok[0].split(" ")[0]) if ok else None

    def reserve(self, what, n):
        remote = " ".join(["/usr/bin/python3", "-I", "-B", "-", self.c["home139"], self.c["table_sha"], what, self.c["token"]] + ([str(n)] if what == "take" else []))
        for _ in range(self.c.get("tries", 4)):
            t = self.call("139", what, (H / "reserve_rows.py").read_bytes(), remote)
            if "RESERVE_REFUSED" in t:
                raise End(3, t.strip().splitlines()[-1])
            m = re.search(r"^RESERVE_END (\d+) ([0-9a-f]{64})", t, re.M)
            if m:
                word = "RESERVED " if what == "take" else "GIVEN_BACK "
                rows = [x[len(word):].split(" | ") for x in t.splitlines() if x.startswith(word)]
                if len(rows) != int(m.group(1)) or sha("".join(r[0] + "\n" for r in rows).encode()) != m.group(2):
                    raise End(3, "the answer of reserve_rows.py does not fit its own digest")
                print("\n".join(x for x in t.splitlines() if re.match("RESERVED|PASSED_OVER|GIVEN_BACK|RESERVE_END", x)), flush=True)
                return {r[0]: (r[1] if len(r) > 1 else "") for r in rows}
            time.sleep(self.c.get("retry_s", 60))
        raise End(6, "139 did not answer: call again, the same token gives the same rows")

    def go(self):
        t241 = self.read("241")
        lines, age = self.run08(t241)
        if any("S08_CHECK_NOT_PASSED" in x for x in lines):
            raise End(4, "the 32-window check of seed 08 on 241 did not pass: no row is taken; report")
        if age is None or not lines or not re.search("S08_WAITS_FOR_ROWS|S08_CHECK_PASS", lines[-1]):
            raise End(3, "241 does not wait for rows:", lines[-1] if lines else "no run of seed 08")
        if age > self.c["rows_limit_s"] - 1800:
            raise End(3, "less than 30 min are left of the wait on 241: no row is taken")
        t133, t139 = self.read("133"), self.read("139")
        if re.search(r"^TABLE_SHA (\S+)", t139, re.M).group(1) != self.c["table_sha"]:
            raise End(3, "another claim table on 139")
        held = [x for x in M.parse(t139)["ZERO_CLAIM"] if x.split(" ")[1] == self.c["token"]]
        if held:
            n, why = len(held), "rows reserved by an earlier call"
        else:
            n, why = M.main(M.parse(t241), M.parse(t133), M.parse(t139))
        print("MOVE_COUNT", n, "|", why, flush=True)
        claims = self.reserve("take", n) if n else {}
        doc = (json.dumps({"rows": sorted(claims, key=lambda r: int(r.split(" ")[2])), "claims": claims, "count": n, "why": why, "token": self.c["token"]}, indent=1, sort_keys=True) + "\n").encode()
        (self.rec / "ROWS_S08.json").write_bytes(doc)
        script = ("set -eu\n# CL1154 section 2: the rows reserved on 139 for 241, put beside the run folder of seed 08. An equal file that is there already is left alone.\numask 077\n"
                  "F=%s; if [ ! -e \"$F\" ]; then cat > \"$F.part\" <<'ROWS'\n%sROWS\nmv -n \"$F.part\" \"$F\"; fi\necho \"ROWS_PLACED $(sha256sum < \"$F\" | cut -d' ' -f1) $(date -Iseconds)\"\n" % (self.c["rows_file"], doc.decode())).encode()
        for _ in range(self.c.get("tries", 4)):
            m = re.search(r"^ROWS_PLACED ([0-9a-f]{64})", self.call("241", "rows", script), re.M)
            if m:
                if m.group(1) != sha(doc):
                    raise End(3, "241 holds another row list: report")
                raise End(0, "rows sent to 241: %d" % len(claims), " ; ".join(sorted(claims)))
            time.sleep(self.c.get("retry_s", 60))
        raise End(6, "241 did not confirm the rows: call again with a new record folder (the same rows), or report; nothing is given back")

    def back(self):
        lines, _ = self.run08(self.read("241"))
        if not any("RUN_241_S08_END" in x for x in lines) or any(" ZQ_CLAIMED " in x for x in lines):
            raise End(3, "the run on 241 is not over, or it claimed a row: nothing is given back")
        raise End(0, "given back: %d" % len(self.reserve("back", 0)))


if __name__ == "__main__":
    m = Mover(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), Path(sys.argv[2]))
    m.back() if sys.argv[3:] == ["back"] else m.go()
FILEEND
[ "$(sha256sum < move_s08.py | cut -d' ' -f1)" = b3eafad5e5536c3d34f29ffc8edcb6db736a746a7d94f2c82748b5d2c0bf9051 ]
cat > move_count.py <<'FILEEND'
"""CL1154 section 2: how many zero segments of seed 08 go to 241 GPU1. One formula, no judgement; reads three stored readings (read_move_*.sh), computes nothing else.

    N = the largest n in 1..f with   A + Z(n)/u  <=  (W - Z(n))/(v133 + v139) + O*k/2 ,      N = 0 when there is none

  Z(n)  forward passes of the last n free segments of 08 (arm V + arm R; the same windows as in seed 06, so the same numbers)      f  how many of 08's rows are free
  u     the SLOWEST of the eight segments of seed 06 measured on 241: passes / seconds of its computing steps (CL1190: program start to program end;
        a segment computed in several goes: all its goes added, passes and seconds; pauses, checks and the next start are not in it)
  v133, v139   the FASTEST segment of each host among its last eight computed ones (rows_per_s of SQ_COMPUTED, or passes / seconds of a zero segment)
  W     passes of every row of the two tables (80 noise rows, 16 zero rows) that nobody has claimed yet; rows being computed count as nothing
  k     order rows not claimed yet      O  seconds of one order row: the smaller of 5400 s (low end of the delivered table) and what row "order 06" took on 241
  A     900 s for reserving, sending the rows and the first check of the card
Right side: the earliest moment 133 and 139 can be through if all rows but the last n are theirs. So 241 is through no later than they are, and since the removed
rows are the last of the table, the rows before them are not moved: the end with N > 0 is never later than the end with N = 0 at these speeds. A slow 241 gives 0.
Seed 06 runs on 241 in three work folders (CL1166): each has its own log, the steps of a segment are read in the log of the folder that computed it.
A missing number (a host without a computed segment, fewer than eight segments of 06, no end mark "RUN_241_END rc 0", a STOP_ALL) gives 0 too, with the reason.
usage: python -I -B move_count.py READ_241.txt READ_133.txt READ_139.txt      last line: MOVE_COUNT N | reason"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

SEG = {"0 750": (447736, 427862), "750 1500": (415047, 395312), "1500 2250": (415963, 396397), "2250 3000": (397338, 377146), "3000 3750": (404388, 384617), "3750 4500": (372582, 352935),
       "4500 5250": (378429, 358763), "5250 5858": (319303, 303428)}     # (N2 arm, N1 arm), from the NOISE_END receipts of the registered 0.1 m arms of seed 07
assert [sum(x[i] for x in SEG.values()) for i in (0, 1)] == [3150786, 2996460]
ZERO = {g: sum(x) for g, x in SEG.items()}
A, O_LOW = 900, 5400
ts = lambda s: datetime.strptime(s.replace("+08:00", "+0800"), "%Y-%m-%dT%H:%M:%S%z").timestamp()


def noise(name):
    """Passes of one of the 80 rows, named as its claim file: 08__reg_n2_0p01m__seg_0000_0750 (one N2 arm) or 07__amp1_0p3m__seg_... (N1 and N1b)."""
    s, kind, g = name.split("__")
    n2, n1 = SEG["%d %d" % tuple(int(x) for x in g[4:].split("_"))]
    return 2 * n1 if kind.startswith("amp") else {"reg_n2_0p01m": n2}[kind]


def spans(lines):
    """row -> seconds from its claim to the next claim (or to the answer that none is left) in a zero queue's log."""
    at = [(ts(w[0]), " ".join(w[3:]) if w[1] == "ZQ_CLAIMED" else None) for w in (x.split(" ") for x in lines) if w[1:2] and w[1] in ("ZQ_CLAIMED", "ZQ_NO_ROW")]
    return {a[1]: b[0] - a[0] for a, b in zip(at, at[1:]) if a[1]}


def computed(read):
    """CL1190: segment of seed 06 -> [passes, seconds] over all its finished computing steps; only segments with the mark ZQ_ROW_DONE. A step without a NOISE_END receipt adds its seconds and no passes."""
    rows, begun, out = {}, {}, {}
    for x in read["NEND06"]:
        folder, log, _, doc = x.split(" ", 3)
        rows[folder, log] = sum(json.loads(doc)["rows"].values())
    for x in read["STEP06"]:
        w = x.split(" ")
        if w[2] == "ZQ_STEP":
            begun[w[0], w[3]] = (ts(w[1]), w[5])
        elif (w[0], w[3]) in begun:
            t, log = begun.pop((w[0], w[3]))
            d = out.setdefault("%d %d" % tuple(int(v) for v in w[3].split("_")[2:]), [0, 0.0])
            d[0] += rows.get((w[0], log), 0)
            d[1] += ts(w[1]) - t
    done = {x.split(" zero 06 ")[1].strip() for x in read["DONE06"]}
    return {g: d for g, d in out.items() if g in done and d[0] and d[1] > 0}


def speed(read):
    """The fastest of the last eight computed segments of a host."""
    v = [float(m.group(1)) for m in (re.search(r" SQ_COMPUTED .*rows_per_s: ([0-9.]+)", x) for x in read["SQ"]) if m]
    v += [ZERO[r[8:]] / s for r, s in spans(read["ZQ"]).items() if r.startswith("zero ")]
    return max(v[-8:]) if v else None


def parse(text):
    d = {k: [] for k in ("SQ", "ZQ", "ZQ_gpu0", "ZQ_gpu1b", "STEP06", "NEND06", "DONE06", "SHARE_ROW", "SHARE_CLAIM", "ZERO_ROW", "ZERO_CLAIM", "STOP_ALL", "READ_END")}
    for x in text.replace("\r", "").splitlines():
        k, _, v = x.partition(" ")
        if k in d:
            d[k].append(v)
    if not d["READ_END"]:
        raise SystemExit("MOVE_COUNT 0 | a reading is not complete")
    return d


def count(free, w, k, u, v, o):
    """The formula itself. free: segments of 08 not claimed, in table order."""
    z, best, shown = 0, 0, []
    for n in range(1, len(free) + 1):
        z += ZERO[free[-n]]
        left, right = A + z / u, (w - z) / v + o * k / 2
        shown.append("n %d: 241 %.0f s, 133 and 139 %.0f s" % (n, left, right))
        if left <= right:
            best = n
    return best, shown


def main(r241, r133, r139):
    if not any(re.search(r"RUN_241_END rc 0\b", x) for x in r241["ZQ"]):
        return 0, "seed 06 on 241 has no end mark with rc 0"
    if r139["STOP_ALL"] != ["none"]:
        return 0, "STOP_ALL is written on 139: %s" % r139["STOP_ALL"]
    s = {k: v for x in ("ZQ_gpu0", "ZQ_gpu1b", "ZQ") for k, v in spans(r241[x]).items()}
    here = {g: p / x for g, (p, x) in computed(r241).items()}
    if set(here) != set(ZERO):
        return 0, "only %d of 8 segments of seed 06 are measured on 241" % len(here)
    v = [speed(r133), speed(r139)]
    if None in v:
        return 0, "no computed segment of %s" % ("133" if v[0] is None else "139")
    taken = {x.split(" ")[0] for x in r139["ZERO_CLAIM"]}
    left = [x for x in r139["ZERO_ROW"] if x.replace(" ", "__") not in taken]
    share = set(r139["SHARE_CLAIM"])
    rows80 = [x.replace(" ", "__") for x in r139["SHARE_ROW"]]
    if len(rows80) != 80 or len(r139["ZERO_ROW"]) != 18 or not share <= set(rows80):
        return 0, "the tables were not read whole"
    free = [x[8:] for x in left if x.startswith("zero 08 ")]
    w = sum(noise(x) for x in rows80 if x not in share) + sum(ZERO[x[8:]] for x in left if x.startswith("zero "))
    k, o, u = sum(x.startswith("order ") for x in left), min(O_LOW, s["order 06"]), min(here.values())
    n, shown = count(free, w, k, u, sum(v), o)
    print("INPUT u %.1f passes/s (slowest of 06 on 241, the eight: %s)" % (u, ", ".join("%.0f" % here[g] for g in SEG)))
    print("INPUT v133 %.1f v139 %.1f passes/s ; W %d passes in %d rows nobody claimed ; k %d ; O %.0f s ; A %d s ; f %d free rows of 08" % (v[0], v[1], w, len(rows80) - len(share) + sum(x.startswith("zero ") for x in left), k, o, A, len(free)))
    print("\n".join("FORMULA " + x for x in shown))
    return n, "the formula" if shown else "no row of 08 is free"


if __name__ == "__main__":
    n, why = main(*(parse(Path(p).read_text(encoding="utf-8", errors="replace")) for p in sys.argv[1:4]))
    print("MOVE_COUNT %d | %s" % (n, why))
FILEEND
[ "$(sha256sum < move_count.py | cut -d' ' -f1)" = 269c7ea00b3a312a20d6ca9e6bfcc48cb6490ceef9fe56230b58b753d76506d3 ]
cat > reserve_rows.py <<'FILEEND'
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
FILEEND
[ "$(sha256sum < reserve_rows.py | cut -d' ' -f1)" = 3a89a63f07deb5493865140c888651fac97fb7457ae04e5b94f2bec16e2b2017 ]
cat > read_move_133.sh <<'FILEEND'
# CL1154 section 2, reading only, on 133: the two queue logs of this host.
S=/var/tmp/thsxw_mtr_womd_share_pkg_20261212; Z=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/pkg
grep -E ' SQ_(START|COMPUTED|NONE_LEFT|DONE|STOP) ?' $S/queue.log | sed 's/^/SQ /'; sed 's/^/ZQ /' $Z/queue.log; echo "READ_END $(date -Iseconds)"
FILEEND
[ "$(sha256sum < read_move_133.sh | cut -d' ' -f1)" = bed076f1c36a0e208dbc5143f500fd3eb82394d6172474aee980051e6e5117a1 ]
cat > read_move_139.sh <<'FILEEND'
# CL1154 section 2, reading only, on 139: what the formula needs. The 80-row queue, the zero queue, both tables with their claims.
S=/mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212; Z=/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg
grep -E ' SQ_(START|COMPUTED|NONE_LEFT|DONE|STOP) ?' $S/queue.log | sed 's/^/SQ /'; sed 's/^/ZQ /' $Z/queue.log
sed 's/^/SHARE_ROW /' $S/SHARE_TABLE.txt; ls $S/claims 2>/dev/null | sed 's/^/SHARE_CLAIM /'
echo "TABLE_SHA $(sha256sum < $Z/TABLE.txt | cut -d' ' -f1)"; sed 's/^/ZERO_ROW /' $Z/TABLE.txt
[ -d $Z/claims ] && for f in $Z/claims/*; do [ -f "$f" ] && echo "ZERO_CLAIM $(basename "$f") $(head -n 1 "$f")"; done
if [ -e $Z/STOP_ALL ]; then echo "STOP_ALL $(head -n 1 $Z/STOP_ALL)"; else echo "STOP_ALL none"; fi; echo "READ_END $(date -Iseconds)"
FILEEND
[ "$(sha256sum < read_move_139.sh | cut -d' ' -f1)" = e7531b72561345fb08b59297fa1700afc23313ee644744a62ad1c2534f51bb3d ]
cat > CONF_133.json <<'FILEEND'
{
 "cmd133": [
  "bash",
  "-c"
 ],
 "cmd139": [
  "ssh",
  "-i",
  "/home/thsxw/.ssh/id_pull139",
  "-o",
  "IdentitiesOnly=yes",
  "-o",
  "BatchMode=yes",
  "-o",
  "ConnectTimeout=20",
  "-o",
  "StrictHostKeyChecking=yes",
  "-o",
  "ServerAliveInterval=15",
  "-o",
  "ServerAliveCountMax=8",
  "-o",
  "UserKnownHostsFile=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139",
  "thsxw@10.4.42.139"
 ],
 "gap_s": 5,
 "home139": "/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg",
 "nas": "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_move_20261214",
 "rec": "/var/tmp/thsxw_mtr08_move_133_20261214/rec",
 "retry_s": 60,
 "rows_file": "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08/ROWS_S08.json",
 "rows_limit_s": 10800,
 "table_sha": "5f19ae063fa04c5ad8fbd72425ace316926a8bf1cdfae47032f75b3bc544f633",
 "token": "241-s08-1"
}
FILEEND
[ "$(sha256sum < CONF_133.json | cut -d' ' -f1)" = 87febf4fc7af0dff00b89da2c2ef4992c24eaa324b59c8c535873dbfddbb999d ]
cat > CONF_133_DRY.json <<'FILEEND'
{
 "cmd133": [
  "bash",
  "-c"
 ],
 "cmd139": [
  "ssh",
  "-i",
  "/home/thsxw/.ssh/id_pull139",
  "-o",
  "IdentitiesOnly=yes",
  "-o",
  "BatchMode=yes",
  "-o",
  "ConnectTimeout=20",
  "-o",
  "StrictHostKeyChecking=yes",
  "-o",
  "ServerAliveInterval=15",
  "-o",
  "ServerAliveCountMax=8",
  "-o",
  "UserKnownHostsFile=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139",
  "thsxw@10.4.42.139"
 ],
 "gap_s": 5,
 "home139": "/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg",
 "nas": "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_move_20261214/dry",
 "rec": "/var/tmp/thsxw_mtr08_move_133_20261214/rec",
 "retry_s": 60,
 "rows_file": "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08/ROWS_S08.json",
 "rows_limit_s": 10800,
 "table_sha": "5f19ae063fa04c5ad8fbd72425ace316926a8bf1cdfae47032f75b3bc544f633",
 "token": "241-s08-1"
}
FILEEND
[ "$(sha256sum < CONF_133_DRY.json | cut -d' ' -f1)" = 1a78f3cab0729331a4304feeb5e6529a285c4f82a426a7c7ac2eef051ff0a30e ]
echo DIGESTS_OK 9
/usr/bin/python3 -I -B move_133.py CONF_133_DRY.json dry < /dev/null 2>&1 | tee dry.log
echo "PLACE_END $(date -Iseconds)"
