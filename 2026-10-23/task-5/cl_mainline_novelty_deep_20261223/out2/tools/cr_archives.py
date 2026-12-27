"""Names of all saved bodies that hold a lone CR (read-only)."""
import json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); n = 0; X = json.load(open(H + "/records/readings.json", encoding="utf-8")); F = sorted({e["file"] for e in X if e["status"] == "读过正文" and e.get("file")})
for f in F:
    b = open(H + "/" + f, "rb").read(); c = b.count(b"\r") - b.count(b"\r\n")
    if c: n += 1; print(f, c)
print("bodies read", len(F), "with a lone CR", n)
