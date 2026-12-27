# -*- coding: utf-8 -*-
"""For works known only by a DOI: ask arXiv for preprints with the same title, eight titles per request. -> records/arxiv_by_title.json {uid: arXiv id}"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import b_lit2 as L
H = L.OUT2; W = {w["uid"]: w for w in json.load(open(H + "/records/items_dom.json", encoding="utf-8"))}; todo = json.load(open(H + "/records/open_list.json"))
tk = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower()); cl = lambda s: re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", s)).strip()
P = os.path.join(H, "records", "arxiv_by_title.json"); D = json.load(open(P)) if os.path.exists(P) else {"map": {}, "asked": []}
T = [u for u in todo if not any(i.startswith("arXiv:") for i in W[u]["ids"]) and len(tk(W[u]["title"])) > 25 and u not in D["asked"]]; bad = 0
for k in range(0, len(T), 8):
    g = T[k:k + 8]; q = " OR ".join('ti:"%s"' % cl(W[u]["title"])[:180] for u in g); r = L.search_once("bytitle", "arxiv", q, 40, scope="1")
    if not r or r["hits"] is None: bad += 1; print("no answer for group", k // 8, r and r["status"], flush=True); 
    if bad >= 2: break
    if not r or r["hits"] is None: continue
    for u in g:
        D["asked"].append(u); m = next((i for i in r["_items"] if tk(i["title"])[:70] == tk(W[u]["title"])[:70]), None)
        if m: D["map"][u] = m["id"]
    json.dump(D, open(P, "w"), indent=0)
print("titles asked", len(D["asked"]), "of", len(T), "preprints found", len(D["map"]))
