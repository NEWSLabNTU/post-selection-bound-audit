# -*- coding: utf-8 -*-
"""Section (a) of the delivered report prints one search in a shortened form. Find the full text in the delivered log and say whether it had an answer then."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); O = "D:/Codex/2026-10-23/task-5/cl_mainline_novelty_deep_20261223/out/"
L = open(O + "REPORT_NOVELTY_DEEP_20261223.md", encoding="utf-8").read().splitlines(); i0 = next(i for i, l in enumerate(L) if l.startswith("### （a）")); i1 = next(i for i, l in enumerate(L) if l.startswith("### （b）"))
R = [r for r in json.load(open(O + "SEARCH_LOG_NOVELTY_DEEP_20261223.json", encoding="utf-8"))["records"] if r["type"] == "keyword_search"]
w = lambda s: re.findall(r'"[^"]+"|\w+:\w+', s.lower())
for i in range(i0, i1):
    for q in re.findall(r"`([^`]+)`", L[i]) if L[i].startswith("- ") else []:
        if "…" not in q: continue
        toks = set(w(q)); print("line", i + 1, "short form:", q)
        for r in R:
            if toks and toks <= set(w(r["query"])): print("   n=%s %s hits=%s status=%s %s | %s" % (r["n"], r["channel"], r["hits"], r["status"], r["time"][:16], r["query"][:260]))
