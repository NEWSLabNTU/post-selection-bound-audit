"""PC rehearsal of zero_queue.py and claim_row.py: two hosts side by side on one table, with the real programs of the rows on the synthetic world of
pc_world.py (stand-in model); then the ends that must stop.   usage: python -B test_queue_pc.py ROOT"""
import hashlib
import json
import shutil
import sys
import threading
import time
from pathlib import Path

import claim_row
import pc_world as W
import zero_queue as Q

ROOT = Path(sys.argv[1]).resolve()
ROOT.mkdir(parents=True)
E = W.E
RES = []


def case(name, ok, note=""):
    RES.append(bool(ok))
    print("CASE", "PASS" if ok else "FAIL", name, "|", str(note).strip().replace("\n", " ")[-400:], flush=True)


W.build(ROOT, 40)
RT = ROOT / "rt"
h = json.loads((RT / "formal/HEADER.json").read_text())
cert = dict(h, packing="certificate", batch_size=1)
(RT / "ref_cert/MAIN_CERT_HEADER.json").write_text(json.dumps(cert))
IN_SHA = hashlib.sha256((RT / "full_inputs/INPUT.json").read_bytes()).hexdigest()
CODE = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in list((ROOT / "tree/tools").glob("*.py")) + list((ROOT / "tree" / W.WORK).glob("*.py"))}
RUN = "import json, os, subprocess, sys\nf = json.load(open(%r)).get(%r, 'none') if os.path.exists(%r) else 'none'\nos.environ['PYTHONPATH'] = %r\nsys.exit(subprocess.call([sys.executable, '-B', %r, 'call', %r, f, %r] + sys.argv[1:]))\n"
CHECK = {"verify_order.py": "V.verify(Path(a[0]), Path(a[1]), a[2], Path(a[3]), Path(a[4]), %r)" % IN_SHA,
         "verify_ordercert.py": "T.verify_twin(V, Path(a[0]), Path(a[1]), Path(a[2]), a[3], Path(a[4]), Path(a[5]), %r)" % IN_SHA,
         "verify_zero_seg.py": "Z.verify(Path(a[0]), Path(a[1]), a[2], Path(a[3]), Z.sha_file(a[3]), {k: v for k, v in %r.items() if k in Z.EXPECT_CODE}, %r)" % (CODE, IN_SHA)}


class Host(Q.Queue):
    free, dense, lines = 20000, False, None

    def free_mib(self):
        return self.free

    def dense_alive(self):
        return self.dense

    def log(self, *a):
        self.lines = (self.lines or []) + [" ".join(str(x) for x in a)]


