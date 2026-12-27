# -*- coding: utf-8 -*-
"""Fetch the body of every work on records/open_list.json through b_lit2 (a refused url is never asked again).
usage: fetch_open.py ax|other THREADS PART/PARTS   -> records/fetch_status.jsonl, one line per work
ax: pdf from arXiv (id in the answers, or a preprint with the same title). other: landing page of the DOI and the pdf it names, or the link itself.
A publisher (DOI prefix or host) that refused three times in a row is not asked for further works; that is written down."""
import concurrent.futures as cf, contextlib, io, json, os, re, sys, threading, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import b_lit2 as L
H = L.OUT2; ST = os.path.join(H, "records", "fetch_status.jsonl"); mode, th, part = sys.argv[1], int(sys.argv[2]), sys.argv[3]; a_, b_ = map(int, part.split("/"))
W = {w["uid"]: w for w in json.load(open(H + "/records/items_dom.json", encoding="utf-8"))}; todo = json.load(open(H + "/records/open_list.json")); BT = json.load(open(H + "/records/arxiv_by_title.json"))["map"]
done = {json.loads(l)["uid"] for l in open(ST, encoding="utf-8")} if os.path.exists(ST) else set(); ref = collections.Counter(); lk = threading.Lock()
axid = lambda u: next((i[6:] for i in W[u]["ids"] if i.startswith("arXiv:")), BT.get(u, "arXiv:")[6:])
class A: pass
def get(key, **k):
    a = A(); a.who = "open"; a.key = key; a.arxiv = a.page = a.pdf = a.html = None
    for x, v in k.items(): setattr(a, x, v)
    d = os.path.join(L.FT, key)
    if not os.path.exists(d): L.cmd_get(a)
    m = json.load(open(d + "/meta.json", encoding="utf-8")) if os.path.exists(d + "/meta.json") else {"requests": []}
    n = max([v["chars"] for f, v in m.get("files", {}).items() if f in ("text.txt", "page.txt", "html.txt")] or [0])
    return m, n, "; ".join("%s %s" % (q["status"], q["outcome"]) for q in m["requests"])
def one(u):
    w = W[u]; r = {"uid": u, "title": w["title"], "ok": False, "key": u.lower(), "via": "", "how": "", "chars": 0}
    if axid(u): r["via"] = "arXiv:" + axid(u) + (" (same title)" if u in BT else ""); bare = bool(re.match(r"^\W*(\d{4}\.\d{4,5}|arxiv)", w["title"], re.I)); m, n, h = get(u.lower(), **({"arxiv": axid(u)} if bare else {"pdf": "https://arxiv.org/pdf/" + axid(u)}))
    else:
        x = next((i for i in w["ids"] if i.startswith("doi:")), ""); x = "https://doi.org/" + x[4:] if x else next((i for i in w["ids"] if i.startswith("http")), "")
        if not x: r["how"] = "no address"; L.append(ST, r); return r
        g = x.split("doi.org/")[1].split("/")[0] if "doi.org/" in x else x.split("/")[2]; r["via"] = x
        if ref[g] >= 3: r["how"] = "not requested: %s refused three times in a row" % g; L.append(ST, r); return r
        m, n, h = get(u.lower(), **({"pdf": x} if re.search(r"\.pdf($|\?)|/purl/|/download$|/content$", x) else {"page": x}))
        with lk: ref[g] = ref[g] + 1 if m["requests"] and m["requests"][0]["outcome"] in ("refused", "blocked_by_list") else 0
    r["chars"] = n; r["how"] = h; r["ok"] = n > 8000; L.append(ST, r); return r
if __name__ == "__main__":
    T = [u for u in todo if u not in done and bool(axid(u)) == (mode == "ax")][a_::b_]; n = 0
    with contextlib.redirect_stdout(io.StringIO()):
        with cf.ThreadPoolExecutor(th) as ex:
            for r in ex.map(one, T): n += r["ok"]
    print(mode, part, "works", len(T), "with more than 8000 characters", n)
