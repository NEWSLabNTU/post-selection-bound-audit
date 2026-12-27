# -*- coding: utf-8 -*-
"""Join every returned entry (interfaces: saved raw answers; web search: this session's own transcript) into one list of distinct works and mark
which are already opened in the first delivery's merged record. Output: records/items.json"""
import collections, glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import b_lit2 as L
H = L.OUT2; O1 = os.path.join(os.path.dirname(H), "out")
tkey = lambda s: re.sub(r"[^a-z0-9]", "", html.unescape(s or "").lower())[:45]
def nid(s): return re.sub(r"v\d+$", "", re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|https?://arxiv\.org/abs/|arxiv:|doi:)", "", (s or "").strip().lower())).replace("10.48550/arxiv.", "")
def zen(b):
    j = json.loads(b); o = []
    for w in j["hits"]["hits"]:
        m = w["metadata"]; o.append({"id": "doi:" + (w.get("doi") or m.get("doi") or ""), "title": L.clean(m.get("title")), "year": (m.get("publication_date") or "")[:10], "by": (m.get("creators") or [{}])[0].get("name", ""), "venue": "Zenodo", "abs": L.clean(m.get("description"))})
    return j["hits"]["total"], o
works = []; byid = {}; bytitle = {}; nret = 0
def add(i, sel, ch, rank):
    ids = [x for x in (i["id"], i.get("alt")) if x and x not in ("doi:", "arXiv:")]; tk = tkey(i["title"])
    w = next((byid[nid(x)] for x in ids if nid(x) in byid), None) or (bytitle.get(tk) if len(tk) >= 25 else None)
    if w is None: w = {"uid": "W%04d" % (len(works) + 1), "ids": [], "title": i["title"], "year": i["year"], "by": i["by"], "venue": i.get("venue", ""), "abs": "", "oa": [], "seen": []}; works.append(w)
    for x in ids:
        if x not in w["ids"]: w["ids"].append(x)
        byid.setdefault(nid(x), w)
    if tk: bytitle.setdefault(tk, w)
    if len(i.get("abs") or "") > len(w["abs"]): w["abs"] = i["abs"]
    if len(i["title"]) > len(w["title"]) and not w["title"]: w["title"] = i["title"]
    if i.get("oa") and i["oa"] not in w["oa"]: w["oa"].append(i["oa"])
    w["seen"].append("%s/%s/%d" % (sel, ch, rank))
allrec = []
for p in sorted(glob.glob(H + "/records/searchlog/rerun_*.jsonl")):
    for l in open(p, encoding="utf-8"):
        r = json.loads(l); allrec.append(r)
        if r["hits"] is None: continue
        b = open(os.path.join(H, r["raw"]), "rb").read(); _, its = (zen if r["channel"] == "zenodo" else L.PARSE[r["channel"]])(b)
        for k, i in enumerate(its, 1): nret += 1; add(i, r["sel"] or r["for"], r["channel"], k + r["start"])
# web searches of this session with exactly the text of a selected search
S = {s["norm"]: s["sel"] for s in json.load(open(H + "/records/selected.json", encoding="utf-8"))}
T = "C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/872c300e-77fd-4ac5-8c01-f3f32c6c5c7e.jsonl"; q = {}; web = 0; wrec = []
last = ""
for l in open(T, encoding="utf-8"):
    try: r = json.loads(l)
    except ValueError: continue
    last = r.get("timestamp") or last; c = (r.get("message") or {}).get("content")
    if not isinstance(c, list): continue
    for x in c:
        if not isinstance(x, dict): continue
        if x.get("type") == "tool_use" and x.get("name") == "WebSearch": q[x["id"]] = (last, x["input"])
        if x.get("type") == "tool_result" and x.get("tool_use_id") in q:
            ts, i = q.pop(x["tool_use_id"]); sel = S.get(re.sub(r"\s+", " ", i["query"]).strip().lower())
            if not sel or ts < "2026-12-23T15:20": continue
            t = json.dumps(x.get("content"), ensure_ascii=False).replace('\\"', '"'); n = 0; got = set()
            for ti, u in re.findall(r'\{"title":"(.*?)","url":"(https?://[^"]+)"\}', t):
                m = re.search(r"arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})", u) or re.search(r"arxiv\.org/pdf/(\d{4}\.\d{4,5})", u); d = "arXiv:" + m.group(1) if m else u
                if d in got: continue
                got.add(d); n += 1; web += 1; add({"id": d, "title": "" if re.fullmatch(r"(?:\w+\.)*arxiv\.org", ti) or ti.startswith(("License", "close this")) else ti, "year": "", "by": "", "abs": ""}, sel, "web", n)
            wrec.append({"time": ts, "sel": sel, "query": i["query"], "mode": i["mode"], "returned": n, "ids": sorted(got)})
json.dump(wrec, open(H + "/records/websearch_rerun.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(H + "/records/searchlog_rerun_all.jsonl", "w", encoding="utf-8", newline="\n").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in allrec))
M = json.load(open(O1 + "/records/merged.json", encoding="utf-8")); mid = {}; mt = {}
for k, p in M["papers"].items():
    if not p["opened_by"]: continue
    for i in p["ids"]: mid.setdefault(nid(i), p)
    mt.setdefault(tkey(p["title"]), p)
ao = M["abstract_only"]; aot = json.dumps(ao, ensure_ascii=False).lower()
for w in works:
    p = next((mid[nid(x)] for x in w["ids"] if nid(x) in mid), None) or (mt.get(tkey(w["title"])) if len(tkey(w["title"])) >= 20 else None)
    w["merged_key"] = p["keys"][0] if p else ""; w["abstract_only_before"] = any(len(nid(x)) > 8 and nid(x) in aot for x in w["ids"])
json.dump(works, open(H + "/records/items.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("returned by interfaces", nret, "| web searches", len(wrec), "links", web, "| distinct works", len(works), "| already opened before", sum(bool(w["merged_key"]) for w in works), "| only abstract before", sum(w["abstract_only_before"] and not w["merged_key"] for w in works), "| with abstract", sum(bool(w["abs"]) for w in works))
