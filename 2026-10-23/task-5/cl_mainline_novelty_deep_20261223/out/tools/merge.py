"""Merge finder results (workflow journals) into records/merged.json. usage: merge.py JOURNAL [JOURNAL...]"""
import json, re, sys, os, collections
sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
norm = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower())
papers = {}; web = []; refused = []; ab = []; leads = []; notes = {}
def results(p):
    for l in open(p, encoding="utf-8"):
        try: j = json.loads(l)
        except Exception: continue
        if j.get("type") == "result":
            r = j.get("result") if "result" in j else j.get("value")
            if isinstance(r, str):
                try: r = json.loads(r)
                except Exception: continue
            if isinstance(r, dict) and "opened" in r: yield j, r
n = 0
for p in sys.argv[1:]:
    for j, r in results(p):
        n += 1; who = r.get("who") or j.get("label") or j.get("agentId") or "agent%d" % n
        for o in r["opened"]:
            t = norm(o["title"])[:60]
            d = papers.setdefault(t, {"title": o["title"], "ids": [], "keys": [], "opened_by": [], "cands": []})
            d["ids"].append(o["id"]); d["keys"].append(o["key"])
            d["opened_by"].append({**{k: o.get(k) for k in ("first_author","year","venue","url","scope","could_compare","did_compare","level","also_D","one_line","key")}, "who": who})
        k2t = {o["key"]: norm(o["title"])[:60] for o in r["opened"]}
        for c in r["candidates"]:
            t = k2t.get(c["key"])
            if t: papers[t]["cands"].append({**c, "who": who})
            else: papers.setdefault("nokey_" + c["key"], {"title": "?" + c["key"], "ids": [], "keys": [c["key"]], "opened_by": [], "cands": []})["cands"].append({**c, "who": who})
        web += [{**q, "who": who} for q in r["web_queries"]]; refused += [(who, s) for s in r["refused_sites"]]
        ab += [{**a, "who": who} for a in r["abstract_only_or_failed"]]; leads += [(who, s) for s in r["leads"]]; notes[who] = r["notes"]
json.dump({"papers": papers, "web": web, "refused": refused, "abstract_only": ab, "leads": leads, "notes": notes}, open(os.path.join(OUT, "records", "merged.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
lv = collections.Counter()
for d in papers.values():
    ls = [c["level"] for c in d["cands"]] or [o["level"] for o in d["opened_by"]]
    d["best"] = min(ls, key="ABCDn".index if False else (lambda x: ["A","B","C","D","none"].index(x)))
    lv[d["best"]] += 1
print("agents", n, "unique papers", len(papers), dict(lv), "web queries", len(web), "abstract-only", len(ab), "leads", len(leads))
