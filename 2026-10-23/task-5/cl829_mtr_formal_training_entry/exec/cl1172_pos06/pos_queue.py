"""CL1172 section 3: rows of seed 06 of the 80 shared noise rows on one card of 241, inside tmux; the class of zero_queue.py with its environment, card rule and checks.
usage: python3 -I -B pos_queue.py CONFIG.json check                          the bitwise check of this card, computes no row
       python3 -I -B pos_queue.py CONFIG.json rows ROWS.json ROWS_SHA256     the reserved rows (reserve_06.py on 139), in the order of the file
check  1 the 32-window zero check against the formal ledger of seed 06 (zero32.py, host_check.py)   2 only when CONFIG names a reference (repro; null = off, because
       CL1172 does not release computing finished positive rows again): the first `hi` windows of a finished row of the positive arm
       (n1 and n1b at 0.3 m) with the production program noise_share.py: every ledger line equal to the stored one, so every shard is bitwise equal; a shifted copy of
       the lines must be found unequal   -> CHECK_PASS.json
rows   before every row: CHECK_PASS.json, host_check.py again (same card, environment, checkpoint, programs), the card rule (two readings with >= 12288 MiB free, no
       process of the multi-object WOMD run, enough space). noise_share.py computes, verify_curve_seg.py checks beside the next row, then the folder gets its final name.
yield  a process of the multi-object WOMD run appears: the program stops at the next window (its own stop file) and goes on from there when that process has gone.
One program on the card at a time. Deletes nothing, signals nothing, no labels, no scoring."""
import hashlib
import json
import os
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # -I leaves the folder of the program out
import zero_queue as Q

SETS = {"amp1_0p3m": ("1", "0.3"), "amp2_1p0m": ("2", "1.0"), "amp3_3p0m": ("3", "3.0")}
SEGS = ["seg_%04d_%04d" % (x, min(x + 750, 5858)) for x in range(0, 5858, 750)]
sha = lambda raw: hashlib.sha256(raw).hexdigest()


