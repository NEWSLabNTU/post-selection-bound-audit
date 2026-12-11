"""Offline review of recorded SSH attempts. No connection or remote output reads."""
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).parent / "cl131_post_seed2_tools/phase_b/ssh_log"
index = (root / "index.jsonl").read_bytes()
rows = sorted((row for row in map(json.loads, index.splitlines())
               if row["host"] == "10.4.42.241" and
               "2026-11-20" <= row["start"][:10] <= "2026-11-25"),
              key=lambda row: row["start"])
print("Index SHA", hashlib.sha256(index).hexdigest(), "through", rows[-1]["start"])
for row in rows:
    err = b""
    if row["rc"] != 0:
        err = (root / ("%04d_%s" % (row["n"], row["host"])) / "stderr.txt").read_bytes()
    row["kind"] = ("ok" if row["rc"] == 0 else
                   "connect_timeout" if re.search(rb"connect to host 10\.4\.42\.241 port 22: Connection timed out", err, re.I) else
                   "auth_rejected" if b"Permission denied (" in err else
                   "wrapper_timeout" if row["rc"] == "timeout" else "other")
    row["dt"] = datetime.fromisoformat(row["start"])
for date in sorted({r["start"][:10] for r in rows}):
    day = [r for r in rows if r["start"].startswith(date)]
    print(date, len(day), dict(Counter(r["kind"] for r in day)))
    misses = [r for r in day if r["kind"] == "connect_timeout"]
    for i,r in enumerate(misses):
        if i and r["dt"]-misses[i-1]["dt"] <= timedelta(minutes=40):
            continue
        before = [p for p in rows if r["dt"]-timedelta(minutes=60) <= p["dt"] < r["dt"]]
        print("  episode",r["n"],r["start"],"prior-hour",len(before),"distinct payloads",
              len(set(p["request_sha256"] for p in before)))
    if misses:
        print("  first/last",[(r["n"],r["start"][11:19]) for r in (misses[0],misses[-1])])
    densest=max(sum(r["dt"]-timedelta(minutes=60)<p["dt"]<=r["dt"] for p in day) for r in day)
    print("  peak rolling hour (within day)",densest)
print("w03 payload by day",Counter((r["start"][:10],r["kind"]) for r in rows if r["request_sha256"].startswith("b2b7ea6f39532f1d")))
