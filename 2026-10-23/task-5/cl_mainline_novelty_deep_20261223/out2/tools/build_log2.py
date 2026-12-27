# -*- coding: utf-8 -*-
"""Build SEARCH_LOG_NOVELTY_DEEP_SUPP01_20261223.json in the format of the first log. Index searches and page requests come from records/searchlog/*.jsonl and records/requests.jsonl (written by the fetch tool at call time); web searches come from this session's own transcript, so the query text is exact."""
import collections, datetime, glob, json, os, re, sys
from urllib.parse import urlsplit
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = "C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/872c300e-77fd-4ac5-8c01-f3f32c6c5c7e.jsonl"
JL = lambda p: [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]; API = {"openalex": "api.openalex.org", "arxiv": "export.arxiv.org", "crossref": "api.crossref.org", "s2": "api.semanticscholar.org", "zenodo": "zenodo.org", "europepmc": "www.ebi.ac.uk", "hal": "api.archives-ouvertes.fr"}
loc = lambda t: (datetime.datetime.fromisoformat(t[:19]) + datetime.timedelta(hours=8)).isoformat() + "+08:00"; recs = []
for p in sorted(glob.glob(H + "/records/searchlog/*.jsonl")):
    for r in JL(p):
        ok = r["status"] == "200"; q = {"time": r["time"], "by": r["who"], "type": "keyword_search", "scope": r.get("scope"), "query": r["query"], "channel": r["channel"], "date_range": {"from": r.get("from"), "to": r.get("to")}, "hits": r["hits"] if ok else None, "returned": r["returned"] if ok else None, "status": r["status"], "refused_sites": [] if ok else ["%s (%s)" % (API.get(r["channel"], r["channel"]), r["status"])]}
        q["rerun_of"] = r.get("sel") or r.get("for"); q["original_query"] = r.get("orig"); q["start"] = r.get("start"); recs.append(q)
R = JL(S) if False else []
t0 = None; U = {}; RES = {}
for l in open(S, encoding="utf-8"):
    try: r = json.loads(l)
    except ValueError: continue
    c = (r.get("message") or {}).get("content"); ts = r.get("timestamp")
    if t0 is None:
        tx = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict)) if isinstance(c, list) else ""
        if r.get("type") == "user" and "SUPP01_NOVELTY_DEEP_TRAJ_SCOPE" in tx and ts: t0 = ts
        continue
    if not isinstance(c, list): continue
    for x in c:
        if not isinstance(x, dict): continue
        if x.get("type") == "tool_use" and x.get("name") == "WebSearch" and (ts or "") >= t0: U.setdefault(x["id"], (ts, x["input"]))
        if x.get("type") == "tool_result" and x.get("tool_use_id") in U and x["tool_use_id"] not in RES: RES[x["tool_use_id"]] = x
W22 = {(w["query"]): w for w in json.load(open(H + "/records/websearch_rerun.json", encoding="utf-8"))}; web = 0
for k, (ts, i) in U.items():
    x = RES.get(k); s = json.dumps(x.get("content"), ensure_ascii=False) if x else ""; err = bool(x and x.get("is_error")); n = len(set(re.findall(r'\\"url\\":\s*\\"(https?://[^"\\]+)', s))) or len(set(re.findall(r'https?://[^\s"\\)\]>]+', s))); w = W22.get(i.get("query")); web += 1
    recs.append({"time": loc(ts), "by": "main", "type": "web_search", "scope": "1", "query": i.get("query"), "channel": "WebSearch(%s)" % i.get("mode", "standard"), "date_range": {"from": None, "to": None}, "hits": None, "returned": None if err or not x else n, "status": "error" if err else "ok" if x else "no result recorded", "refused_sites": [], "rerun_of": w["sel"] if w else None, "original_query": i.get("query") if w else None, "start": None})
recs.sort(key=lambda r: r["time"]); recs = [{"n": k, **r} for k, r in enumerate(recs, 1)]
Q = JL(H + "/records/requests.jsonl"); P = [r for r in Q if r["kind"] != "search"]; ref = collections.OrderedDict()
for r in JL(H + "/records/refused_urls.jsonl"):
    if r["who"] == "preload": continue
    ref.setdefault((urlsplit(r["url"]).netloc, str(r["status"]), r.get("why") or ""), []).append(r["url"])
out = {"title": "SEARCH_LOG_NOVELTY_DEEP_SUPP01_20261223", "dispatch": "SUPP01_NOVELTY_DEEP_TRAJ_SCOPE_20261223.md", "dispatch_sha256": "5b2e76d9b12fae6edacf3e6cd6399dc429297d57c578b2df89f02587583b2687", "supplements": "SEARCH_LOG_NOVELTY_DEEP_20261223.json",
  "field_notes": {"date_range": "from/to 为空表示没有限定日期", "hits": "接口报告的总命中数；为空表示接口没有回答，或该渠道不报告总数（网页检索）。没有回答不等于零命中", "returned": "本次实际返回的条数；网页检索为结果里不同链接的个数", "scope": "本件全部属于范围 1（轨迹预测、运动预测与自动驾驶）",
    "refused_sites": "这一条检索里拒绝回答的站点；打开页面时被拒的地址在末尾的 refused_sites", "by": "rerun_ 开头的是补跑；named 是补充件点名的几篇；bytitle 是按题名找公开副本；main 是主会话的网页检索", "rerun_of": "补跑的检索式编号 Q01–Q32；为空表示不是补跑", "original_query": "原检索日志里的检索式。query 与它不同时，是把同样的词改成该渠道的写法", "start": "从第几条开始取"},
  "counts": dict(collections.Counter(r["type"] for r in recs)), "page_fetches": {"total": len(P), "ok": sum(r["outcome"] == "ok" for r in P)}, "records": recs,
  "refused_sites": [{"site": a, "status": b, "why": c, "times": len(u), "urls": sorted(set(u))} for (a, b, c), u in ref.items()], "refused_site_notes_by_subagents": []}
o = H + "/" + (sys.argv[1] if len(sys.argv) > 1 else "records/draft_log.json"); open(o, "w", encoding="utf-8", newline="\n").write(json.dumps(out, ensure_ascii=False, indent=1))
print("since", loc(t0), "records", len(recs), out["counts"], "web", web, out["page_fetches"], "refused groups", len(ref), os.path.getsize(o)); print(collections.Counter((r["channel"], r["status"]) for r in recs)); print(collections.Counter((r["kind"], r["outcome"]) for r in Q)); print([(r["returned"], r["query"][:60]) for r in recs if r["type"] == "web_search"][-10:])
print([(k, len(u)) for k, u in list(ref.items())[:60]])
