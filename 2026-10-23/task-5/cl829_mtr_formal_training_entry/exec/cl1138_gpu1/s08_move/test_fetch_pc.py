"""PC rehearsal of fetch_refs.py, pick_refs_139.py and the send scripts, servers as folders behind fake_host.py.   usage: python -B test_fetch_pc.py NEW_FOLDER"""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

H, ROOT, RES = Path(__file__).resolve().parent, Path(sys.argv[1]).resolve(), []
ROOT.mkdir(parents=True)
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def case(name, ok, text):
    RES.append(bool(ok))
    print("CASE", "PASS" if ok else "FAIL", name, "|", text.strip().replace("\n", " / ")[-400:], flush=True)


def run(name, hurt=lambda d: None, other_ledger=False):
    w = ROOT / name
    d = w / "133/thsxw_mtr_womd08_139_20261212/production/formal"      # fake_host.py keeps /var/tmp under this name for every host
    (d / "w").mkdir(parents=True)
    (w / "241/cl1138_gpu1/s08/ref_formal/w").mkdir(parents=True)
    picks, rows = {k * 5858 // 32 for k in range(32)}, []
    for k in range(5858):
        raw = os.urandom(300_000) if k in picks else b""
        n = "w/%05d.npz" % k
        if k in picks:
            (d / n).write_bytes(raw)
        rows.append({"file": n, "sha256": sha(raw), "n_actions": 3, "window_id": str(k)})
    led = "".join(json.dumps(r) + "\n" for r in rows).encode()
    (d / "LEDGER.jsonl").write_bytes(led)
    (w / "ledger.jsonl").write_bytes(led + (b"\n" if other_ledger else b""))
    hurt(d)
    fake = [sys.executable, str(H / "fake_host.py")]
    (w / "conf.json").write_text(json.dumps({"cmd139": fake + ["139", str(w)], "formal139": "/var/tmp/thsxw_mtr_womd08_139_20261212/production/formal", "ref241": "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08/ref_formal"}))
    r = subprocess.run([sys.executable, "-I", "-B", str(H / "fetch_refs.py"), str(w / "conf.json"), str(w / "ledger.jsonl"), str(w / "refs")], capture_output=True, text=True)
    return w, d, r, lambda f: subprocess.run(fake + ["241", str(w), "--script", str(f), "--timeout", "9"], capture_output=True, text=True)


w, d, r, send = run("good")
case("32 shards fetched, compared, four scripts written", r.returncode == 0 and "FETCH_OK shards 32" in r.stdout and len(list((w / "refs").glob("send_2_*.sh"))) == 4, r.stdout + r.stderr)
out = [send(w / ("refs/send_2_%d.sh" % k)) for k in (1, 2, 3, 4)]
there = w / "241/cl1138_gpu1/s08/ref_formal/w"
case("the four scripts through a pipe: 32 shards on 241, every one the bytes of 139", all("REFS_OK" in x.stdout for x in out) and {p.name: sha(p.read_bytes()) for p in there.iterdir()} == {p.name: sha(p.read_bytes()) for p in (d / "w").iterdir()}, out[-1].stdout + out[-1].stderr)
x = send(w / "refs/send_2_1.sh")
case("the same part a second time: refused", "REFS_OK" not in x.stdout, x.stdout + x.stderr)
w, d, r, send = run("bad_send")
p = w / "refs/send_2_3.sh"
t = p.read_bytes()
i = len(t) // 2
p.write_bytes(t[:i] + (b"A" if t[i:i + 1] != b"A" else b"B") + t[i + 1:])
x = send(p)
case("one character of the carrier changed on the way: the digests on 241 differ, no REFS_OK", "REFS_OK" not in x.stdout, x.stdout + x.stderr)
w, d, r, send = run("shard", lambda d: (d / "w/00183.npz").write_bytes(b"x"))
case("a shard on 139 differs from its ledger: refused", r.returncode == 4 and "a shard differs" in r.stdout and not (w / "refs/w").exists(), r.stdout)
w, d, r, send = run("ledger", other_ledger=True)
case("the formal ledger on 139 is not the PC's: refused", r.returncode == 4 and "another digest" in r.stdout, r.stdout)
print("TEST_FETCH_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)), flush=True)
sys.exit(0 if all(RES) else 1)
