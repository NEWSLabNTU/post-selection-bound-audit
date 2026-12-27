# -*- coding: utf-8 -*-
"""Collect the second readers' entries and print them beside the first readers' levels. usage: show_second.py WF [all]"""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = "C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/872c300e-77fd-4ac5-8c01-f3f32c6c5c7e/subagents/workflows/"; w = sys.argv[1]
t = open(S + w + "/journal.jsonl", encoding="utf-8").read(); d = H + "/records/workflows/" + w; os.makedirs(d, exist_ok=True); open(d + "/journal.jsonl", "w", encoding="utf-8", newline="\n").write(t)
X = json.load(open(H + "/records/reads_raw.json", encoding="utf-8")); Y = {}
for l in t.splitlines():
    j = json.loads(l)
    if j.get("type") == "result":
        for p in j["result"]["papers"]: Y[p["uid"]] = p
json.dump(Y, open(H + "/records/second_raw.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); L = json.load(open(H + "/records/second_lists.json")); want = [u for l in L for u in l]; print("second entries", len(Y), "of", len(want), "missing", [u for u in want if u not in Y])
c = lambda p: "/".join(p["c%d" % i][:2] for i in range(1, 6)); agree = diff = 0
for u in want:
    if u not in Y: continue
    p = Y[u]; q = X.get(u); same = q and (q["verdict"], q["level"]) == (p["verdict"], p["level"]); agree += bool(same); diff += not same
    if not same or p["verdict"] == "做了" or len(sys.argv) > 2 or p["wrong_numbers"].strip().lower() not in ("", "none", "[]"):
        print("\n## %s %s\n first %s %s %s | second %s %s %s | %s\n EV: %s\n C5: %s\n AGAINST: %s\n WRONG: %s" % (u, (q or {"title": "RetroMotion"})["title"][:80], q and c(q), q and q["verdict"], q and q["level"], c(p), p["verdict"], p["level"], p["task"], p["evidence"], p["c5_words"], p["against"], p["wrong_numbers"]))
print("\nsame verdict and level:", agree, "different:", diff)
