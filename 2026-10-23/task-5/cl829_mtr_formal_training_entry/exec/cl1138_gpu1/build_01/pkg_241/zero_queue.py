"""CL1123 (arms V and R), CL1124 and CL1132 with CL1133 (order ledger, host checks, certificate twin) on one host, inside tmux. 133 and 139 share one
table (seeds 07 and 08) and start after the 80 shared noise rows; 241 GPU1 has a table of its own (seed 06, CL1138) and is started by wait_241.py.
usage: python3 -I -B zero_queue.py HOST CONFIG.json      (HOST 133, 139 or 241; CONFIG names every path, see make_config.py)
  1 133 and 139: waits until the running queue (share_queue_r1.sh) of this host has logged SQ_NONE_LEFT and after it SQ_DONE. Any other end of it: one
    ZQ_REPORT line, then it waits for the file GO in the work folder.
  2 takes rows from its table until none is left. Row "order SS": check of this host for the formal packing (H-1, H-3), formal
    order ledger, its verification; check of this host for single actions (H-2, H-3); certificate twin, its verification. Row
    "zero SS LO HI": arms V and R of one segment, its verification. Verifications run beside the next step; the twin waits for its own.
  3 before every step on the card: two readings 5 s apart with >= 12288 MiB free, on 133 no DenseTNT ledger process, enough free space.
A failed property check: STOP_ALL in the claim folder, neither host goes on. A host that fails its bitwise check computes nothing of that row;
this host stops and reports. Exit 5 of a program (a file could not be written or read) is tried again, at most 5 times; every program is
resumable. The file HOLD in the work folder pauses before the next step. Deletes nothing, signals nothing, no labels, no scoring."""
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path


class Stop(Exception):
    """This host ends here; .all: the other host must not go on either."""

    def __init__(self, why, everywhere=False):
        super().__init__(why)
        self.everywhere = everywhere


