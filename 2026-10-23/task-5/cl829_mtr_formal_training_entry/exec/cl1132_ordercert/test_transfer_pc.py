"""PC tests of make_ref_cert.py, pull_139.py and run_k.py's order of work, with Git Bash in the place of the connection to 139.   usage: python -B test_transfer_pc.py ROOT"""
import contextlib
import hashlib
import io
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "cl1123_zero")]
import make_ref_cert as M
import pull_139 as P

ROOT = Path(sys.argv[1]).resolve()
ROOT.mkdir(parents=True)
SSH, RES = ["C:/Program Files/Git/bin/bash.exe", "-c"], []


def case(name, ok, note=""):
    RES.append(bool(ok))
    print("CASE", "PASS" if ok else "FAIL", name, "|", str(note).strip().replace("\n", " ")[-300:], flush=True)


def quiet(f, *a):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        try:
            f(*a)
            why = ""
        except SystemExit as exc:
            why = str(exc)
    return why, out.getvalue()


def cert(d, readback=True):
    """A main certificate as on 139: 5858 ledger lines, the shards of the 32 windows."""
    (d / "w").mkdir(parents=True)
    rows, files = [], {k * 5858 // 32 for k in range(32)}
    for k in range(5858):
        raw = b"shard %d of %s" % (k, d.name.encode())
        rows.append({"window_id": "%016x" % k, "file": "w/%04d.npz" % k, "sha256": hashlib.sha256(raw).hexdigest(), "n_actions": 3})
        if k in files:
            (d / rows[-1]["file"]).write_bytes(raw)
    (d / "LEDGER.jsonl").write_bytes("".join(json.dumps(r) + "\n" for r in rows).encode())
    (d / "HEADER.json").write_text(json.dumps({"packing": "certificate"}))
    if readback:
        (d / "READBACK.json").write_text("{}")
    return rows


for s in ("06", "07"):
    cert(ROOT / ("main" + s))
cert(ROOT / "main08", readback=False)
p = lambda x: (ROOT / x).as_posix()
c = {"ssh139": SSH, "ref_cert": {s: p("ref" + s) for s in ("06", "07", "08", "bad")}, "actions": 5858 * 3, "ref_wait_s": 0.5, "main_cert": {
    "06": {"ledger": p("main06/LEDGER.jsonl"), "header": p("main06/HEADER.json"), "ledger_sha256": hashlib.sha256((ROOT / "main06/LEDGER.jsonl").read_bytes()).hexdigest(), "plain": True, "shards": [p("main06/w")], "computed_on": [[0, 718, "241"], [718, 5858, "133"]]},
    "07": {"root139": p("main07"), "computed_on": [[0, 5858, "139"]]}, "08": {"root139": p("main08"), "computed_on": [[0, 3645, "139"], [3645, 5858, "133"]]}, "bad": {"root139": p("mainbad"), "computed_on": [[0, 5858, "139"]]}}}
for s in ("06", "07"):
    why, text = quiet(M.build, c, s)
    d = json.loads((ROOT / ("ref" + s) / "CERT_WINDOWS_32.json").read_text()) if not why else {}
    case("references of seed %s: 32 windows of the rule, each checked against the main certificate's ledger" % s, not why and [w["ordinal"] for w in d["windows"]] == [k * 5858 // 32 for k in range(32)] and "REF_OK" in text, why or text)
case("windows of seed 06 that 241 computed are named so", [w["computed_on"] for w in json.loads((ROOT / "ref06/CERT_WINDOWS_32.json").read_text())["windows"]].count("241") == 4)
why, text = quiet(M.build, c, "07")
case("a second run checks and changes nothing", not why and "REF_OK" in text, why)
t = threading.Thread(target=lambda: M.build(c, "08"))
t.start()
time.sleep(2)
early = (ROOT / "ref08").exists()
(ROOT / "main08/READBACK.json").write_text("{}")
t.join(30)
case("seed 08: waits for the read-back of the main certificate, then gathers", not early and (ROOT / "ref08/CERT_WINDOWS_32.json").is_file())
cert(ROOT / "mainbad")
(ROOT / "mainbad/w/1830.npz").write_bytes(b"other")
why, text = quiet(M.build, c, "bad")
case("a shard that is not the ledger's: refused, the final list is not written", why.startswith("REF_REFUSED") and not (ROOT / "refbad/CERT_WINDOWS_32.json").exists(), why)
(ROOT / "ref07/w/0000.npz").write_bytes(b"changed")
why, text = quiet(M.build, c, "07")
case("a reference changed afterwards: refused", why.startswith("REF_REFUSED"), why)


def folder(d, receipt, files=3):
    (d / "w").mkdir(parents=True)
    for k in range(files):
        (d / "w" / ("%d.npz" % k)).write_bytes(os.urandom(1000 + k))
    sums = "".join("%s  %s\n" % (P.sha_file(q), q.relative_to(d).as_posix()) for q in sorted(d.rglob("*")) if q.is_file())
    (d / "SHA256SUMS.txt").write_bytes(sums.encode())
    (d / receipt).write_text(json.dumps({"sha256sums_sha256": hashlib.sha256(sums.encode()).hexdigest()}))


S = ("06", "07", "08")
u = lambda x: "/" + p(x).replace(":", "", 1)   # absolute paths as on the server, which Git Bash reads
home = ROOT / "home"
home.mkdir()
c = {"ssh139": SSH, "home": str(home), "pull_s": 0.5, "queue_log139": u("queue139.log"), "zero139": {s: u("h139/zero" + s) for s in S}, "order139": {s: u("h139/order" + s) for s in S}, "ordercert139": {s: u("h139/cert" + s) for s in S},
     "zero": {s: p("nas/zero" + s) for s in S}, "order": {s: p("nas/order" + s) for s in S}, "ordercert": {s: p("nas/cert" + s) for s in S}}
(ROOT / "cfg.json").write_text(json.dumps(c))
folder(ROOT / "h139/zero06/zero/seg_0750_1500", "SEG_VERIFIED.json")
folder(ROOT / "h139/order07/ledger", "ORDER_VERIFIED.json")
folder(ROOT / "h139/cert07/ledger", "ORDERCERT_VERIFIED.json")
folder(ROOT / "h139/zero08/zero/seg_0000_0750", "SEG_VERIFIED.json")
(ROOT / "h139/zero08/zero/seg_0000_0750/w/1.npz").write_bytes(b"damaged")
folder(ROOT / "h139/zero08/zero/writing_139/seg_1500_2250", "SEG_VERIFIED.json")
(ROOT / "queue139.log").write_text("2026 ZQ_START x\n")
q = subprocess.Popen([sys.executable, "-I", "-B", str(HERE.parent / "cl1123_zero/pull_139.py"), str(ROOT / "cfg.json")], stdout=open(ROOT / "pull.log", "w"), stderr=subprocess.STDOUT)
time.sleep(12)
alive = q.poll() is None
folder(ROOT / "h139/order08/ledger", "ORDER_VERIFIED.json")
with open(ROOT / "queue139.log", "a") as f:
    f.write("2026 ZQ_DONE rows\n")
q.wait(60)
text = (ROOT / "pull.log").read_text()
rec = [json.loads(x) for x in (home / "NAS_COPIES.jsonl").read_text().splitlines()]
case("finished folders are copied, checked, renamed and recorded; it ends after the queue of 139 ended", alive and "PULL_DONE" in text and sorted(Path(r["to"]).relative_to(ROOT).as_posix() for r in rec)
     == ["nas/cert07/ledger", "nas/order07/ledger", "nas/order08/ledger", "nas/zero06/zero/seg_0750_1500"] and all((Path(r["to"]) / "w/0.npz").is_file() and r["files"] == 3 for r in rec), [r["to"][-30:] for r in rec] + [text])
case("a damaged folder is reported and gets no final name; a folder still being written is left alone", "PULL_BAD" in text and not (ROOT / "nas/zero08/zero/seg_0000_0750").exists() and not (ROOT / "nas/zero08/zero/seg_1500_2250").exists())
print("TEST_TRANSFER_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)), flush=True)
sys.exit(0 if all(RES) else 1)
