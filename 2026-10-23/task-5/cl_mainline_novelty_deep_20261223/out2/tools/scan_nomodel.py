# -*- coding: utf-8 -*-
"""List papers judged 没有做 that vary the input and also mention an answer that needs no trained predictor (constant velocity, Kalman, linear, nearest neighbour ...)."""
import json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = json.load(open(H + "/records/readings.json", encoding="utf-8")); n = 0
P = re.compile(r"constant[- ]?(?:velocity|acceleration|speed|turn)|\bCVM\b|\bCTRV\b|\bCTRA\b|kalman|linear (?:extrapolat|regress|model|interpol)|kinematic (?:model|baseline|rule)|dead reckoning|persistence|\bIDM\b|nearest neighbou?r", re.I)
for e in R:
    if e["verdict"] != "没有做" or e["sides"] not in ("input", "both"): continue
    L = open(H + "/" + e["file"], encoding="utf-8").read().split("\n"); ref = next((i for i in range(len(L) - 1, len(L) // 3, -1) if re.match(r"\s*(references|bibliography)\s*$", L[i], re.I)), len(L)); hit = [(i + 1, L[i].strip()[:110]) for i in range(ref) if P.search(L[i])]
    inT = [(t["where"][:60], t["lines"], t["compares"][:170]) for t in e["tables_checked"] if P.search(t["where"] + " " + t["compares"]) or any(int(a) <= h[0] <= int(b) for h in hit for a, b in re.findall(r"(\d+)\s*[-–]\s*(\d+)", t["lines"]))]
    if inT: n += 1; print("\n## %s %s | %s\n  TABLES %s\n  HITS %s" % (e["uids"][0], e["title"][:80], e["sides"], inT[:4], hit[:6] if len(sys.argv) > 1 else [h[0] for h in hit[:12]]))
print("\npapers:", n)
