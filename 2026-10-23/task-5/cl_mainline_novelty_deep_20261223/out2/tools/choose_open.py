# -*- coding: utf-8 -*-
"""List of works whose body has to be opened: codes O, P, U of the screeners, their "no abstract, no sign" group N4, my own additions after the second look, and links without a usable title."""
import json, os, re, sys, collections
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = {w["uid"]: w for w in json.load(open(H + "/records/items_dom.json", encoding="utf-8"))}; S = json.load(open(H + "/records/screen_codes.json", encoding="utf-8")); C = S["code"]
MINE = {u: "second look by the main session: title or abstract names a filter, a correction, a constraint or an input that is repaired" for u in
 "W0650 W1788 W2107 W2113 W1200 W0029 W1376 W0883 W0055 W0097 W0028 W0859 W1180".split()}
OUTS = {u: "marked outside by the word rule, may concern moving agents" for u in "W2311 W0258 W0263 W0316 W1374 W0315 W1345 W2186 W0395 W1626 W1703 W1823".split()}
NONAME = "W1912 W2308 W2322 W2323 W2333 W2334 W2337 W2360 W2364 W2366 W2368 W2388 W2389 W2390 W2391 W2393 W2394 W2415 W2416 W2421 W2422 W2424 W2432 W2434 W2435 W2439".split()
open_ = [u for u, k in C.items() if k in ("O", "P", "U")]; n4 = [u for u, k in C.items() if k == "N4"]
why = {u: "screener code " + C[u] for u in open_}; why.update({u: "no abstract in any answer, title alone cannot decide" for u in n4}); why.update(MINE); why.update(OUTS); why.update({u: "link without a usable title" for u in NONAME})
L = list(why); json.dump(L, open(H + "/records/open_list.json", "w")); json.dump(why, open(H + "/records/open_why.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
ax = [u for u in L if any(i.startswith("arXiv:") for i in W[u]["ids"])]; print("to open", len(L), "| with an arXiv id", len(ax), "| DOI only", sum(any(i.startswith("doi:") for i in W[u]["ids"]) for u in L if u not in ax), "| link only", sum(not any(i.startswith(("doi:", "arXiv:")) for i in W[u]["ids"]) for u in L), "| with an open link", sum(bool(W[u]["oa"]) for u in L))
for u in NONAME + [u for u in L if re.match(r"^\W*(\[?\d{4}\.\d{4,5}|arxiv)", W[u]["title"], re.I)]: print(u, W[u]["ids"][:2], W[u]["title"][:60])
