# -*- coding: utf-8 -*-
"""Works that had to be opened and whose body was not obtained: list with the reason. usage: list_nobody.py"""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W = {w["uid"]: w for w in json.load(open(H + "/records/items_dom.json", encoding="utf-8"))}; C = json.load(open(H + "/records/screen_codes.json"))["code"]; F = {}
for l in open(H + "/records/fetch_status.jsonl", encoding="utf-8"): j = json.loads(l); F[j["uid"]] = j if j["ok"] or j["uid"] not in F else F[j["uid"]]
L = [u for u in F if not F[u]["ok"]]; print(len(L), "of", len(F))
for u in sorted(L, key=lambda u: (C.get(u, "?"), W[u]["title"])): w = W[u]; print(u, C.get(u, "?"), "abs" if w["abs"] else "-", w["year"][:4], w["title"][:110], "|", (w["ids"] or [""])[0][:60], "|", F[u]["how"][:40])
