# -*- coding: utf-8 -*-
"""The brief of the title re-check was sent with the count 1585, the saved draft says 1578. Save the text as it was really sent, taken from this session's own record."""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for l in open(H + "/records/commands_all.jsonl", encoding="utf-8"):
    j = json.loads(l)
    if j["tool"] == "__brief__" and "A word rule has marked" in j["text"]:
        t = j["text"][j["text"].index("A word rule has marked"):].rstrip() + "\n"; open(H + "/records/briefs/screen_outside_sent.md", "w", encoding="utf-8", newline="\n").write(t); print(t[:120], "...", t[-160:])
