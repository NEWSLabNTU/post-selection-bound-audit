#!/usr/bin/env python
"""Public-page literature tool. No keys, no tokens, no logins.

  lit.py search --who W --scope S --q "free text" [--aq 'arXiv syntax'] [--channels arxiv,openalex,crossref,s2]
                [--from YYYY-MM-DD] [--to YYYY-MM-DD] [--n 20] [--abs]
  lit.py cites  --who W --id arXiv:2003.05955 --dir fwd|bwd [--n 200] [--match regex]
  lit.py get    --key KEY (--arxiv ID | --page URL | --pdf URL | --html URL) [--who W]

Every request is appended to records/searchlog/<who>.jsonl by the tool itself.
"""
import argparse, concurrent.futures as cf, datetime as dt, hashlib, html, json, msvcrt, os, re, sys, time
import urllib.parse as up
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
import requests

sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REC = os.path.join(OUT, "records"); LOG = os.path.join(REC, "searchlog"); RATE = os.path.join(REC, "rate")
FT = os.path.join(OUT, "fulltext")
UA = {"User-Agent": "Mozilla/5.0 (compatible; literature-check/1.0)"}
GAP = {"export.arxiv.org": 3.1, "arxiv.org": 0.7, "api.semanticscholar.org": 1.3, "api.openalex.org": 0.25,
       "api.crossref.org": 0.3, "api2.openreview.net": 0.6}


def now():
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def slot(host):
    """Reserve the next request slot for a host, shared by all processes."""
    gap = GAP.get(host, 0.5)
    os.makedirs(RATE, exist_ok=True)
    p = os.path.join(RATE, re.sub(r"[^a-z0-9.]", "_", host) + ".txt")
    fd = os.open(p, os.O_RDWR | os.O_CREAT | getattr(os, "O_BINARY", 0))
    try:
        while True:
            try:
                os.lseek(fd, 0, 0); msvcrt.locking(fd, msvcrt.LK_NBLCK, 1); break
            except OSError:
                time.sleep(0.05)
        os.lseek(fd, 0, 0)
        raw = os.read(fd, 64).decode("ascii", "ignore").strip()
        nxt = float(raw) if raw else 0.0
        t = max(time.time(), nxt)
        os.lseek(fd, 0, 0); os.write(fd, ("%-32.3f" % (t + gap)).encode())
        os.lseek(fd, 0, 0); msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
    finally:
        os.close(fd)
    d = t - time.time()
    if d > 0:
        time.sleep(d)


def fetch(url, tries=3, timeout=30, **kw):
    host = up.urlparse(url).netloc
    last = None
    for i in range(tries):
        slot(host)
        try:
            r = requests.get(url, headers=UA, timeout=timeout, **kw)
            last = r
            if r.status_code in (429, 500, 502, 503, 504) and i < tries - 1:
                time.sleep(2.5 * (i + 1)); continue
            return r, None
        except requests.RequestException as e:
            last = None; err = type(e).__name__
            if i == tries - 1:
                return None, err
            time.sleep(1.5)
    return last, None


