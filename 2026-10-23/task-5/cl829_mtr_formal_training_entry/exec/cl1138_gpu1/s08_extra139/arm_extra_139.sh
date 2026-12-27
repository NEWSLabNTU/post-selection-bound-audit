set -eu
# CL1154 section 1, on 139: puts extra_cert32.py into a new folder and starts it in tmux, where it waits. It computes only when 133 owns row "order 08".
umask 077
W=/mnt/wd/thsxw; P=$W/thsxw_mtr_womd06_139_zero_20261214/pkg; D=$W/thsxw_mtr_womd08_139_ordercert_20261214/extra_cert32_139_cl1154
echo "EXTRA_INSTALL $(date -Iseconds) $(hostname)"; [ ! -e "$D" ]; ! tmux has-session -t "=cl1154_extra139" 2>/dev/null
cd "$P"; [ "$(sha256sum < PACKAGE_SHA256.txt | cut -d' ' -f1)" = 8895ea40187baf596b855ffdb62690b162150f4a97eab7a2a39aa66b323fd09d ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo "PACKAGE_OK"; sha256sum cert_check.py zero_queue.py
mkdir "$D"; cat > "$D/extra_cert32.py" <<'PROG'
"""CL1154 section 1, on 139 inside tmux: the 32-window single-action check of seed 08 a second time, when 133 is the host that claimed row "order 08".
usage: python3 -I -B extra_cert32.py PKG CONFIG_139.json NEW_FOLDER        PKG = the installed package of 139 (read only); NEW_FOLDER must not exist
  1 waits until the claim table shows who owns "order 08". Owner 139: EXTRA_NOT_NEEDED, nothing is computed. Another owner than 133 or 139: refused.
  2 waits for the 32 reference windows of seed 08 (make_ref_cert.py writes CERT_WINDOWS_32.json last).
  3 the card: Queue.card() of zero_queue.py unchanged (two readings 5 s apart with >= 12288 MiB, the same space floor), and then the queue of 139 must be
    over, or inside a step on the card that began at least SETTLED_S ago. Only then is the memory that was read not about to be taken by the queue itself:
    a step of the queue that finds no memory would stop the whole host.
  4 Queue.host_check(seed, "certificate") of zero_queue.py unchanged: cert_check.py, then host_check.py on its receipt.
Reads the claim table and the queue's log; writes only into NEW_FOLDER. Touches no claim, no file of the queue, sends no signal, no labels, no scoring.
Exit 0 pass or not needed, 4 the check did not pass (certificate part B is void, CL1150: stop and report), 5 limit, 3 refused."""
import json
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path

PKG = Path(sys.argv[1])
sys.path.insert(0, str(PKG))
import zero_queue as Q


class Extra(Q.Queue):
    SEED, ROW, HERE, OTHER = "08", "order__08", "139", "133"
    SETTLED_S = 120          # a step of the queue has its model on the card after about 20 s
    LIMIT_S = 172_800        # 48 h. Basis: the latest end of both seeds in the delivered queue table is 12-15 02:43, 26 h after this is installed

    def __init__(self, c, folder):
        self.t0 = time.monotonic()
        super().__init__(self.HERE, dict(c, work=str(folder)))

    def limit(self):
        if time.monotonic() - self.t0 > self.LIMIT_S:
            raise TimeoutError

    def owner(self):
        p = self.home / "claims" / self.ROW
        return p.read_text().split(" ")[1] if p.is_file() and p.read_text().strip() else None

    def settled(self):
        """Is the queue of this host over, or inside a card step that began long enough ago?"""
        try:
            lines = (self.home / "queue.log").read_text(errors="replace").splitlines()
        except OSError:
            return False
        start = max([k for k, x in enumerate(lines) if " ZQ_START " in x] or [-1])
        if start < 0:
            return False
        step = None
        for x in lines[start:]:
            w = x.split(" ")
            if w[1:2] and w[1] in ("ZQ_DONE", "ZQ_STOP"):
                return True
            if w[1:2] == ["ZQ_STEP"]:
                step = (w[0], w[2])
            elif w[1:2] == ["ZQ_STEP_END"]:
                step = None
        if not step or re.search("hostcheck", step[1]):
            return False
        return time.time() - datetime.strptime(step[0], "%Y-%m-%dT%H:%M:%S%z").timestamp() >= self.SETTLED_S

    def card(self, need_bytes):
        while True:
            self.limit()
            super().card(need_bytes)
            if self.settled():
                return self.log("EXTRA_CARD two readings hold, free %d MiB, the queue of this host is over or well inside a step" % self.free_mib())
            self.every("EXTRA_WAIT", "the card has room, the queue of this host may be about to start a step")
            self.sleep(self.c.get("retry_s", 60))

    def go(self):
        self.log("EXTRA_START pid", os.getpid(), "limit_s", self.LIMIT_S)
        try:
            while self.owner() is None:
                self.limit()
                self.every("EXTRA_WAIT", "nobody has claimed", self.ROW)
                self.sleep(self.c.get("retry_s", 60))
            o = self.owner()
            if o == self.HERE:
                self.log("EXTRA_NOT_NEEDED this host claimed", self.ROW, "itself")
                return 0
            if o != self.OTHER:
                self.log("EXTRA_REFUSED owner", o)
                return 3
            self.log("EXTRA_NEEDED", self.ROW, "belongs to", o)
            while not (Path(self.c["ref_cert"][self.SEED]) / "CERT_WINDOWS_32.json").is_file():
                self.limit()
                self.every("EXTRA_WAIT", "the 32 reference windows")
                self.sleep(self.c.get("retry_s", 60))
            receipt = self.host_check(self.SEED, "certificate", self.work)
        except Q.Stop as exc:
            self.log("EXTRA_FAILED", str(exc)[:700], ": stop and report")
            return 4
        except TimeoutError:
            self.log("EXTRA_LIMIT nothing more is started: report")
            return 5
        self.log("EXTRA_PASS", receipt, json.loads(receipt.read_text())["receipt"])
        return 0


if __name__ == "__main__":
    new = Path(sys.argv[3])
    new.mkdir()
    sys.exit(Extra(json.loads(Path(sys.argv[2]).read_text()), new).go())
PROG
[ "$(sha256sum < "$D/extra_cert32.py" | cut -d' ' -f1)" = cc2311d210a94a5c2c641330732e2e16a99a3cd037de47bcadb2cd1a35a983f4 ]; echo "PROGRAM_OK cc2311d210a94a5c2c641330732e2e16a99a3cd037de47bcadb2cd1a35a983f4"
tmux new-session -d -s cl1154_extra139 -c "$D" "/usr/bin/python3 -I -B extra_cert32.py $P $P/CONFIG_139.json $D/run 2>&1 | tee $D/extra.log"
for i in $(seq 1 20); do [ -s "$D/extra.log" ] && break; sleep 1; done; sleep 2; cat "$D/extra.log"; p=$(sed -n 's/.*EXTRA_START pid \([0-9]*\) .*/\1/p' "$D/extra.log" | head -n 1); ps -o pid,lstart,args -p "$p"
ls "$P/claims" 2>/dev/null | wc -l; tail -n 2 "$P/queue.log" | cut -c1-200; echo "EXTRA_INSTALL_END $(date -Iseconds)"
