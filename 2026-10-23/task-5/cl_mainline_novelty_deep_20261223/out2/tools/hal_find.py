# -*- coding: utf-8 -*-
"""Ask the public HAL interface for open files of the theses (theses.fr shows only an empty page). One request for all titles."""
import json, os, sys, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import b_lit3 as L
W = {w["uid"]: w for w in json.load(open(L.OUT2 + "/records/items_dom.json", encoding="utf-8"))}; T = ["W0387", "W0164", "W0161", "W0418", "W0249", "W0555", "W0127", "W0422"]
q = " OR ".join('title_t:"%s"' % W[u]["title"].replace('"', "").replace(":", " ")[:120] for u in T); r, st, o = L.fetch("https://api.archives-ouvertes.fr/search/?" + up.urlencode({"q": q, "rows": 20, "fl": "title_s,authFullName_s,fileMain_s,uri_s,producedDateY_i,docType_s", "wt": "json"}), "oa", "lookup", expect_api=True)
print(st); [print(d.get("docType_s"), d.get("producedDateY_i"), (d.get("title_s") or [""])[0][:90], "|", (d.get("authFullName_s") or [""])[0], "|", d.get("fileMain_s"), d.get("uri_s")) for d in (r.json()["response"]["docs"] if o == "ok" else [])]