def log(who, rec):
    os.makedirs(LOG, exist_ok=True)
    rec = {"time": now(), "who": who, **rec}
    with open(os.path.join(LOG, re.sub(r"[^\w.-]", "_", who) + ".jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def clean(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(s or ""))).strip()


# ---------- search channels: each returns (hit_count, items, status) ----------
def ch_arxiv(a):
    q = a.aq
    if not q:
        parts = re.findall(r'"[^"]+"|\S+', a.q)
        q = " AND ".join("all:" + p for p in parts)
    if a.frm or a.to:
        f = (a.frm or "1991-01-01").replace("-", "") + "0000"; t = (a.to or "2026-12-31").replace("-", "") + "2359"
        q = "(%s) AND submittedDate:[%s TO %s]" % (q, f, t)
    url = "https://export.arxiv.org/api/query?" + up.urlencode(
        {"search_query": q, "max_results": a.n, "sortBy": "relevance"})
    r, e = fetch(url, timeout=40)
    if r is None or r.status_code != 200:
        return q, None, [], e or r.status_code
    ns = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}
    x = ET.fromstring(r.content)
    tot = int(x.findtext("o:totalResults", "0", ns)); its = []
    for en in x.findall("a:entry", ns):
        its.append({"id": "arXiv:" + (en.findtext("a:id", "", ns).split("/abs/")[-1]), "title": clean(en.findtext("a:title", "", ns)),
                    "year": en.findtext("a:published", "", ns)[:10], "by": clean(en.findtext("a:author/a:name", "", ns)),
                    "abs": clean(en.findtext("a:summary", "", ns))})
    return q, tot, its, 200


def oa_abs(w):
    inv = w.get("abstract_inverted_index") or {}
    pos = sorted((p, k) for k, v in inv.items() for p in v)
    return " ".join(k for _, k in pos)


def oa_item(w):
    ax = ""
    for l in w.get("locations") or []:
        m = re.search(r"arxiv\.org/(?:abs|pdf)/([\w.\-/]+)", (l.get("landing_page_url") or ""))
        if m: ax = " arXiv:" + m.group(1)
    au = (w.get("authorships") or [{}])[0].get("author", {}).get("display_name", "") if w.get("authorships") else ""
    src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name", "")
    return {"id": (w.get("doi") or w.get("id") or "").replace("https://doi.org/", "doi:") + ax, "title": clean(w.get("display_name")),
            "year": str(w.get("publication_year") or ""), "by": au, "venue": src or "", "cited": w.get("cited_by_count"),
            "abs": oa_abs(w), "oa": (w.get("open_access") or {}).get("oa_url") or ""}


def ch_openalex(a):
    p = {"search": a.q, "per-page": min(a.n, 100)}
    f = []
    if a.frm: f.append("from_publication_date:" + a.frm)
    if a.to: f.append("to_publication_date:" + a.to)
    if f: p["filter"] = ",".join(f)
    r, e = fetch("https://api.openalex.org/works?" + up.urlencode(p))
    if r is None or r.status_code != 200:
        return a.q, None, [], e or r.status_code
    j = r.json()
    return a.q, j["meta"]["count"], [oa_item(w) for w in j["results"]], 200


def ch_crossref(a):
    p = {"query.bibliographic": a.q, "rows": min(a.n, 100)}
    f = []
    if a.frm: f.append("from-pub-date:" + a.frm)
    if a.to: f.append("until-pub-date:" + a.to)
    if f: p["filter"] = ",".join(f)
    r, e = fetch("https://api.crossref.org/works?" + up.urlencode(p))
    if r is None or r.status_code != 200:
        return a.q, None, [], e or r.status_code
    m = r.json()["message"]; its = []
    for w in m["items"]:
        au = (w.get("author") or [{}])[0]
        y = ((w.get("issued") or {}).get("date-parts") or [[None]])[0][0]
        its.append({"id": "doi:" + w.get("DOI", ""), "title": clean((w.get("title") or [""])[0]), "year": str(y or ""),
                    "by": clean(au.get("family") or au.get("name")), "venue": clean((w.get("container-title") or [""])[0]),
                    "cited": w.get("is-referenced-by-count"), "abs": clean(w.get("abstract"))})
    return a.q, m["total-results"], its, 200


def ch_s2(a):
    p = {"query": a.q.replace('"', ""), "limit": min(a.n, 100), "fields": "title,year,authors,venue,externalIds,abstract,citationCount"}
    if a.frm or a.to: p["publicationDateOrYear"] = "%s:%s" % (a.frm or "", a.to or "")
    r, e = fetch("https://api.semanticscholar.org/graph/v1/paper/search?" + up.urlencode(p), tries=4)
    if r is None or r.status_code != 200:
        return p["query"], None, [], e or r.status_code
    j = r.json()
    return p["query"], j.get("total"), [s2_item(w) for w in j.get("data") or []], 200


def s2_item(w):
    x = w.get("externalIds") or {}
    i = "arXiv:" + x["ArXiv"] if x.get("ArXiv") else ("doi:" + x["DOI"] if x.get("DOI") else "S2:" + (w.get("paperId") or "")[:12])
    return {"id": i, "title": clean(w.get("title")), "year": str(w.get("year") or ""), "by": ((w.get("authors") or [{}])[0] or {}).get("name", ""),
            "venue": w.get("venue") or "", "cited": w.get("citationCount"), "abs": clean(w.get("abstract"))}


CH = {"arxiv": ch_arxiv, "openalex": ch_openalex, "crossref": ch_crossref, "s2": ch_s2}


def show(it, nabs):
    s = "- %s | %s | %s | %s%s%s" % (it["id"], it["year"], it["by"], it["title"],
        " | " + it["venue"] if it.get("venue") else "", " | cited %s" % it["cited"] if it.get("cited") is not None else "")
    print(s)
    if it.get("oa"): print("    oa: " + it["oa"])
    if nabs and it.get("abs"): print("    " + it["abs"][:nabs])


def cmd_search(a):
    chs = [c for c in a.channels.split(",") if c]
    with cf.ThreadPoolExecutor(len(chs)) as ex:
        res = {c: ex.submit(CH[c], a) for c in chs}
        for c in chs:
            try:
                q, tot, its, st = res[c].result()
            except Exception as e:
                q, tot, its, st = a.aq or a.q, None, [], "ERR " + type(e).__name__
            log(a.who, {"kind": "search", "scope": a.scope, "channel": c, "query": q, "from": a.frm, "to": a.to, "hits": tot,
                        "returned": len(its), "status": st, "ids": [i["id"] for i in its]})
            print("\n== %s | hits=%s returned=%s status=%s" % (c, tot, len(its), st))
            for i in its: show(i, a.abs)


def cmd_cites(a):
    pid = a.id
    side = "citations" if a.dir == "fwd" else "references"; k = "citingPaper" if a.dir == "fwd" else "citedPaper"
    its, off, st = [], 0, None
    while len(its) < a.n:
        r, e = fetch("https://api.semanticscholar.org/graph/v1/paper/%s/%s?%s" % (up.quote(pid, safe=":/"), side, up.urlencode(
            {"offset": off, "limit": min(500, a.n - len(its)), "fields": "title,year,authors,venue,externalIds,abstract,citationCount"})), tries=5)
        st = e or r.status_code
        if r is None or r.status_code != 200: break
        j = r.json(); d = [x[k] for x in (j.get("data") or []) if x.get(k)]
        its += [s2_item(x) for x in d]
        if "next" not in j or not d: break
        off = j["next"]
    m = [i for i in its if not a.match or re.search(a.match, i["title"] + " " + i["abs"], re.I)]
    log(a.who, {"kind": "cites", "scope": "5", "channel": "s2-graph", "query": "%s %s" % (a.dir, pid), "match": a.match, "from": None, "to": None,
                "hits": len(its), "returned": len(m), "status": st, "ids": [i["id"] for i in its]})
    print("== %s %s | listed=%d matched=%d status=%s" % (a.dir, pid, len(its), len(m), st))
    for i in m: show(i, a.abs)


# ---------- full text ----------
class T(HTMLParser):
    SKIP = {"script", "style", "nav", "header", "footer", "annotation", "annotation-xml", "button"}
    BLK = {"p", "div", "section", "li", "tr", "table", "figcaption", "h1", "h2", "h3", "h4", "h5", "h6", "br", "blockquote"}

    def __init__(s):
        super().__init__(); s.o = []; s.sk = 0; s.meta = []

    def handle_starttag(s, t, at):
        d = dict(at)
        if t == "meta":
            n = d.get("name") or d.get("property") or ""
            if n.lower().startswith(("citation_", "dc.", "og:title")): s.meta.append((n, d.get("content") or ""))
        if t in s.SKIP: s.sk += 1
        elif t in s.BLK:
            s.o.append("\n");
            if t[0] == "h" and t[1:].isdigit(): s.o.append("#" * int(t[1]) + " ")
        elif t in ("td", "th"): s.o.append(" | ")

    def handle_endtag(s, t):
        if t in s.SKIP: s.sk = max(0, s.sk - 1)
        elif t in s.BLK: s.o.append("\n")

    def handle_data(s, d):
        if not s.sk: s.o.append(d.replace("\n", " "))

    def text(s):
        return re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", "".join(s.o)))


def pdf_text(b):
    import fitz
    d = fitz.open(stream=b, filetype="pdf"); o = []
    for i, p in enumerate(d):
        o.append("[[PAGE %d]]" % (i + 1)); o.append(p.get_text("text"))
    return "\n".join(o), len(d)


def cmd_get(a):
    dst = os.path.join(FT, re.sub(r"[^\w.-]", "_", a.key)); os.makedirs(dst, exist_ok=True)
    meta = {"key": a.key, "time": now(), "requests": []}
    page, pdf, htm = a.page, a.pdf, a.html
    if a.arxiv:
        page = "https://arxiv.org/abs/" + a.arxiv; pdf = "https://arxiv.org/pdf/" + a.arxiv

    def go(u):
        r, e = fetch(u, timeout=50); st = e or r.status_code
        meta["requests"].append({"url": u, "status": st, "bytes": len(r.content) if r is not None else 0,
                                 "final": r.url if r is not None else None, "type": r.headers.get("content-type") if r is not None else None})
        return r if (r is not None and r.status_code == 200) else None
    ok = []
    if page:
        r = go(page)
        if r is not None:
            p = T(); p.feed(r.content.decode(r.encoding if r.encoding and r.encoding.lower() != "iso-8859-1" else "utf-8", "replace"))
            meta["citation_meta"] = p.meta[:60]
            open(os.path.join(dst, "page.txt"), "w", encoding="utf-8").write(p.text()); ok.append("page.txt")
            if not pdf:
                c = [v for n, v in p.meta if n.lower() == "citation_pdf_url"]
                if c: pdf = up.urljoin(r.url, c[0])
    if pdf:
        r = go(pdf)
        if r is not None and r.content[:5] == b"%PDF-":
            t, n = pdf_text(r.content); meta["pages"] = n; meta["pdf_sha256"] = hashlib.sha256(r.content).hexdigest()
            open(os.path.join(dst, "text.txt"), "w", encoding="utf-8").write(t); ok.append("text.txt (%d pages, %d chars)" % (n, len(t)))
        elif r is not None: meta["note"] = "pdf url did not return a PDF"
    if htm:
        r = go(htm)
        if r is not None:
            p = T(); p.feed(r.content.decode("utf-8", "replace")); t = p.text(); meta.setdefault("citation_meta", p.meta[:60])
            open(os.path.join(dst, "html.txt"), "w", encoding="utf-8").write(t); ok.append("html.txt (%d chars)" % len(t))
    json.dump(meta, open(os.path.join(dst, "meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for q in meta["requests"]:
        log(a.who, {"kind": "open", "scope": None, "channel": up.urlparse(q["url"]).netloc, "query": q["url"], "from": None, "to": None,
                    "hits": None, "returned": q["bytes"], "status": q["status"], "key": a.key})
    print("key=%s saved=%s" % (a.key, ok)); print("dir=" + dst)
    for q in meta["requests"]: print("  %s %s %sB" % (q["status"], q["url"], q["bytes"]))
    for n, v in (meta.get("citation_meta") or [])[:14]: print("  %s = %s" % (n, v[:200]))


ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="c", required=True)
s = sp.add_parser("search"); s.add_argument("--who", default="main"); s.add_argument("--scope", default=""); s.add_argument("--q", default="")
s.add_argument("--aq"); s.add_argument("--channels", default="arxiv,openalex"); s.add_argument("--from", dest="frm"); s.add_argument("--to")
s.add_argument("--n", type=int, default=20); s.add_argument("--abs", type=int, nargs="?", const=700, default=0)
c = sp.add_parser("cites"); c.add_argument("--who", default="main"); c.add_argument("--id", required=True); c.add_argument("--dir", choices=["fwd", "bwd"], required=True)
c.add_argument("--n", type=int, default=500); c.add_argument("--match"); c.add_argument("--abs", type=int, nargs="?", const=700, default=0)
g = sp.add_parser("get"); g.add_argument("--who", default="main"); g.add_argument("--key", required=True)
for x in ("arxiv", "page", "pdf", "html"): g.add_argument("--" + x)
a = ap.parse_args()
{"search": cmd_search, "cites": cmd_cites, "get": cmd_get}[a.c](a)
