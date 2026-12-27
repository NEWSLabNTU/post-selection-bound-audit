import hashlib, json, shutil, subprocess, sys
from pathlib import Path
src, T = Path(sys.argv[1]), Path(sys.argv[2]); T.mkdir(); ok = []
def run(name, ch):
    d = T / name; d.mkdir(); (d / "n2").mkdir()
    for f in ("SEG_VERIFIED.json", "SHA256SUMS.txt", "n2/LEDGER.jsonl", "R_WINDOWS.jsonl"): shutil.copyfile(src / f, d / f)
    W = [json.loads(x) for x in (d / "R_WINDOWS.jsonl").read_text().splitlines()]; n2 = {x["window_id"]: x["n_rows"] for x in map(json.loads, (d / "n2/LEDGER.jsonl").read_text().splitlines())}
    old = hashlib.sha256((d / "R_WINDOWS.jsonl").read_bytes()).hexdigest(); ch(W, n2)
    raw = "".join(json.dumps(x, sort_keys=True) + "\n" for x in W).encode(); (d / "R_WINDOWS.jsonl").write_bytes(raw)
    s = (d / "SHA256SUMS.txt").read_text(); (d / "SHA256SUMS.txt").write_bytes((s.replace(old, hashlib.sha256(raw).hexdigest()) if name != "sums" else s).encode())
    r = subprocess.run([sys.executable, "-I", "-B", str(Path(__file__).with_name("check_cause.py")), str(d)], capture_output=True, text=True); return r.returncode, r.stdout
def full(W, n): W[2]["full_batches_max_64_m"] = 2e-4
def top(W, n): W[2]["full_batches_top1_differs"] = 1
def same(W, n): W[2]["last_batch_rows"] = min(128, n[W[2]["window_id"]])
def r128(W, n): W[2].update(last_batch_rows=128, max_64_m=2e-5, max_six_m=0.0, top1_same=True); W[2]["pass"] = True
def sums(W, n): W[2]["max_64_m"] += 1e-9
for name, ch, want, word in (("good", lambda W, n: None, 0, " FOUND"), ("full", full, 4, "full batches"), ("top", top, 4, "Top-1 rows 1"), ("same", same, 4, "rows of the batch of S0"), ("r128", r128, 4, "differs at all"), ("sums", sums, 4, "CAUSE_REFUSED")):
    rc, t = run(name, ch); ok.append(rc == want and word in t); print("CASE", "PASS" if ok[-1] else "FAIL", name, rc, t.splitlines()[-1][:160])
print("TEST_CAUSE %d of %d" % (sum(ok), len(ok))); sys.exit(not all(ok))
