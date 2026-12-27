"""The check lines of the zero row so far. usage: python -I -B sum_check.py READING OUT"""
import base64, hashlib, json, lzma, sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8").replace("\r", "")
raw = lzma.decompress(base64.b32decode("".join(t.split("CHECK_B64\n")[1].split("CHECK_B64_END")[0].split())))
assert hashlib.sha256(raw).hexdigest() in t
Path(sys.argv[2]).write_bytes(raw)
L = {}
for x in raw.decode().splitlines():
    d = json.loads(x); L[d["ordinal"]] = d
R = [d for d in L.values() if d.get("R")]
g = lambda d: d["R"]
print("CHECK windows %d, V passed in %d, with N1 rows %d" % (len(L), sum(d["V"]["pass"] for d in L.values()), len(R)))
print("CHECK R: six modes above 1e-3 m in %d, above 1e-4 m in %d, largest %.6f m, Top-1 differs in %d windows, largest probability difference %.2e" % (sum(g(d)["max_six_m"] > 1e-3 for d in R), sum(g(d)["max_six_m"] > 1e-4 for d in R), max(g(d)["max_six_m"] for d in R), sum(g(d)["top1_differs"] > 0 for d in R), max(g(d)["max_prob"] for d in R)))
