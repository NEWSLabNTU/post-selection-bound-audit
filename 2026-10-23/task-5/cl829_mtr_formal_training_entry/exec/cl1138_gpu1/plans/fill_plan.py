"""Fills @sha:path@ (path below exec) and @NOW@ in a plan and writes it under a new name.   usage: python -I -B fill_plan.py TEMPLATE OUT"""
import hashlib
import re
import sys
import time
from pathlib import Path

E = Path(__file__).resolve().parent.parent.parent
t = Path(sys.argv[1]).read_text(encoding="utf-8")
t = re.sub(r"@sha:([^@]+)@", lambda m: hashlib.sha256((E / m.group(1)).read_bytes()).hexdigest(), t).replace("@NOW@", time.strftime("%Y-%m-%d %H:%M:%S"))
out = Path(sys.argv[2])
assert not out.exists() and "@" not in t, "exists or a placeholder is left"
out.write_bytes(t.encode("utf-8"))
print(hashlib.sha256(out.read_bytes()).hexdigest(), out.name)