def package(name, rows, faults=None):
    """One package folder per host, the claim table in the folder of 139, as on the servers."""
    d = ROOT / name
    (d / "table").mkdir(parents=True)
    raw = "".join(r + "\n" for r in rows).encode()
    (d / "table/TABLE.txt").write_bytes(raw)
    shutil.copyfile(W.HERE / "claim_row.py", d / "table/claim_row.py")
    hosts = {}
    for host in ("139", "133"):
        home = d / host
        home.mkdir()
        fp = str(home / "FAULTS.json")
        (home / "FAULTS.json").write_text(json.dumps((faults or {}).get(host, {})))
        for f, p in (("zero_share", "zero_share"), ("order_ledger", "order_ledger"), ("cert_check", "cert_check"), ("host_check", "host_check"), ("zero32", "zero32")):
            (home / (f + ".py")).write_text(RUN % (fp, p, fp, str(ROOT / "tree/tools"), str(ROOT / "tree/tools/pc_world.py"), p, str(RT)))
        for p, call in CHECK.items():
            (home / p).write_text("import sys\nfrom pathlib import Path\nsys.path[:0] = [%r, %r, %r]\nimport verify_order as V, verify_ordercert as T, verify_zero_seg as Z\na = sys.argv[1:]\ntry:\n    print('OK', %s)\nexcept (V.Bad, Z.Bad) as e:\n    print('VERIFY_FAILED', e)\n    sys.exit(3)\n"
                                  % (str(E / "cl1124_order"), str(E / "cl1132_ordercert"), str(W.HERE), call))
        (home / "formal_HEADER_s06.json").write_text(json.dumps(h))
        shutil.copyfile(RT / "FIELDS.json", home / "FORMAL_SHARD_FIELDS.json")
        shutil.copyfile(RT / "formal/LEDGER.jsonl", home / "formal_LEDGER_s06.jsonl")
        (home / "share.log").write_text("2026-12-13T00:00:00 SQ_START host\n2026-12-13T00:00:01 SQ_WAIT x\n")
        out = d / ("out_" + host)
        out.mkdir()
        c = {"home": str(home), "share_log": str(home / "share.log"), "out_root": str(out), "floor_bytes": 1, "need_order": 1, "need_zero": 1, "gpu_uuid": "GPU-A", "user": "x", "dense_pattern": "x",
             "claim_cmd": [sys.executable, "-I", "-B", str(d / "table/claim_row.py")], "table_sha": hashlib.sha256(raw).hexdigest(), "python": sys.executable, "runtime": {"06": str(RT)},
             "sample_s": 0, "ref_cert": {"06": str(RT / "ref_cert")}, "order": {"06": str(out / "order")}, "ordercert": {"06": str(out / "ordercert")},
             "zero": {"06": str(out / "zero")}, "poll_s": 0.2, "retry_s": 0.2, "gap_s": 0.01}
        hosts[host] = Host(host, c)
    return d, hosts


def go(hosts, only=None):
    rc = {}
    t = [threading.Thread(target=lambda x=x: rc.__setitem__(x, hosts[x].main())) for x in hosts if not only or x in only]
    [x.start() for x in t]
    return rc, t




DONE = "2026-12-13T00:00:02 SQ_NONE_LEFT\n2026-12-13T00:00:03 SQ_DONE computed\n"
ROWS = ["order 06", "zero 06 0 14", "zero 06 14 28", "zero 06 28 40"]
d, hosts = package("both", ROWS)
hosts["133"].dense = True
rc, t = go(hosts)
time.sleep(2)
case("nothing starts while the 80 rows are running", not (d / "table/claims").exists() and all("ZQ_TURN" not in " ".join(x.lines) for x in hosts.values()), hosts["139"].lines[-1])
(d / "139/share.log").write_text((d / "139/share.log").read_text() + "2026-12-13T00:00:02 SQ_NONE_LEFT\n")
time.sleep(1)
case("SQ_NONE_LEFT without SQ_DONE: still waiting", not (d / "table/claims").exists())
for x in hosts:
    with open(d / x / "share.log", "a") as f:
        f.write(DONE)
time.sleep(6)
case("133 with a DenseTNT process computes nothing", not any("ZQ_STEP " in x for x in hosts["133"].lines), hosts["133"].lines[-1])
hosts["133"].dense = False
[x.join() for x in t]
claims = {p.name: p.read_text().split(" ")[1] for p in (d / "table/claims").glob("*")}
case("both hosts end with 0, every row has one owner, all rows done once", rc == {"139": 0, "133": 0} and len(claims) == 4 and len(list(d.glob("13*/state/*.done"))) == 4, claims)
who = claims["order__06"]
o, p = d / ("out_" + who) / "order/ledger", d / ("out_" + who) / "ordercert/ledger"
text = "\n".join(hosts[who].lines)
case("order ledger, host check and certificate twin in the right order", (o / "ORDER_VERIFIED.json").is_file() and (p / "ORDERCERT_VERIFIED.json").is_file() and (p / "HOST_CHECK.json").is_file() and
     text.index("ZQ_STEP 06_zero32") < text.index("ZQ_STEP 06_hostcheck_formal") < text.index("ZQ_STEP 06_order_formal") < text.index("ZQ_STEP 06_cert32") < text.index("ZQ_STEP 06_hostcheck_certificate") < text.index("ZQ_STEP 06_order_certificate")
     and text.index("ZQ_VERIFIED 06_verify_order") < text.index("ZQ_STEP 06_order_certificate"), "")
