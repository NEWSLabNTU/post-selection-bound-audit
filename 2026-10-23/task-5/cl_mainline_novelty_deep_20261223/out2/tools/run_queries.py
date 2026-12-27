# -*- coding: utf-8 -*-
"""Property 2: rerun every selected search. One request per URL; a channel that does not answer is not asked again with the same URL, the next channel is used.
usage: run_queries.py PASS   (PASS = p1, p2 ...; a later pass only sends what has not been sent yet)"""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lit2
SEL = json.load(open(os.path.join(lit2.REC, "selected.json"), encoding="utf-8")); who = "rerun_" + sys.argv[1]
only = sys.argv[2].split(",") if len(sys.argv) > 2 else None
lit2.preload()
closed = collections.Counter()          # consecutive 429 per channel; at 3 the channel is closed for this pass


def oa_expr(q):                         # arXiv syntax -> OpenAlex boolean search on title and abstract: only the field prefixes are dropped
    return re.sub(r"\b(?:abs|ti|all):", "", q)


def send(o, ch, q, n, as_is, start=0):
    base = ch.split("_")[0]
    if only and base not in only: return None
    if closed[base] >= 3: print(o["sel"], ch, "not sent, channel closed in this pass"); return None
    r = lit2.search_once(who, ch, q, n, sel=o["sel"], orig=o["query"], as_is=as_is, start=start)
    if r is None: return None
    closed[base] = closed[base] + 1 if r["status"] == "429" else 0
    print(o["sel"], ch, "hits=%s returned=%s status=%s" % (r["hits"], r["returned"], r["status"])); return r


for o in SEL:
    q = o["query"]; ids = re.findall(r"id:([\d.]+)", q)
    if o["syntax"] == "arxiv":
        r = send(o, "arxiv", q, 100, True)
        for start in (100, 200):        # arXiv boolean searches: read the whole answer, up to 300 entries
            if r is not None and r["hits"] and r["hits"] > start: r = send(o, "arxiv", q, 100, True, start) or r
        if ids: send(o, "openalex_doi", "|".join("10.48550/arXiv." + i for i in ids), 50, False)
        else: send(o, "openalex_bool", oa_expr(q), 100, False)
    else:
        send(o, "openalex", q, 100, True)
        send(o, "crossref", q, 50, True)
        send(o, "s2", q, 50, True)
        send(o, "arxiv", " AND ".join("all:" + p for p in re.findall(r'"[^"]+"|\S+', q)), 100, False)
