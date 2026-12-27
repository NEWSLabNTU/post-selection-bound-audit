# -*- coding: utf-8 -*-
"""b_lit2.py missed three kinds of verification pages that come back with status 200 (Springer 'Client Challenge', SPIE 'Pardon Our Interruption', preprints.org protection page).
1. every address that gave such a page goes into records/refused_urls.jsonl with the time it was met; 2. b_lit3.py = b_lit2.py with these pages recognised and these sites closed for this run."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import b_lit2 as L
H = L.OUT2; W3 = re.compile(r"Client Challenge|Pardon Our Interruption|Powered and protected by\s+Privacy", re.I); n = 0; hosts = {}; F = []
for d in sorted(os.listdir(H + "/fulltext")):
    p = "%s/fulltext/%s/" % (H, d)
    if not os.path.exists(p + "page.txt") or not os.path.exists(p + "meta.json"): continue
    t = open(p + "page.txt", encoding="utf-8").read()
    if len(t) > 5000 or not W3.search(t): continue
    m = json.load(open(p + "meta.json", encoding="utf-8")); q = m["requests"][0]
    for u in {q["url"], q["final"]}: L.append(L.REF, {"time": m["time"], "who": "open", "url": u, "canon": L.canon(u), "status": "200", "why": "verification page, recognised only afterwards"}); n += 1
    h = q["final"].split("/")[2]; hosts[h] = hosts.get(h, 0) + 1; F.append(d)
print("addresses added to the refused list", n, hosts, F)
s = open(os.path.join(H, "tools", "b_lit2.py"), encoding="utf-8").read()
s = s.replace('CLOSED = {"openreview.net", "api2.openreview.net", "api.openreview.net"}', 'CLOSED = {"openreview.net", "api2.openreview.net", "api.openreview.net"} | {%s}' % ", ".join('"%s"' % h for h in sorted(hosts)))
s = s.replace('WALL = re.compile(r"verifying your browser|', 'WALL = re.compile(r"client challenge|pardon our interruption|powered and protected by\\s+privacy|verifying your browser|')
open(os.path.join(H, "tools", "b_lit3.py"), "w", encoding="utf-8", newline="\n").write(s); print([l[:210] for l in s.splitlines() if l.startswith(("CLOSED", "WALL"))])
