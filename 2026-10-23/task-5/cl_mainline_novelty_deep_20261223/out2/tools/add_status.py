# -*- coding: utf-8 -*-
"""Register bodies that were fetched by hand under KEY_2 (open copies found later). usage: add_status.py KEY [KEY ...]"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import b_lit3 as L
W = {w["uid"]: w for w in json.load(open(L.OUT2 + "/records/items_dom.json", encoding="utf-8"))}; U = []
for k in sys.argv[1:]:
    u = k.split("_")[0].upper(); m = json.load(open("%s/fulltext/%s/meta.json" % (L.OUT2, k), encoding="utf-8")); n = max([v["chars"] for v in m.get("files", {}).values()] or [0])
    L.append(L.OUT2 + "/records/fetch_status.jsonl", {"uid": u, "title": W[u]["title"], "ok": n > 8000, "key": k, "via": m["requests"][-1]["url"], "how": "open copy found later: " + "; ".join("%s %s" % (q["status"], q["outcome"]) for q in m["requests"]), "chars": n})
    if n > 8000: U.append(u)
json.dump(U, open(L.OUT2 + "/records/read2_uids.json", "w")); print(U)
