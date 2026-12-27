"""Copy the 08 package as it lies on the PC (same relative place, tail08 without link08prod) and run its own 'issue' and 'collect'.
The transport program is not copied, so nothing can be contacted from here."""
import shutil, subprocess, sys, json, hashlib, difflib
from pathlib import Path
SRC = Path(r"D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt")
HERE = Path(__file__).resolve().parent
P = HERE / "cl1330_mt" / "tail08" / "ocert08_r3"
if not P.exists():
    P.mkdir(parents=True)
    for p in (SRC / "tail08" / "ocert08_r3").iterdir():
        shutil.copyfile(p, P / p.name)
(HERE / "cl1330_mt" / "link08prod").mkdir(exist_ok=True)          # sibling of tail08, as on the PC; empty on purpose
sha = lambda b: hashlib.sha256(b).hexdigest()
enc = lambda x: (json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()
ruling = b"synthetic ruling\n"
(HERE / "ruling.txt").write_bytes(ruling)
pkg = sha((P / "FILES").read_bytes())
g = dict(attempt="ORDERCERT139_08", seed="08", verdict="PASS", package=pkg, from_ns=1797784341835774059, until_ns=1798473540000000000,
         k6_active=False, other_ram_bytes=0, other_gpu_mib=0, ruling=sha(ruling), old_hold="1" * 64, supplement="2" * 64, authority="3" * 64,
         delegated="99b858a540cd844dd75b61ed31eb9501efb3dea8036fb4dbfef15e3db3746562")
(HERE / "grant.json").write_bytes(enc(g))
pin = sha(enc(g))
for args in (["issue", pkg, str(HERE / "grant.json"), pin, str(HERE / "ruling.txt")],) * 2 + (["collect", pkg, str(HERE / "grant.json"), pin, "08", "t1"],):
    r = subprocess.run([sys.executable, "-B", str(P / "wire.py"), *args], capture_output=True, text=True)
    print(args[0], "rc", r.returncode, "| out", r.stdout.strip()[:120], "| err", r.stderr.strip().splitlines()[-1][:200])
print("dispatch left behind:", (P / "dispatch_cert08.sh").exists())
# is changes.diff the true difference of the two packages?
old, new = {}, {}
for d, src in ((old, SRC / "order139s08"), (new, SRC / "tail08" / "ocert08_r3")):
    for l in (src / "FILES").read_text().splitlines():
        h, n = l.split("  ")
        d[n] = (src / n).read_bytes()
        assert sha(d[n]) == h
out = []
for n in sorted(set(old) | set(new)):
    a, b = old.get(n, b"").decode("utf-8-sig").splitlines(True), new.get(n, b"").decode("utf-8-sig").splitlines(True)
    out.extend(difflib.unified_diff(a, b, "before/" + n if n in old else "/dev/null", "after/" + n if n in new else "/dev/null"))
print("changes.diff is the true difference:", "".join(out).encode() == (SRC / "tail08" / "ocert08_r3" / "changes.diff").read_bytes())
