"""Local test of facts_body_r1.py on a synthetic ledger: digests and headers right, a changed shard is reported, no predicted value printed. os.uname/os.nice are stubbed (Windows)."""
import hashlib, io, json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
d = Path(__file__).resolve().parent; t = Path(tempfile.mkdtemp(prefix="cl1118_facts_")); sh = lambda b: hashlib.sha256(b).hexdigest()
def npz(**k): b = io.BytesIO(); np.savez(b, **k); return b.getvalue()
led = t / "formal"; (led / "w").mkdir(parents=True); inp = t / "inputs"; (inp / "w").mkdir(parents=True); rows = []; items = []
for i, w in enumerate(("aa", "bb", "cc")):
    side = np.frombuffer(json.dumps({"window_id": w, "post_ids": [1, 2], "secret": 98765.4321}).encode(), np.uint8)
    b = npz(side_json=side, traj=np.full((2 + i, 6, 80, 2), 1234.5678, np.float32), a_type=np.zeros(2 + i, np.int8)); (led / "w" / (w + ".npz")).write_bytes(b); rows.append({"window_id": w, "file": "w/%s.npz" % w, "sha256": sh(b), "n_actions": 2 + i})
    b = npz(s0_x=np.full((4, 11, 3), 1234.5678, np.float32)); (inp / "w" / (w + ".npz")).write_bytes(b); items.append({"file": "w/%s.npz" % w, "sha256": sh(b), "meta": {"window_id": w, "target_id": 777123}})
(led / "LEDGER.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows)); (led / "HEADER.json").write_text("{}"); (led / "w" / "cc.npz").write_bytes(b"x")
(inp / "INPUT.json").write_text(json.dumps({"version": "v", "producer": "p", "windows": items})); (inp / "SELECTION.json").write_text(json.dumps({"windows": [{"window_id": x["meta"]["window_id"], "npz_sha256": x["sha256"]} for x in items]})); (inp / "BUILD_RECEIPT.json").write_text("{}")
(inp / "w" / "bb.npz").write_bytes((inp / "w" / "bb.npz").read_bytes() + b"z")
cfg = {"budget_s": 50, "folders": [{"tag": "T", "path": str(led), "files": ["LEDGER.jsonl", "HEADER.json", "READBACK.json"], "header_of": ["first", "bb"], "copy": ["HEADER.json"], "text": ["HEADER.json"]}, {"tag": "N", "path": str(t / "none"), "files": []}], "inputs": [{"tag": "I", "path": str(inp)}], "list": [str(t)], "sha": [str(led / "HEADER.json")]}
stub = "import os\nos.uname = lambda: type('u', (), {'nodename': 'local'})\nos.nice = lambda n: 0\n"
before = sorted(str(p) for p in t.rglob("*")); r = subprocess.run([sys.executable, "-B", "-", json.dumps(cfg)], input=(stub + (d / "facts_body_r1.py").read_text(encoding="utf-8")).encode(), capture_output=True); o = r.stdout.decode(); assert r.returncode == 0, r.stderr.decode()[-1500:]
assert sorted(str(p) for p in t.rglob("*")) == before
ok = lambda c, n: print("PASS" if c else "FAIL", n)
head = [json.loads(l.split(" ", 2)[2]) for l in o.splitlines() if l.startswith("SHARD_HEAD T")]; m = {x["name"]: x for x in head[0]["members"]}
ok(m["traj"]["shape"] == [2, 6, 80, 2] and m["traj"]["dtype"] == "<f4" and m["side_json"]["dtype"] == "|u1" and head[0]["equals_ledger_row"] is True, "header of the first window"); ok(head[1]["members"][1]["shape"][0] == 3, "named window")
ok(head[0]["side_json_keys"] == {"window_id": "str", "post_ids": "list[2]", "secret": "float"}, "side_json key names only"); ok(not any(s in o for s in ("1234.5", "98765", "777123")), "no stored value printed")
ok("FILE T READBACK.json ABSENT" in o and "FOLDER N" in o and "ABSENT" in o, "absent files named"); ok('"checked": 3, "differing": 1' in o and '"rows": 3' in o, "changed input shard found")
rows[0]["sha256"] = "0" * 64; (led / "LEDGER.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows)); r = subprocess.run([sys.executable, "-B", "-", json.dumps(cfg)], input=(stub + (d / "facts_body_r1.py").read_text(encoding="utf-8")).encode(), capture_output=True); ok('"equals_ledger_row": false' in r.stdout.decode(), "wrong ledger digest reported")
