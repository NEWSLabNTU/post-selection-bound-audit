"""PC tests of CL1133 (H-1 to H-3) on the synthetic world of cl1123_zero/pc_world.py.   usage: python -B test_host_check_pc.py ROOT"""
import hashlib
import io
import json
import os
import shutil
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "cl1123_zero")]
import pc_world as W

ROOT = Path(sys.argv[1]).resolve()
ROOT.mkdir(parents=True)
RES = []


def case(name, ok, note=""):
    RES.append(bool(ok))
    print("CASE", "PASS" if ok else "FAIL", name, "|", str(note).strip().replace("\n", " ")[-300:], flush=True)


W.build(ROOT, 3)
RT = ROOT / "rt"
env = W.host_checks(ROOT, "good")
G = ROOT / "good"
RESULT = {"formal": "ZERO32_RESULT.json", "certificate": "CERT32_RESULT.json"}
for p in RESULT:
    c = json.loads((G / ("HOST_CHECK_%s.json" % p)).read_text())
    case("H-%d check of the %s packing passes on equal numbers, 32 windows, all rows" % (1 if p == "formal" else 2, p), c["pass"] and c["actions"] > 0 and not any(c["rows_differing_total"].values()), json.dumps(c["rows_differing_total"]))


def hc(name, receipt, packing, env=None):
    out = ROOT / (name + ".json")
    rc, text = W.call(ROOT, "host_check", "none", [RT, receipt, "06", packing, out], env)
    return rc, json.loads(out.read_text())["why"] if out.is_file() else text, out


def order(name, check, packing="formal", more=()):
    e = {"ORDER_HOST_CHECK": str(check)} if check else {}
    args = [RT, ROOT / name, "06", ROOT / "no_stop", ROOT / (name + "_ledgers")] + (["certificate", more[0]] if packing == "certificate" else [])
    rc, text = W.call(ROOT, "order_ledger", "none", args, dict(e, **(more[1] if len(more) > 1 else {})))
    return rc, text, (ROOT / name).exists()


# one bit of one action differs between this host and the reference
for p, folder, listing, program, args in (("formal", "ref_formal", RT / "ZERO_N2_WINDOWS_32.json", "zero32", lambda d: ["real", RT, RT / "ZERO_N2_WINDOWS_32.json", d]),
                                          ("certificate", "ref_cert", RT / "ref_cert/CERT_WINDOWS_32.json", "cert_check", lambda d: [RT, RT / "ref_cert", d, "06"])):
    keep = listing.read_bytes()
    picks = json.loads(keep)
    f = RT / folder / picks["windows"][17]["file"]
    old = f.read_bytes()
    with np.load(io.BytesIO(old)) as x:
        a = {k: x[k] for k in x.files}
    a["probs"][-1].view(np.uint32)[9] ^= 1
    buf = io.BytesIO()
    np.savez(buf, **a)
    f.write_bytes(buf.getvalue())
    picks["windows"][17]["sha256"] = hashlib.sha256(buf.getvalue()).hexdigest()
    listing.write_text(json.dumps(picks))
    d = ROOT / ("bit_" + p)
    rc, text = W.call(ROOT, program, "none", args(d))
    rc2, why, out = hc("hc_bit_" + p, d / RESULT[p], p)
    h = 1 if p == "formal" else 2
    case("H-%d one bit of one action differs: not passed, one row of probs reported" % h, rc2 == 4 and json.loads(out.read_text())["rows_differing_total"]["probs"] == 1 and (p == "formal" or rc == 4), why)
    if p == "formal":
        rc, text, made = order("no1", out)
        case("H-1 order ledger with that check: refused, nothing written", rc == 3 and not made, text)
    f.write_bytes(old)
    listing.write_bytes(keep)
    r = json.loads((G / p / RESULT[p]).read_text())
    r["summary"]["controls_failed_as_required"] = False
    (ROOT / ("ctl_%s.json" % p)).write_text(json.dumps(r))
    rc2, why, _ = hc("hc_ctl_" + p, ROOT / ("ctl_%s.json" % p), p)
    case("H-%d a negative control was not found: not passed" % h, rc2 == 4 and "controls" in str(why), why)

rc, text, made = order("no2", None)
case("H-1 no check at all: refused, nothing written", rc == 3 and not made, text)
rc2, why, _ = hc("hc_mix", G / "formal" / RESULT["formal"], "certificate")
case("H-2 the check of the formal packing offered for the certificate twin: not passed", rc2 == 4 and "packing" in str(why), why)
rc, text, made = order("no3", G / "HOST_CHECK_certificate.json")
case("H-1 the check of the certificate packing offered for the formal order ledger: refused", rc == 3 and not made, text)

# H-3
rc, text, made = order("no4", G / "HOST_CHECK_formal.json", more=(None, {"CUDA_VISIBLE_DEVICES": "GPU-B"}))
case("H-3 another card than the one checked: refused", rc == 3 and not made and "gpu_uuid" in text, text)
c = json.loads((G / "HOST_CHECK_formal.json").read_text())
c["host"] = "another"
(ROOT / "other_host.json").write_text(json.dumps(c))
rc, text, made = order("no5", ROOT / "other_host.json")
case("H-3 check made on another host: refused", rc == 3 and not made and "host" in text, text)
c = json.loads((G / "HOST_CHECK_formal.json").read_text())
c["checkpoint_sha256"] = "0" * 64
(ROOT / "other_ckpt.json").write_text(json.dumps(c))
rc, text, made = order("no6", ROOT / "other_ckpt.json")
case("H-3 check of another checkpoint: refused", rc == 3 and not made, text)
r = json.loads((G / "formal" / RESULT["formal"]).read_text())
r["code"]["entry.py"] = "0" * 64
(ROOT / "code.json").write_text(json.dumps(r))
rc2, why, _ = hc("hc_code", ROOT / "code.json", "formal")
case("H-3 another program than at the check: not passed", rc2 == 4 and "entry.py" in str(why), why)
lib = RT / "runtime/lib/module.py"
past = lib.stat().st_mtime
os.utime(lib, (time.time() + 5, time.time() + 5))
rc2, why, _ = hc("hc_env", G / "formal" / RESULT["formal"], "formal")
case("H-3 a file of the environment changed after the check: not passed", rc2 == 4 and "changed after the check" in str(why), why)
rc, text, made = order("no7", G / "HOST_CHECK_formal.json")
case("H-3 the environment changed between the passed check and the ledger: refused", rc == 3 and not made and "changed after the check" in text, text)
os.utime(lib, (past, past))
rc2, why, _ = hc("hc_again", G / "formal" / RESULT["formal"], "formal")
case("the environment as it was: passes again", rc2 == 0, why)
print("TEST_HOST_CHECK_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)), flush=True)
sys.exit(0 if all(RES) else 1)
