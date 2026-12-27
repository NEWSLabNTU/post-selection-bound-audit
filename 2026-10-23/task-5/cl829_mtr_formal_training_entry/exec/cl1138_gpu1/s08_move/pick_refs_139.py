"""CL1154 section 2, on 139, reading only (stdin of python3): the 32 formal shards of seed 08 by the rule k * 5858 // 32, each compared with the formal ledger, as one tar stream on stdout.
usage: python3 -I -B - FORMAL_DIR LEDGER_SHA"""
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

d, want = Path(sys.argv[1]), sys.argv[2]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
led = (d / "LEDGER.jsonl").read_bytes()
if sha(led) != want:
    sys.exit("PICK_REFUSED the formal ledger has another digest")
rows = [json.loads(x) for x in led.splitlines()]
out = tarfile.open(fileobj=sys.stdout.buffer, mode="w|")
for p in (rows[k * 5858 // 32] for k in range(32)):
    raw = (d / p["file"]).read_bytes()
    if sha(raw) != p["sha256"]:
        sys.exit("PICK_REFUSED a shard differs from the ledger: " + p["file"])
    i = tarfile.TarInfo(p["file"])
    i.size, i.mode = len(raw), 0o600
    out.addfile(i, io.BytesIO(raw))
out.close()
print("PICK_OK 32", file=sys.stderr)