class Queue:
    def __init__(self, host, c, sleep=time.sleep):
        self.host, self.c, self.sleep, self.said, self.background = host, c, sleep, {}, []
        self.home, self.work = Path(c["home"]), Path(c.get("work", c["home"]))   # programs; state, logs, marker files
        self.state = self.work / "state"
        for p in (self.state, self.work / "logs", self.work / "ledgers"):
            p.mkdir(exist_ok=True)

    def log(self, *a):
        print(time.strftime("%Y-%m-%dT%H:%M:%S%z"), *a, flush=True)

    def every(self, key, *a):
        if time.time() - self.said.get(key, 0) >= self.c.get("every_s", 3600):
            self.said[key] = time.time()
            self.log(key, *a)

    # ---- waiting
    def share_state(self):
        try:
            text = Path(self.c["share_log"]).read_text(errors="replace").splitlines()
        except OSError:
            return "unreadable", ""
        start = max([k for k, x in enumerate(text) if " SQ_START " in x] or [0])
        mine = text[start:]
        left = [k for k, x in enumerate(mine) if x.split(" ")[1:2] == ["SQ_NONE_LEFT"]]
        if left and any(x.split(" ")[1:2] == ["SQ_DONE"] for x in mine[left[0]:]):
            return "done", mine[-1]
        for x in mine:
            if x.split(" ")[1:2] and x.split(" ")[1] in ("SQ_STOP", "SQ_GAVE_UP", "SQ_NAS_SLOW", "SQ_DONE"):
                return "other", x
        return "running", mine[-1] if mine else ""

    def wait_share(self):
        told = False
        if not self.c.get("share_log"):
            return self.log("ZQ_TURN started by the waiter")
        while True:
            if (self.work / "GO").exists():
                return self.log("ZQ_TURN by hand:", (self.work / "GO").read_text().strip())
            s, line = self.share_state()
            if s == "done":
                return self.log("ZQ_TURN", line)
            if s == "other" and not told:
                self.log("ZQ_REPORT the shared queue ended otherwise, waiting for GO:", line)
                told = True
            self.every("ZQ_WAIT", "the 80 shared rows (%s)" % s)
            self.sleep(self.c.get("poll_s", 10))

    def free_mib(self):
        r = subprocess.run(["nvidia-smi", "-i", self.c["gpu_uuid"], "--query-gpu=memory.free", "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=60)
        return int(r.stdout.strip() or 0)

    def dense_alive(self):
        return bool(self.c.get("dense_pattern")) and subprocess.run(["pgrep", "-u", self.c["user"], "-f", self.c["dense_pattern"]], stdout=subprocess.DEVNULL).returncode == 0

    def avail(self):
        return shutil.disk_usage(self.c["out_root"]).free

    def card(self, need_bytes):
        t0 = time.time()
        while True:
            self.checks()
            if time.time() - t0 > self.c.get("card_wait_max_s", float("inf")):
                raise Stop("the card, the space or HOLD did not let the next step start for %d s" % self.c["card_wait_max_s"])
            if (self.work / "HOLD").exists():
                self.every("ZQ_HOLD", "paused by the file HOLD")
            elif self.avail() < need_bytes + self.c["floor_bytes"]:
                self.every("ZQ_SPACE_LOW", "free %d, the next step needs %d above the floor %d: report" % (self.avail(), need_bytes, self.c["floor_bytes"]))
            elif not self.dense_alive() and self.free_mib() >= 12288:
                self.sleep(self.c.get("gap_s", 5))
                if not self.dense_alive() and self.free_mib() >= 12288:
                    return
            else:
                self.every("ZQ_CARD", "waiting, free %d MiB, DenseTNT %s" % (self.free_mib(), self.dense_alive()))
            self.sleep(self.c.get("retry_s", 60))

    # ---- claims
    def claim(self, token):
        cmd = self.c["claim_cmd"] + ["take", token, self.host, self.c["table_sha"]]
        while True:
            try:
                r = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=90).stdout.strip().split("\n")[-1]
            except subprocess.TimeoutExpired:
                r = "timeout"
            if r.split(" ")[0] in ("CLAIMED", "NONE_LEFT", "STOPPED", "CLAIM_REFUSED"):
                return r
            self.every("ZQ_CLAIM_AGAIN", "no answer from the claim table (%s)" % r[:100])
            self.sleep(self.c.get("retry_s", 60))

    def stop_all(self, why):
        for _ in range(5):
            try:
                r = subprocess.run(self.c["claim_cmd"] + ["stop", self.host, re.sub(r"[^A-Za-z0-9 .,:_-]", "_", why)[:300]], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=90).stdout
                if "STOP_" in r:
                    return self.log("ZQ_STOP_ALL", r.strip())
            except subprocess.TimeoutExpired:
                pass
            self.sleep(self.c.get("retry_s", 60))
        self.log("ZQ_REPORT the stop marker could not be written")

    # ---- programs
    def env(self, seed, extra):
        d = self.c["runtime"][seed]
        e = {k: os.environ[k] for k in ("PATH", "HOME", "USER", "LANG", "SYSTEMROOT", "TEMP", "TMP") if k in os.environ}
        e.update(PYTHONPATH=os.pathsep.join([str(self.home)] + [str(Path(d) / p) for p in ("shared/code/derived", "shared/repos/MetaDrive", "shared/repos/ScenarioNet", "tools")]),
                 CURVE_SEED=seed, CUBLAS_WORKSPACE_CONFIG=":4096:8", CUDA_DEVICE_ORDER="PCI_BUS_ID", PYTHONHASHSEED="202610" + seed,
                 PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True", CUDA_VISIBLE_DEVICES=self.c["gpu_uuid"], **extra)
        return e

    def argv(self, seed, program, args, isolated):
        py = str(Path(self.c["runtime"][seed]) / "runtime/bin/python") if not self.c.get("python") else self.c["python"]
        return [py] + (["-I", "-B"] if isolated else ["-Bu"]) + [str(self.home / program)] + [str(a) for a in args]

    def new_log(self, name):
        for k in range(1, 1000):
            p = self.work / "logs" / ("%s_%02d.log" % (name, k))
            if not p.exists():
                return p
        raise Stop("too many logs of " + name)

    def run(self, name, seed, program, args, extra=None, isolated=False):
        for k in range(6):
            p = self.new_log(name)
            self.log("ZQ_STEP", name, "log", p.name)
            with open(p, "wb") as f:
                rc = subprocess.run(self.argv(seed, program, args, isolated), cwd=self.c["runtime"][seed], env=self.env(seed, extra or {}), stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
            self.log("ZQ_STEP_END", name, "rc", rc, self.last(p))
            if rc != 5:
                return rc, p
            self.log("ZQ_FILE_ERROR", name, k + 1)
            self.sleep(self.c.get("retry_s", 60))
        raise Stop("%s: file errors 6 times" % name)

    def last(self, p):
        lines = [x for x in p.read_text(errors="replace").splitlines() if x.strip()]
        return lines[-1][:400] if lines else "(no output)"

    def verify(self, name, seed, program, args, done):
        """Starts a verification beside the next step; done() is called when it passed."""
        p = self.new_log(name)
        f = open(p, "wb")
        proc = subprocess.Popen(self.argv(seed, program, args, True), cwd=self.c["runtime"][seed], env=self.env(seed, {}), stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT)
        f.close()
        self.background.append({"name": name, "proc": proc, "log": p, "done": done})
        self.log("ZQ_VERIFY", name, "log", p.name)

    def checks(self, wait=None):
        """Verifications that ended; a failed one stops both hosts. wait: name to wait for, or "all"."""
        while True:
            for v in list(self.background):
                rc = v["proc"].poll()
                if rc is None:
                    continue
                self.background.remove(v)
                if rc != 0:
                    raise Stop("%s: verification failed: %s" % (v["name"], self.last(v["log"])), everywhere=True)
                v["done"]()
                self.log("ZQ_VERIFIED", v["name"], self.last(v["log"])[:300])
            if not wait or not [v for v in self.background if wait == "all" or v["name"] == wait]:
                return
            self.sleep(self.c.get("poll_s", 10))

    # ---- rows
    def host_check(self, seed, packing, folder):
        """CL1133: the 32-window check computed on this card just before the ledger it opens. formal: zero amplitude against the seed's formal
        ledger (zero32.py); certificate: single actions against the seed's main certificate (cert_check.py)."""
        out, d, c = folder / ("HOST_CHECK_%s_%s.json" % (packing, self.host)), self.c["runtime"][seed], self.c
        if out.is_file():
            if json.loads(out.read_text())["pass"]:
                return out
            raise Stop("seed %s: the check of this host for the %s packing has failed before; it is not repeated" % (seed, packing))
        self.card(c["need_order"])
        kind, k = {"formal": "zero32", "certificate": "cert32"}[packing], 1
        while (folder / ("%s_%s_%02d" % (kind, self.host, k))).exists():
            k += 1
        new = folder / ("%s_%s_%02d" % (kind, self.host, k))
        if packing == "formal":
            program, args, receipt = "zero32.py", ["real", d, Path(d) / "ZERO_N2_WINDOWS_32.json", new], new / "ZERO32_RESULT.json"
        else:
            program, args, receipt = "cert_check.py", [d, c["ref_cert"][seed], new, seed], new / "CERT32_RESULT.json"
        rc, p = self.run("%s_%s" % (seed, kind), seed, program, args)
        if not receipt.is_file():
            raise Stop("%s_%s ended with %d without a result: %s" % (seed, kind, rc, self.last(p)))
        rc, p = self.run("%s_hostcheck_%s" % (seed, packing), seed, "host_check.py", [d, receipt, seed, packing, out])
        if rc != 0:
            raise Stop("H-%d seed %s: this host may not compute the %s order ledger: %s" % (1 if packing == "formal" else 2, seed, packing, self.last(p)))
        return out

    def order_ledger(self, seed, packing, out, check, twin=()):
        name = "%s_order_%s" % (seed, packing)
        rc, p = self.run(name, seed, "order_ledger.py", [self.c["runtime"][seed], out, seed, self.work / "STOP_NOW", self.work / "ledgers" / name] + list(twin), {"ORDER_HOST_CHECK": str(check)})
        if rc != 0 or not (out / "READBACK.json").is_file():
            raise Stop("%s ended with %d: %s" % (name, rc, self.last(p)), everywhere=rc == 3)
        for src, dst in ((check, "HOST_CHECK.json"), (json.loads(check.read_text())["receipt"], "HOST_CHECK_RECEIPT.json")):   # travel with the ledger and are in its SHA256SUMS
            if not (out / dst).exists():
                shutil.copyfile(src, out / dst)

    def order_row(self, seed):
        d, c = self.c["runtime"][seed], self.c
        formal, twin = Path(c["order"][seed]), Path(c["ordercert"][seed])
        ledger, pair = formal / "ledger", twin / "ledger"
        for p in (formal, twin):
            p.mkdir(exist_ok=True)
        inputs, fields = Path(d) / "full_inputs", self.home / "FORMAL_SHARD_FIELDS.json"
        if not (ledger / "READBACK.json").is_file():
            check = self.host_check(seed, "formal", formal)
            self.card(c["need_order"])
            self.order_ledger(seed, "formal", ledger, check)
        if not (ledger / "ORDER_VERIFIED.json").is_file():
            self.verify("%s_verify_order" % seed, seed, "verify_order.py", [inputs, ledger, seed, self.home / ("formal_HEADER_s%s.json" % seed), fields], lambda: None)
        while not (Path(c["ref_cert"][seed]) / "CERT_WINDOWS_32.json").is_file():   # written last by make_ref_cert.py
            self.checks()
            self.every("ZQ_WAIT_REF", "the 32 reference windows of the main certificate of seed", seed)
            self.sleep(c.get("poll_s", 10))
        if not (pair / "READBACK.json").is_file():
            check = self.host_check(seed, "certificate", twin)
        self.checks(wait="%s_verify_order" % seed)
        if not (pair / "READBACK.json").is_file():
            self.card(c["need_order"])
            self.order_ledger(seed, "certificate", pair, check, ["certificate", ledger])
        if not (pair / "ORDERCERT_VERIFIED.json").is_file():
            self.verify("%s_verify_ordercert" % seed, seed, "verify_ordercert.py",
                        [inputs, pair, ledger, seed, Path(c["ref_cert"][seed]) / "MAIN_CERT_HEADER.json", fields, self.home / "verify_order.py"], self.mark("order " + seed))
        else:
            self.mark("order " + seed)()

    def zero_row(self, seed, lo, hi):
        name, root = "seg_%04d_%04d" % (int(lo), int(hi)), Path(self.c["zero"][seed]) / "zero"
        final, work = root / name, root / ("writing_" + self.host) / name
        row = "zero %s %s %s" % (seed, lo, hi)
        if final.exists():
            return self.mark(row)()
        work.parent.mkdir(parents=True, exist_ok=True)
        if not (work / "SEG_VERIFIED.json").is_file():
            if self.c.get("zero_check"):   # 241 (CL1138 G-1): the check of this card comes before every segment, and its receipt is held against host, card, environment, checkpoint and configuration again
                folder = Path(self.c["order"][seed])
                folder.mkdir(exist_ok=True)
                receipt = json.loads(self.host_check(seed, "formal", folder).read_text())["receipt"]
                rc, p = self.run("%s_%s_hostcheck" % (seed, name), seed, "host_check.py", [self.c["runtime"][seed], receipt, seed, "formal", work.parent / ("HOST_CHECK_%s.json" % name)])
                if rc != 0:
                    raise Stop("H-1 seed %s: the check of this card does not cover %s: %s" % (seed, row, self.last(p)))
            self.card(self.c["need_zero"])
            led = self.work / "ledgers" / ("zero_%s_%s" % (seed, name))
            rc, p = self.run("%s_%s" % (seed, name), seed, "zero_share.py", [self.c["runtime"][seed], work, seed, "zero", "0", lo, hi, self.work / "STOP_NOW", led], {"ZERO_FORMAL_LEDGER": str(self.home / ("formal_LEDGER_s%s.jsonl" % seed))})
            if rc == 4:
                raise Stop("%s: %s" % (row, [x for x in p.read_text(errors="replace").splitlines() if x.startswith("ZERO_CHECK_FAILED")][-1:]), everywhere=True)
            if rc != 0 or not (work / "n1/LEDGER.jsonl").is_file():
                raise Stop("%s ended with %d: %s" % (row, rc, self.last(p)), everywhere=rc == 3)

        def placed():
            os.rename(work, final)
            self.mark(row)()
        if (work / "SEG_VERIFIED.json").is_file():
            return placed()
        self.verify("%s_verify_%s" % (seed, name), seed, "verify_zero_seg.py", [Path(self.c["runtime"][seed]) / "full_inputs", work, seed, self.home / ("formal_LEDGER_s%s.jsonl" % seed)], placed)

    def mark(self, row):
        def f():
            (self.state / (row.replace(" ", "__") + ".done")).write_text(time.strftime("%Y-%m-%dT%H:%M:%S%z") + "\n")
            self.log("ZQ_ROW_DONE", row)
        return f

    def sample(self):
        """Every process on this card with its user and memory, one line; reads only."""
        r = subprocess.run(["nvidia-smi", "-i", self.c["gpu_uuid"], "--query-compute-apps=pid,used_memory", "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=60)
        rows = []
        for x in r.stdout.splitlines():
            pid = x.split(",")[0].strip()
            try:
                user = Path("/proc/%s" % pid).owner()
            except (OSError, KeyError):
                user = "unknown"
            rows.append({"pid": pid, "user": user, "mib": x.split(",")[-1].strip()})
        return {"time": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "free_mib": self.free_mib(), "processes": rows}

    def sampler(self):
        while True:
            try:
                with open(self.work / "gpu_samples.jsonl", "a") as f:
                    f.write(json.dumps(self.sample(), sort_keys=True) + "\n")
            except (OSError, ValueError, subprocess.SubprocessError) as exc:
                self.every("ZQ_SAMPLE", "reading failed: %s" % exc)
            time.sleep(self.c["sample_s"])

    def main(self):
        self.log("ZQ_START host", self.host, "pid", os.getpid())
        if self.c.get("sample_s"):
            threading.Thread(target=self.sampler, daemon=True).start()
        try:
            self.wait_share()
            k = 1
            while True:
                self.checks()
                r = self.claim("%s-%d" % (self.host, k))
                if not r.startswith("CLAIMED "):
                    self.log("ZQ_NO_ROW", r)
                    break
                row = r[8:]
                k += 1
                if (self.state / (row.replace(" ", "__") + ".done")).exists():
                    continue
                self.log("ZQ_CLAIMED", k - 1, row)
                part = row.split(" ")
                self.order_row(part[1]) if part[0] == "order" else self.zero_row(*part[1:4])
            self.checks(wait="all")
            self.log("ZQ_DONE rows done on this host:", len(list(self.state.glob("*.done"))), "last answer of the table:", r)
            return 0
        except Stop as exc:
            self.log("ZQ_STOP", str(exc)[:900], ": report")
            if exc.everywhere:
                self.stop_all(str(exc))
            for v in self.background:
                v["proc"].wait()
                self.log("ZQ_LEFT", v["name"], "rc", v["proc"].returncode, self.last(v["log"])[:300])
            return 4


if __name__ == "__main__":
    sys.exit(Queue(sys.argv[1], json.loads(Path(sys.argv[2]).read_text())).main())
