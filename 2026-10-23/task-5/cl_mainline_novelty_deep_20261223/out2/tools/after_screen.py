# -*- coding: utf-8 -*-
"""Collect the screening codes from the workflow journal, verify that every paper got exactly one code, save the briefs as really sent,
and list the papers marked N* whose title or abstract holds a word of either side (for my own second look). usage: after_screen.py WORKFLOW_DIR"""
import collections, glob, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = sys.argv[1]
W = {w["uid"]: w for w in json.load(open(H + "/records/items_dom.json", encoding="utf-8"))}; code = {}; dup = []; out = []
for l in open(D + "/journal.jsonl", encoding="utf-8"):
    j = json.loads(l)
    if j.get("type") != "result": continue
    r = j["result"]
    for c in r["codes"]:
        u, k = c.split(":"); u = u.strip(); k = k.strip()
        if W[u]["dom"] is False: out.append(u); continue
        if u in code: dup.append(u)
        code[u] = k
    print("notes:", r["notes"])
L = [u for u, w in W.items() if w["dom"] is True]; print("in-domain", len(L), "coded", len(code), "missing", [u for u in L if u not in code], "double", dup, collections.Counter(code.values())); print("outside, to look at again:", len(out))
json.dump({"code": code, "outside": out}, open(H + "/records/screen_codes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
SIDE = re.compile(r"refin|correct|post-?process|post-?hoc|select|prun|filter|retriev|guid(?:ed|ance)|re-?rank|residual|adapt|calibrat|conformal|fus(?:e|ion)|frozen|plug|test-time|inference[- ]time|robust|mask|remov|denois|perturb|smooth|project|constraint|collision|ensembl|online|feedback|compensat|prompt|cooperat|V2X|occlu|missing|noisy|irrelevant|relevan", re.I)
S = [u for u, k in code.items() if k.startswith("N") and SIDE.search(W[u]["title"] + " " + W[u]["abs"])]
print("marked N but holding a side word:", len(S))
for u in S:
    w = W[u]; hits = sorted({m.group(0).lower() for m in SIDE.finditer(w["title"] + " " + w["abs"])}); print(u, code[u], w["year"][:4], w["title"][:95], "|", ",".join(hits)[:70])
print("---- outside list"); [print(u, W[u]["year"][:4], (W[u]["title"] or W[u]["ids"][0])[:120]) for u in out]
