import os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import b_lit3 as L
u = json.load(open(L.OUT2 + "/fulltext/n_neurips_day/meta.json", encoding="utf-8"))["requests"][-1]["url"]; print(u); r, st, o = L.fetch(u, "named", "open", timeout=60)
t = r.text; print(st, len(t))
for k in ("EARefiner", "DSBTR", "Trajectory Refiner"):
    for m in re.finditer(k, t): print(k, re.findall(r'href="([^"]*poster/\d+[^"]*)"', t[max(0, m.start() - 900):m.start() + 300])[-3:], re.sub(r"\s+", " ", t[m.start():m.start() + 100]))
