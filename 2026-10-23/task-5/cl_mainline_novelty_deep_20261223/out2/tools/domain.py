# -*- coding: utf-8 -*-
"""Split items.json by a fixed word rule: a work is in the domain when its title or abstract speaks of predicting trajectories or motion of agents, or of driving planners.
Without an abstract the title alone decides, with a wider word list. usage: domain.py [show FROM TO]"""
import json, os, re, sys, collections
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open(H + "/records/items.json", encoding="utf-8"))
A = re.compile(r"(?:trajector\w*|motion|path|position|movement|route|track|flight|vessel|ship|AIS|aircraft|pedestrian|crowd|vehicle|driv\w+|pose|occupancy|behaviou?r|location|mobility|traffic|agent)\W+(?:\w+\W+){0,4}?(?:predict|forecast|anticipat|simulat|refine|correct|generat|plann)\w*", re.I)
B = re.compile(r"(?:predict|forecast|anticipat|simulat|refin|correct|generat|plann)\w*\W+(?:\w+\W+){0,6}?(?:trajector\w*|motion|pedestrian|crowd|vehicle|driving|vessel|ship|aircraft|flight|pose|agents?)", re.I)
STRONG = re.compile(r"trajector|motion (?:forecast|predict)|pedestrian|crowd|autonomous (?:driving|vehicle)|vessel|\bAIS\b|aircraft|flight|driving|human motion|traffic (?:simulat|agent)|collision avoid|motion planning|social navigation|vehicle", re.I)
for w in W:
    t = w["title"]; x = t + " . " + w["abs"]
    w["dom"] = bool(STRONG.search(x) and (A.search(x) or B.search(x))) if w["abs"] else bool(STRONG.search(t) or not t)
    if re.search(r"_supp\d|\.mp4$|\.zip$|\.pdf$|^Review for|^Author response|^Decision letter", t) or any("/mm" in i for i in w["ids"]): w["dom"] = False; w["note"] = "附件或审稿记录"
    if w["merged_key"]: w["dom"] = "merged"
json.dump(W, open(H + "/records/items_dom.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
c = collections.Counter((str(w["dom"]), bool(w["abs"])) for w in W); print(c)
L = [w for w in W if w["dom"] is True]
if len(sys.argv) > 1 and sys.argv[1] == "show":
    for w in L[int(sys.argv[2]):int(sys.argv[3])]: print(w["uid"][1:], w["year"][:4], "a" if w["abs"] else "-", (w["title"] or w["ids"][0])[:120])
if len(sys.argv) > 1 and sys.argv[1] == "out":
    for w in [w for w in W if w["dom"] is False][int(sys.argv[2]):int(sys.argv[3])]: print(w["uid"][1:], (w["title"] or w["ids"][0])[:75], end=" ; ")
