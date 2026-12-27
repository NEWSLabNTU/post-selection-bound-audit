# -*- coding: utf-8 -*-
"""Add the OpenReview forum page (a verification page answered with status 200) to the refused list, with the time it was met."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = sys.argv[:1]
import b_lit2 as L
u = "https://openreview.net/forum?id=B68WLZ0xU0"
t = next(json.loads(l)["time"] for l in open(L.REQ, encoding="utf-8") if json.loads(l)["url"] == u)
L.append(L.REF, {"time": t, "who": "named", "url": u, "canon": L.canon(u), "status": "200", "why": "verification page (recognised on reading at 23:29, the tool had taken it for a normal page)"})
print("added", u, t)