segs = sorted(x.name for x in d.glob("out_13*/zero/zero/seg_*"))
case("the three zero segments are placed under their final names after the check", segs == ["seg_0000_0014", "seg_0014_0028", "seg_0028_0040"] and len(list(d.glob("out_13*/zero/zero/seg_*/SEG_VERIFIED.json"))) == 3, segs)
rc, t = go({"139": Host("139", hosts["139"].c), "133": Host("133", hosts["133"].c)})
[x.join() for x in t]
case("started again after the end: nothing is computed twice", rc == {"139": 0, "133": 0} and len(list((d / "139/logs").glob("*"))) + len(list((d / "133/logs").glob("*"))) == sum("ZQ_STEP " in x or "ZQ_VERIFY " in x for q in hosts.values() for x in q.lines))


def stopped(name, rows, faults, only=("139",)):
    d, hosts = package(name, rows, faults)
    for x in hosts:
        with open(d / x / "share.log", "a") as f:
            f.write(DONE)
    rc, t = go(hosts, only)
    [x.join() for x in t]
    rc2, t = go(hosts, ("133",)) if only == ("139",) else (None, [])
    [x.join() for x in t]
    return d, hosts, rc, rc2


d, hosts, rc, rc2 = stopped("v_fail", ROWS[1:], {"139": {"zero_share": "live_0p01m"}})
case("arm V not bitwise equal: this host stops, the other takes no further row", rc["139"] == 4 and (d / "table/STOP_ALL").is_file() and not any("ZQ_CLAIMED" in x for x in hosts["133"].lines) and any("STOPPED" in x for x in hosts["133"].lines), hosts["139"].lines[-2:])
d, hosts, rc, rc2 = stopped("silent", ["order 06"], {"139": {"order_ledger": "silent_history"}})
case("order ledger whose verification fails: no twin is started, both stop", rc["139"] == 4 and (d / "table/STOP_ALL").is_file() and not any("ZQ_STEP 06_order_certificate" in x for x in hosts["139"].lines), hosts["139"].lines[-2:])
bad = json.loads((RT / "ref_cert/CERT_WINDOWS_32.json").read_text())
keep = (RT / "ref_cert" / bad["windows"][3]["file"]).read_bytes()
alt = ROOT / "ref_cert_bad"
shutil.copytree(RT / "ref_cert", alt)
import io
with W.np.load(io.BytesIO(keep)) as x:
    a = {k: x[k] for k in x.files}
a["traj"][0].reshape(-1).view(W.np.uint32)[3] ^= 1
buf = io.BytesIO()
W.np.savez(buf, **a)
(alt / bad["windows"][3]["file"]).write_bytes(buf.getvalue())
bad["windows"][3]["sha256"] = hashlib.sha256(buf.getvalue()).hexdigest()
(alt / "CERT_WINDOWS_32.json").write_text(json.dumps(bad))
d, hosts = package("h2", ["order 06", "zero 06 0 14"])
hosts["139"].c["ref_cert"] = {"06": str(alt)}
for x in hosts:
    with open(d / x / "share.log", "a") as f:
        f.write(DONE)
rc, t = go(hosts, ("139",))
[x.join() for x in t]
rc2, t = go(hosts, ("133",))
[x.join() for x in t]
case("H-2 fails on one host: no twin there, that host stops, the other host goes on with its rows", rc["139"] == 4 and rc2["133"] == 0 and not (d / "table/STOP_ALL").exists() and not any("ZQ_STEP 06_order_certificate" in x for x in hosts["139"].lines)
     and any("ZQ_ROW_DONE zero" in x for x in hosts["133"].lines), hosts["139"].lines[-1])
