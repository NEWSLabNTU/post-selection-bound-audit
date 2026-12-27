# -*- coding: utf-8 -*-
"""For works to be opened that have a DOI and no body: (1) Europe PMC, one query for many DOIs, open-access full text ids; (2) Crossref record of the DOI: licence and pdf links. -> records/oa_links.json"""
import json, os, re, sys, urllib.parse as up, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import b_lit2 as L
H = L.OUT2; W = {w["uid"]: w for w in json.load(open(H + "/records/items_dom.json", encoding="utf-8"))}; F = {}
for l in open(H + "/records/fetch_status.jsonl", encoding="utf-8"): j = json.loads(l); F[j["uid"]] = j if j["ok"] or j["uid"] not in F else F[j["uid"]]
doi = lambda u: next((i[4:] for i in W[u]["ids"] if i.startswith("doi:")), ""); T = [u for u in F if not F[u]["ok"] and doi(u)]; R = {u: {} for u in T}
for k in range(0, len(T), 30):
    q = " OR ".join('DOI:"%s"' % doi(u) for u in T[k:k + 30]); r, st, out = L.fetch("https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + up.urlencode({"query": q, "format": "json", "pageSize": 100, "resultType": "lite"}), "oa", "lookup", expect_api=True)
    if out != "ok": print("europepmc", st); continue
    for x in r.json()["resultList"]["result"]:
        for u in T:
            if doi(u).lower() == (x.get("doi") or "").lower(): R[u]["epmc"] = {k2: x.get(k2) for k2 in ("pmcid", "isOpenAccess", "inEPMC")}
def cr(u):
    r, st, out = L.fetch("https://api.crossref.org/works/" + up.quote(doi(u), safe=""), "oa", "lookup", expect_api=True)
    if out == "ok":
        m = r.json()["message"]; R[u]["lic"] = sorted({x["URL"] for x in m.get("license", []) if "creativecommons" in x["URL"]}); R[u]["links"] = [(x.get("content-type"), x["URL"]) for x in m.get("link", [])]
    else: R[u]["cr"] = st
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(cr, T))
json.dump(R, open(H + "/records/oa_links.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("asked", len(T), "| in PMC", sum(bool((r.get("epmc") or {}).get("pmcid")) for r in R.values()), "| CC licence", sum(bool(r.get("lic")) for r in R.values()))
for u, r in R.items():
    if r.get("lic") or (r.get("epmc") or {}).get("pmcid"): print(u, W[u]["title"][:70], "|", r.get("epmc"), "|", r.get("lic", [""])[:1], "|", [x[1][:110] for x in r.get("links", [])][:2])
