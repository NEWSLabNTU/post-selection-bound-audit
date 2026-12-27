# -*- coding: utf-8 -*-
"""Pages that answered but whose saved text is too short to be a body: size, and pdf-like links in their meta data."""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for l in open(H + "/records/fetch_status.jsonl", encoding="utf-8"):
    j = json.loads(l)
    if j["ok"] or not j["how"].startswith("200 ok"): continue
    m = json.load(open("%s/fulltext/%s/meta.json" % (H, j["key"]), encoding="utf-8")); print(j["uid"], j["chars"], j["title"][:60], "|", (m["requests"][-1]["final"] or "")[:90], "|", m.get("note", ""), [v[:90] for n, v in m.get("citation_meta") or [] if "pdf" in n.lower() or "fulltext" in n.lower()][:2])
