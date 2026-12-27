# -*- coding: utf-8 -*-
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); X = json.load(open(H + "/records/reads_raw.json", encoding="utf-8")); R = {u: e for e in json.load(open(H + "/records/readings.json", encoding="utf-8")) for u in e["uids"]}; W = {w["uid"]: w for w in json.load(open(H + "/records/items_dom.json", encoding="utf-8"))}
for u in sys.argv[1:]:
    e = R[u]; p = X[u]; print("\n## %s %s\n %s | %s | %s | %s | %s | %s\n SEEN %s\n IN %s\n OUT %s\n NOTE %s" % (u, e["title"], p["first_author"], p["year"], p["venue"], e["ids"][:4], e["url"], e["file"], [str(s)[:60] for s in W[u]["seen"][:6]], p.get("input_side", ""), p.get("output_side", ""), (p.get("note") or "")[:500]))
bad = {"forecastpeft": 0, "earefiner": 0, "retromotion": 0}
import re
for w in W.values():
    t = re.sub(r"[^a-z0-9]", "", (w["title"] or "").lower())
    if any(b in t for b in bad) or any(k in i for i in w["ids"] for k in ("2505.20414", "ICUS70319.2026.11800751", "icus70319.2026.11800751", "23009640", "2407.19564")): print("NAMED IN ITEMS", w["uid"], w["ids"], (w["title"] or "")[:90], w["dom"], w["merged_key"])
