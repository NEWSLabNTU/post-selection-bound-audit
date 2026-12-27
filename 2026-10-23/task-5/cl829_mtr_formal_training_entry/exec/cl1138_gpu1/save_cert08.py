"""Stores the two small files of the merged certificate of seed 08 from the stored answer, checks their digests against the ones read on 139, and prints what M-3 asks for.
usage: python -I -B save_cert08.py ANSWER.txt OUT_DIR"""
import base64
import hashlib
import json
import re
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace").splitlines()
want = {m.group(1): m.group(2) for m in (re.match(r"SHA (\S+) ([0-9a-f]{64})", x) for x in t) if m}
for n in ("READBACK.json", "RUN_IDENTITY.json"):
    raw = base64.b64decode(t[t.index("BEGIN " + n) + 1])
    assert hashlib.sha256(raw).hexdigest() == want[n], n
    (Path(sys.argv[2]) / n).write_bytes(raw)
    print("STORED", n, want[n], len(raw))
r, b = (json.loads((Path(sys.argv[2]) / n).read_bytes()) for n in ("RUN_IDENTITY.json", "READBACK.json"))
print("RUN_IDENTITY keys", sorted(r))
print("MERGED_PARTS", json.dumps(r["merged_parts"], sort_keys=True)[:3000])
print("READBACK keys", sorted(b))
print("READBACK", json.dumps({k: v for k, v in b.items() if not isinstance(v, (list, dict)) or len(json.dumps(v)) < 600}, sort_keys=True)[:3000])
