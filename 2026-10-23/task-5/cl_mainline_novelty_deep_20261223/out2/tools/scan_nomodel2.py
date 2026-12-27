# -*- coding: utf-8 -*-
"""Rest of scan_nomodel: papers judged 没有做 that vary the input, where a no-model answer is mentioned in the results half of the text but not inside a checked table."""
import json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = json.load(open(H + "/records/readings.json", encoding="utf-8")); n = 0
P = re.compile(r"constant[- ]?(?:velocity|acceleration|speed|turn)|\bCVM\b|\bCTRV\b|\bCTRA\b|kalman|linear (?:extrapolat|regress)|kinematic (?:model|baseline|rule)|dead reckoning|persistence", re.I)
for e in R:
    if e["verdict"] != "没有做" or e["sides"] not in ("input", "both"): continue
    L = open(H + "/" + e["file"], encoding="utf-8").read().split("\n"); ref = next((i for i in range(len(L) - 1, len(L) // 3, -1) if re.match(r"\s*(references|bibliography)\s*$", L[i], re.I)), len(L)); hit = [(i + 1, L[i].strip()[:120]) for i in range(int(ref * .4), ref) if P.search(L[i])]
    rng = [(int(a), int(b)) for t in e["tables_checked"] for a, b in re.findall(r"(\d+)\s*[-–]\s*(\d+)", t["lines"])]; hit = [h for h in hit if not any(a <= h[0] <= b for a, b in rng)]
    if hit: n += 1; print("%s %s | %s" % (e["uids"][0], e["title"][:70], " || ".join("%d %s" % h for h in hit[:4])))
print("papers:", n)
