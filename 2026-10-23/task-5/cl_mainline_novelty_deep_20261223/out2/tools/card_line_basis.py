# -*- coding: utf-8 -*-
"""Ruling 01, section 3, item 4. For the cards whose archive holds a lone CR: every cited line range, how far the two countings differ there, and the text at both ends under each counting. Read-only."""
import json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); s = open(H + "/records/report_before_gate_2.md", encoding="utf-8").read()
for b in re.split(r"\n(?=#### S-)", s)[1:]:
    b = b.split("\n### ")[0]; cid = re.match(r"#### (S-\w+)", b).group(1); k = re.search(r"存档 `out2\\fulltext\\(\S+?)`", b).group(1); raw = open(H + "/fulltext/" + k + "/text.txt", "rb").read().decode("utf-8", "replace")
    brk = [x.group() for x in re.finditer(r"\r\n|\n|\r", raw)]; tot = brk.count("\r")
    if not tot: continue
    LF = raw.replace("\r\n", "\n").split("\n"); ALL = re.split(r"\r\n|\n|\r", raw); print("=====", cid, k, "lone CR", tot, "at old lines", [i + 1 for i, x in enumerate(brk) if x == "\r"])
    for m in re.finditer(r"行 (\d+(?:-\d+)?(?:、\d+(?:-\d+)?)*)", b):
        for r in m.group(1).split("、"):
            a, z = (r.split("-") + [r.split("-")[0]])[:2]; a, z = int(a), int(z); d = [brk[:x - 1].count("\r") for x in (a, z)]
            print(" 行 %s | shift %s | %s" % (r, d, b[max(0, m.start() - 28):m.start()].replace("\n", " ")))
            if any(d):
                g = lambda L, x: " / ".join(y.strip()[:46].replace("\r", "<CR>") for y in L[x - 2:x + 1]); print("     LF  start [%s] end [%s]" % (g(LF, a), g(LF, z))); print("     all start [%s] end [%s]" % (g(ALL, a), g(ALL, z)))
