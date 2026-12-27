# -*- coding: utf-8 -*-
"""Second pass of the rerun, extra channels for the 22 free-text searches:
 part 'arxiv'  : the sentence as it stands to the arXiv interface, ranked by relevance (words joined by OR), first 50 entries
 part 'zenodo' : the sentence as it stands to the public Zenodo search, first 25 records (the closest title in the first delivery was on Zenodo); logged without a hit in the four main channels
 part 's2'     : Semantic Scholar for the searches not yet sent there"""
import hashlib, json, os, re, sys, time, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b_lit2 as L
part = sys.argv[1]; who = "rerun_p2" + part; S = [s for s in json.load(open(os.path.join(L.REC, "selected.json"), encoding="utf-8")) if s["syntax"] == "free"]
stop = 0
for o in S:
    q = o["query"]
    if part == "arxiv":
        r = L.search_once(who, "arxiv", " OR ".join("all:" + w for w in re.findall(r"[\w-]+", q) if len(w) > 2 and w.lower() not in ("and", "the", "with", "versus", "into", "should", "where", "enter")), 50, sel=o["sel"], orig=q, as_is=True)
    elif part == "s2":
        if stop >= 3: print(o["sel"], "not sent, channel closed"); continue
        r = L.search_once(who, "s2", q, 50, sel=o["sel"], orig=q, as_is=True)
        if r: stop = stop + 1 if r["status"] == "429" else 0
    else:
        u = "https://zenodo.org/api/records?" + up.urlencode({"q": q, "size": 25, "sort": "bestmatch"})
        x, st, out = L.fetch(u, who, "search", expect_api=True); hits = None; its = []; raw = sha = None
        if out == "ok":
            sha = hashlib.sha256(x.content).hexdigest(); raw = "records/raw/%s_zenodo_%s.json" % (who, sha[:16]); open(os.path.join(L.OUT2, raw), "wb").write(x.content)
            j = x.json(); hits = j["hits"]["total"]
            for w in j["hits"]["hits"]:
                m = w["metadata"]; its.append({"id": "doi:" + (w.get("doi") or m.get("doi") or ""), "title": L.clean(m.get("title")), "year": (m.get("publication_date") or "")[:10], "by": (m.get("creators") or [{}])[0].get("name", ""), "venue": "Zenodo", "abs": L.clean(m.get("description"))})
        r = {"time": L.now(), "who": who, "kind": "search", "scope": "1", "sel": None, "for": o["sel"], "orig": q, "channel": "zenodo", "mode": "zenodo", "as_is": True, "query": q, "from": None, "to": None, "start": 0, "hits": hits,
             "returned": len(its) if hits is not None else None, "status": st, "url": u, "raw": raw, "raw_sha256": sha, "ids": [i["id"] for i in its]}
        L.append(os.path.join(L.LOG, who + ".jsonl"), r)
    if r: print(o["sel"], r["channel"], r["hits"], r["returned"], r["status"], flush=True)