class Pos(Q.Queue):
    stop_file = None

    def watch_yield(self):
        """Puts the stop file of the running program when the other run has started."""
        while True:
            p = self.stop_file
            if p and not p.exists() and self.dense_alive():
                p.write_text("multi-object WOMD seen %s\n" % time.strftime("%Y-%m-%dT%H:%M:%S%z"))
                self.log("PQ_YIELD the multi-object WOMD run is on this host, stopping at the next window")
            time.sleep(self.c.get("yield_s", 10))

    def curve(self, seed, name, lo, hi, folder, tag):
        """noise_share.py for one range until it is complete."""
        k, (idx, amp) = 0, SETS[name]
        while True:
            self.card(self.c["need_row"])
            k += 1
            while (self.work / "state" / ("STOP_%s_%03d" % (tag, k))).exists():
                k += 1
            self.stop_file = self.work / "state" / ("STOP_%s_%03d" % (tag, k))
            rc, p = self.run(tag, seed, "noise_share.py", [self.c["runtime"][seed], folder, seed, idx, amp, lo, hi, self.stop_file, self.work / "ledgers" / tag])
            stopped, self.stop_file = self.stop_file.exists(), None
            end = [json.loads(x.split(" ", 1)[1]) for x in p.read_text(errors="replace").splitlines() if x.startswith("NOISE_END ")][-1:]
            if rc != 0 or not end:
                raise Q.Stop("%s ended with %d: %s" % (tag, rc, self.last(p)))
            self.log("PQ_RUN", tag, json.dumps({q: end[0].get(q) for q in ("range_complete", "rows", "rows_per_s", "loop_seconds", "write_wait_s", "write_drain_s", "stop_reason")}, sort_keys=True))
            if end[0]["range_complete"]:
                return
            if not stopped:
                raise Q.Stop("%s is not complete and nobody asked it to stop" % tag)

    def check(self):
        done, folder = self.work / "CHECK_PASS.json", self.work / "check"
        if done.exists():
            return self.log("PQ_CHECK passed before")
        folder.mkdir(exist_ok=True)
        receipt, ref = self.host_check("06", "formal", folder), self.c["repro"]
        if ref is None:
            done.write_text(json.dumps({"host_check": str(receipt), "host_check_sha256": sha(receipt.read_bytes()), "repro": None, "pass": True}, sort_keys=True) + "\n")
            return self.log("PQ_CHECK_PASS", sha(done.read_bytes()), "32 windows, no positive row computed")
        seg, lo, hi = folder / "repro" / ("seg_%04d_%04d" % (0, ref["hi"])), 0, ref["hi"]
        seg.parent.mkdir(exist_ok=True)
        self.curve("06", ref["set"], lo, hi, seg, "check_repro")
        out = {"host_check": str(receipt), "host_check_sha256": sha(receipt.read_bytes()), "reference": ref["folder"], "range": [lo, hi], "kinds": {}}
        for kind in ("n1", "n1b"):
            raw = (Path(ref["folder"]) / kind / "LEDGER.jsonl").read_bytes()
            line = "%s  %s/LEDGER.jsonl" % (sha(raw), kind)
            if line not in (Path(ref["folder"]) / "SHA256SUMS.txt").read_text().splitlines():
                raise Q.Stop("the stored %s ledger of the reference row is not the verified one" % kind)
            want = [x for x in map(json.loads, raw.decode().splitlines()) if lo <= x["ordinal"] < hi]
            got = [json.loads(x) for x in (seg / kind / "LEDGER.jsonl").read_text().splitlines()]
            shifted = [dict(x, sha256=y["sha256"]) for x, y in zip(want, want[1:] + want[:1])]
            out["kinds"][kind] = {"windows": len(want), "rows": sum(x["n_rows"] for x in want), "equal": got == want and len(want) > 0, "shifted_copy_is_unequal": got != shifted, "ledger_sha256": sha(raw)}
        out["pass"] = all(v["equal"] and v["shifted_copy_is_unequal"] for v in out["kinds"].values())
        if not (seg / "SEG_VERIFIED.json").is_file():
            self.verify("check_verify", "06", "verify_curve_seg.py", [self.c["runtime"]["06"], seg, "06"] + list(SETS[ref["set"]]), lambda: None)
        self.checks(wait="all")
        (folder / "REPRO_RESULT.json").write_text(json.dumps(out, sort_keys=True) + "\n")
        self.log("PQ_REPRO", json.dumps(out, sort_keys=True))
        if not out["pass"]:
            raise Q.Stop("the rows of the positive arm computed on this card are not bitwise equal to the stored ones")
        done.write_text(json.dumps(out, sort_keys=True) + "\n")
        self.log("PQ_CHECK_PASS", sha(done.read_bytes()))

    def rows(self, path, want):
        raw = Path(path).read_bytes()
        if sha(raw) != want:
            raise Q.Stop("the list of rows has another digest")
        rows = json.loads(raw)["rows"]
        if not rows or len({tuple(r) for r in rows}) != len(rows) or any(r[0] != "06" or r[1] not in SETS or r[2] not in SEGS for r in rows):
            raise Q.Stop("the list of rows is not a list of rows of seed 06")
        if not (self.work / "CHECK_PASS.json").is_file() or not json.loads((self.work / "CHECK_PASS.json").read_text())["pass"]:
            raise Q.Stop("the check of this card has not passed")
        for seed, name, seg in rows:
            row, root = "%s__%s__%s" % (seed, name, seg), Path(self.c["out"][seed]) / name
            final, work = root / seg, root / "writing_241" / seg
            if final.exists():
                self.mark(row)()
                continue
            work.parent.mkdir(parents=True, exist_ok=True)

            def placed(work=work, final=final, row=row):
                os.rename(work, final)
                self.mark(row)()
            if (work / "SEG_VERIFIED.json").is_file():
                placed()
                continue
            lo, hi = int(seg[4:8]), int(seg[9:13])
            receipt = json.loads(self.host_check("06", "formal", self.work / "check").read_text())["receipt"]
            rc, p = self.run("hostcheck_" + row, seed, "host_check.py", [self.c["runtime"][seed], receipt, seed, "formal", self.new_name(root / "writing_241", "HOST_CHECK_" + seg)])
            if rc != 0:
                raise Q.Stop("the check of this card does not cover %s: %s" % (row, self.last(p)))
            self.curve(seed, name, lo, hi, work, row)
            self.verify("verify_" + row, seed, "verify_curve_seg.py", [self.c["runtime"][seed], work, seed] + list(SETS[name]), placed)
        self.checks(wait="all")
        self.log("PQ_ROWS_DONE", len(rows))

    def new_name(self, folder, stem):
        k = 1
        while (folder / ("%s_%02d.json" % (stem, k))).exists():
            k += 1
        return folder / ("%s_%02d.json" % (stem, k))

    def main(self, args):
        self.log("PQ_START", self.host, "pid", os.getpid(), *args)
        threading.Thread(target=self.sampler, daemon=True).start()
        threading.Thread(target=self.watch_yield, daemon=True).start()
        try:
            self.check() if args[0] == "check" else self.rows(args[1], args[2])
            self.log("PQ_DONE", args[0])
            return 0
        except Q.Stop as exc:
            self.log("PQ_STOP", str(exc)[:900], ": report")
            for v in self.background:
                v["proc"].wait()
                self.log("PQ_LEFT", v["name"], "rc", v["proc"].returncode, self.last(v["log"])[:300])
            return 4


if __name__ == "__main__":
    sys.exit(Pos("241p0", json.loads(Path(sys.argv[1]).read_text())).main(sys.argv[2:]))
