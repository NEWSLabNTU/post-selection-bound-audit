"""PC rehearsal of nas_copy.py with small folders.   usage: python -B test_nas_copy_pc.py NEW_FOLDER"""
import contextlib
import hashlib
import io
import json
import os
import shutil
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path[:0] = [str(H), str(H.parent.parent / "cl1123_zero")]
import nas_copy as M

M.FLOOR = 1
ROOT, RES = Path(sys.argv[1]).resolve(), []
ROOT.mkdir(parents=True)
sha = lambda b: hashlib.sha256(b).hexdigest()


def case(name, ok, text):
    RES.append(bool(ok))
    print("CASE", "PASS" if ok else "FAIL", name, "|", " / ".join(text.splitlines()[-3:])[-420:], flush=True)


def world(name, folders=(("zero/seg_0000_0750", "SEG_VERIFIED.json"), ("zero/seg_0750_1500", "SEG_VERIFIED.json"), ("order/ledger", "ORDER_VERIFIED.json"))):
    w, pairs = ROOT / name, []
    for f, receipt in folders:
        d = w / "241" / f
        (d / "n1/w").mkdir(parents=True)
        for k in range(5):
            (d / "n1/w" / ("%d.npz" % k)).write_bytes(os.urandom(20000 + k))
        (d / "n1/LEDGER.jsonl").write_bytes(b"{}\n")
        sums = "".join("%s  %s\n" % (sha(p.read_bytes()), p.relative_to(d).as_posix()) for p in sorted(d.rglob("*")) if p.is_file()).encode()
        (d / "SHA256SUMS.txt").write_bytes(sums)
        (d / receipt).write_bytes(json.dumps({"pass": True, "sha256sums_sha256": sha(sums)}).encode())
        pairs.append([str(d), str(w / "nas" / f)])
    (w / "nas").mkdir()
    return w, pairs + [[str(w / "241/zero/seg_1500_2250"), str(w / "nas/zero/seg_1500_2250")]]


def said(f, *a):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = f(*a)
    return rc, out.getvalue()


state = lambda d: {p.relative_to(d).as_posix(): sha(p.read_bytes()) for p in sorted(d.rglob("*")) if p.is_file()}
w, pairs = world("good")
before = state(w / "241")
rc, t = said(M.copy, pairs, w / "SENT.json")
half = sorted(p.name for p in (w / "nas/zero").iterdir())
rc2, t2 = said(M.readback, pairs, w / "SENT.json", w / "READ.jsonl")
case("three folders written as .copying, read back, renamed; a folder that is not on 241 is named; 241 unchanged", rc == 0 and rc2 == 0 and half == ["seg_0000_0750.copying", "seg_0750_1500.copying"] and state(w / "241") == before
     and all(state(Path(a)) == state(Path(b)) for a, b in pairs[:3]) and "COPY_NOT_HERE" in t and len((w / "READ.jsonl").read_text().splitlines()) == 3 and not list(w.rglob("*.copying")), t2)
rc, t = said(M.copy, pairs, w / "SENT2.json")
rc2, t2 = said(M.readback, pairs, w / "SENT2.json", w / "READ2.jsonl")
case("both steps again: nothing is written twice, the final folders are read once more", rc == 0 and rc2 == 0 and t.count("COPY_EXISTS") == 3 and "COPY_WRITTEN" not in t, t + t2)
for name, hurt in (("bit", lambda d: (lambda p: p.write_bytes(p.read_bytes()[:-1] + bytes([p.read_bytes()[-1] ^ 1])))(d / "n1/w/3.npz")), ("short", lambda d: (lambda p: p.write_bytes(p.read_bytes()[:-7]))(d / "n1/w/4.npz")),
                   ("missing", lambda d: os.rename(d / "n1/w/2.npz", ROOT / "moved_away.npz")), ("extra", lambda d: (d / "n1/w/9.npz").write_bytes(b"x"))):
    w, pairs = world("nas_" + name)
    said(M.copy, pairs, w / "SENT.json")
    hurt(w / "nas/zero/seg_0750_1500.copying")
    rc, t = said(M.readback, pairs, w / "SENT.json", w / "READ.jsonl")
    case("the NAS holds something else (%s): read-back finds it, this folder keeps its .copying name, the others pass" % name, rc == 4 and t.count("READBACK_PASS") == 2 and "READBACK_BAD" in t and (w / "nas/zero/seg_0750_1500.copying").is_dir() and not (w / "nas/zero/seg_0750_1500").exists(), t)
w, pairs = world("both_changed")
said(M.copy, pairs, w / "SENT.json")
d = w / "nas/zero/seg_0000_0750.copying"
(d / "n1/w/0.npz").write_bytes(b"other")
sums = "".join("%s  %s\n" % (sha(p.read_bytes()), p.relative_to(d).as_posix()) for p in sorted(d.rglob("*")) if p.is_file() and p.name not in M.RECEIPTS and p.name != "SHA256SUMS.txt").encode()
(d / "SHA256SUMS.txt").write_bytes(sums)
(d / "SEG_VERIFIED.json").write_bytes(json.dumps({"pass": True, "sha256sums_sha256": sha(sums)}).encode())
rc, t = said(M.readback, pairs, w / "SENT.json", w / "READ.jsonl")
case("a folder that fits its own list but is not what 241 sent: refused", rc == 4 and "not what 241 sent" in t and d.is_dir(), t)
w, pairs = world("source")
p = w / "241/zero/seg_0000_0750/n1/w/1.npz"
p.write_bytes(p.read_bytes()[:-1] + b"?")
rc, t = said(M.copy, pairs, w / "SENT.json")
rc2, t2 = said(M.readback, pairs, w / "SENT.json", w / "READ.jsonl")
case("a file on 241 has not the digest of its list: the folder is not in SENT.json and never gets a final name", rc == 4 and "COPY_BAD" in t and len(json.loads((w / "SENT.json").read_text())) == 2 and not (w / "nas/zero/seg_0000_0750").exists(), t)
w, pairs = world("interrupted")
keep, n = M.put, []


def cut(src, dst, digest):
    n.append(1)
    if len(n) == 4:
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(src.read_bytes()[:100])
        raise KeyboardInterrupt
    return keep(src, dst, digest)


M.put = cut
try:
    said(M.copy, pairs, w / "SENT.json")
except KeyboardInterrupt:
    pass
M.put = keep
rc, t = said(M.copy, pairs, w / "SENT.json")
rc2, t2 = said(M.readback, pairs, w / "SENT.json", w / "READ.jsonl")
case("interrupted inside a file: called again it keeps the three complete files, writes the rest, the read-back passes", rc == 0 and rc2 == 0 and "kept 3 " in t, t)
w, pairs = world("space")
M.FLOOR = 10 ** 18
rc, t = said(M.copy, pairs, w / "SENT.json")
M.FLOOR = 1
case("not enough space on the NAS: refused, nothing is written", rc == 4 and "COPY_REFUSED" in t and not list((w / "nas").iterdir()), t)
w, pairs = world("receipt")
(w / "241/order/ledger/ORDER_VERIFIED.json").write_text(json.dumps({"pass": True, "sha256sums_sha256": "0" * 64}))
rc, t = said(M.copy, pairs, w / "SENT.json")
case("a receipt that names another list: the folder is not copied", rc == 4 and not (w / "nas/order").exists(), t)
print("TEST_NAS_COPY_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)), flush=True)
sys.exit(0 if all(RES) else 1)
