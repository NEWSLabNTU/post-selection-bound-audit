# -*- coding: utf-8 -*-
"""List the scope-1 works opened in the first delivery with their verdicts (to keep the same yardstick). usage: show_scope1.py [regex]"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); M = json.load(open("D:/Codex/2026-10-23/task-5/cl_mainline_novelty_deep_20261223/out/records/merged.json", encoding="utf-8"))
rx = re.compile(sys.argv[1], re.I) if len(sys.argv) > 1 else None
for p in M["papers"].values():
    for o in p["opened_by"][:1]:
        s = " | ".join([p["title"][:95], str(o["year"]), o["level"], "could" if o["could_compare"] else "-", "did" if o["did_compare"] else "-", (o["one_line"] or "")[:260]])
        if (str(o["scope"])[0] == "1" and not rx) or (rx and rx.search(p["title"] + " " + (o["one_line"] or "")) and str(o["scope"])[0] == "1"): print(p["keys"][0], "|", s)
