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