d, hosts = package("slow", ["zero 06 0 14"])
(d / "133/share.log").write_text("2026-12-13T00:00:00 SQ_START host\n2026-12-13T00:00:02 SQ_NAS_SLOW x\n2026-12-13T00:00:03 SQ_DONE y\n")
rc, t = go(hosts, ("133",))
time.sleep(2)
waiting = any("ZQ_REPORT" in x for x in hosts["133"].lines) and not (d / "table/claims").exists()
hosts["133"].free = 5000
(d / "133/GO").write_text("by hand")
time.sleep(2)
gate = any("ZQ_CARD" in x for x in hosts["133"].lines) and not any("ZQ_STEP " in x for x in hosts["133"].lines)
hosts["133"].free = 20000
[x.join() for x in t]
case("shared queue ended with rows left: report and wait for GO; then the card gate; then it runs", waiting and gate and rc["133"] == 0, hosts["133"].lines[-1])
d, hosts, rc, rc2 = None, None, None, None
d, hosts = package("g1", ["zero 06 0 14", "zero 06 14 28"], {"139": {"zero32": "one_bit"}})
for x in hosts:
    hosts[x].c.update(zero_check=True, share_log=None)
rc, t = go(hosts, ("139",))
[x.join() for x in t]
again = Host("139", hosts["139"].c)
rc2, t = go({"139": again}, ("139",))
[x.join() for x in t]
made = len(list((d / "out_139/order").glob("zero32_*")))
case("G-1 one bit of one action differs on this card: no segment is started, the check is not repeated", rc["139"] == 4 and rc2["139"] == 4 and made == 1 and not any("zero_share" in x or "ZQ_STEP 06_seg_0000_0014 " in x for x in hosts["139"].lines + again.lines), hosts["139"].lines[-1])
rc, t = go(hosts, ("133",))
[x.join() for x in t]
text = "\n".join(hosts["133"].lines)
case("G-1 the check passes: the receipt is held against this card again before the segment starts", rc["133"] == 0 and len(list((d / "out_133/order").glob("zero32_*"))) == 1 and text.index("ZQ_STEP 06_zero32") < text.index("ZQ_STEP 06_seg_0014_0028_hostcheck") < text.index("ZQ_STEP 06_seg_0014_0028 ")
     and "ZQ_TURN started by the waiter" in text, hosts["133"].lines[-1])
d, hosts = package("late", ["zero 06 0 14"])
for x in hosts:
    hosts[x].c.update(zero_check=True, share_log=None)
keep = Q.Queue.host_check
Q.Queue.host_check = lambda self, *a: (keep(self, *a), time.sleep(1.1), (RT / "shared/src/module.py").write_text("x = 2"))[0]
rc, t = go(hosts, ("139",))
[x.join() for x in t]
Q.Queue.host_check = keep
case("G-1 the environment changed after the check of this card: the segment is not started", rc["139"] == 4 and not any("ZQ_STEP 06_seg_0000_0014 " in x for x in hosts["139"].lines), hosts["139"].lines[-1])
d, hosts = package("limit", ["zero 06 0 14"])
for x in hosts:
    hosts[x].c.update(share_log=None, card_wait_max_s=1)
hosts["139"].free = 5000
rc, t = go(hosts, ("139",))
[x.join() for x in t]
case("the card stays full longer than the limit: the queue ends, nothing is started", rc["139"] == 4 and not any("ZQ_STEP " in x for x in hosts["139"].lines), hosts["139"].lines[-1])
d, hosts = package("claims", ["zero 06 0 14"])
claim_row.take("133-1", "133", hosts["133"].c["table_sha"], d / "table")
tab = d / "table"
case("claim table: the same token gives the same row, another digest is refused", claim_row.take("133-1", "133", hosts["133"].c["table_sha"], tab) == "CLAIMED zero 06 0 14" and claim_row.take("9", "133", "0", tab).startswith("CLAIM_REFUSED"))
print("TEST_QUEUE_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)), flush=True)
sys.exit(0 if all(RES) else 1)
