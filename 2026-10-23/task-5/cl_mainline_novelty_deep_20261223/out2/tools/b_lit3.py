# -*- coding: utf-8 -*-
"""Public-page literature tool for SUPP01 (writes only under out2). No keys, no tokens, no logins.

  lit2.py get    --who W --key KEY (--arxiv ID | --page URL | --pdf URL | --html URL)
  lit2.py search --who W --q "free text" [--aq 'arXiv syntax'] --channels arxiv,openalex,crossref,s2 [--n 20] [--abs 400]

Rules built in (SUPP01 section 4):
- A URL that once returned a verification page, a login page or a refusal (401, 402, 403, 407, 429, 451) goes into records/refused_urls.jsonl
  and is never requested again by this tool in this run. Page URLs refused in the first delivery are preloaded.
- Time-outs, connection errors and 5xx are not refusals: one retry of the same URL, then the channel counts as not answering.
- No answer is written with hits = null, never 0.
- Every request is appended to records/requests.jsonl; every search answer is saved unchanged under records/raw.
"""
import argparse, datetime as dt, hashlib, html, json, msvcrt, os, re, sys, time
import urllib.parse as up
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
import requests

sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
OUT2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REC = os.path.join(OUT2, "records"); LOG = os.path.join(REC, "searchlog"); RATE = os.path.join(REC, "rate"); RAW = os.path.join(REC, "raw")
FT = os.path.join(OUT2, "fulltext")
REQ = os.path.join(REC, "requests.jsonl"); REF = os.path.join(REC, "refused_urls.jsonl")
OLDLOG = os.path.join(os.path.dirname(OUT2), "out", "SEARCH_LOG_NOVELTY_DEEP_20261223.json")
UA = {"User-Agent": "Mozilla/5.0 (compatible; literature-check/1.0)"}
GAP = {"export.arxiv.org": 4.0, "arxiv.org": 1.0, "api.semanticscholar.org": 3.5, "api.openalex.org": 1.0, "api.crossref.org": 1.0,
       "api2.openreview.net": 1.5, "openreview.net": 1.5}
REFUSE = {401, 402, 403, 407, 429, 451}
CLOSED = {"openreview.net", "api2.openreview.net", "api.openreview.net"} | {"link.springer.com", "www.preprints.org", "www.spiedigitallibrary.org"}     # verification page met on this site: nothing more is requested from it in this run
WALL = re.compile(r"client challenge|pardon our interruption|powered and protected by\s+privacy|verifying your browser|complete the (?:check|verification) (?:below|above)|please complete the security check|just a moment\.\.\.|verify (?:that )?you are (?:a )?human|are you a robot|cf-challenge|cf_chl_|g-recaptcha|h-captcha|hcaptcha\.com|"
                  r"captcha-delivery|px-captcha|enable javascript and cookies to continue|checking your browser|access denied|unusual traffic|"
                  r"awswaf|anubis_challenge|making sure you(?:'|&#39;)re not a bot|request unsuccessful\. incapsula", re.I)
LOGIN = re.compile(r"/(?:login|signin|sign-in|sso|idp|authenticate|account/login)(?:[/?.]|$)|openathens|shibboleth|accounts\.google", re.I)


def now(): return dt.datetime.now().astimezone().isoformat(timespec="seconds")
def canon(u):
    p = up.urlsplit(u.strip()); return up.urlunsplit(("https", p.netloc.lower(), p.path.rstrip("/"), p.query, ""))


class Lock:
    def __init__(s, name):
        os.makedirs(RATE, exist_ok=True); s.p = os.path.join(RATE, name + ".lock")
    def __enter__(s):
        s.fd = os.open(s.p, os.O_RDWR | os.O_CREAT | os.O_BINARY)
        while True:
            try: os.lseek(s.fd, 0, 0); msvcrt.locking(s.fd, msvcrt.LK_NBLCK, 1); return s
            except OSError: time.sleep(0.05)
    def __exit__(s, *a):
        os.lseek(s.fd, 0, 0); msvcrt.locking(s.fd, msvcrt.LK_UNLCK, 1); os.close(s.fd)


def append(path, rec):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with Lock("append"):
        with open(path, "a", encoding="utf-8", newline="\n") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def slot(host):
    gap = GAP.get(host, 1.0); p = os.path.join(RATE, re.sub(r"[^a-z0-9.]", "_", host.lower()) + ".txt")
    with Lock("slot_" + re.sub(r"[^a-z0-9.]", "_", host.lower())):
        nxt = float(open(p).read() or 0) if os.path.exists(p) else 0.0
        t = max(time.time(), nxt); open(p, "w").write("%.3f" % (t + gap))
    if t > time.time(): time.sleep(t - time.time())


def refused():
    s = set()
    if os.path.exists(REF):
        for l in open(REF, encoding="utf-8"): s.add(json.loads(l)["canon"])
    return s


def preload():
    """Page URLs refused in the first delivery, plus the two pages that had returned a verification page there."""
    if os.path.exists(REF): return
    d = json.load(open(OLDLOG, encoding="utf-8")); n = 0
    for r in d["refused_sites"]:
        if r["status"].isdigit() and int(r["status"]) in REFUSE:
            for u in r["urls"]:
                append(REF, {"time": now(), "who": "preload", "url": u, "canon": canon(u), "status": r["status"], "why": "refused in the first delivery"}); n += 1
    for u in ("https://ojs.aaai.org/index.php/AAAI/article/view/30085", "https://hal.science/hal-00455551", "https://hal.science/hal-00455551/document",
              "https://hal.science/hal-00455551v1/document", "https://hal.science/hal-00455551/file"):
        append(REF, {"time": now(), "who": "preload", "url": u, "canon": canon(u), "status": "verification page", "why": "verification page in the first delivery"}); n += 1
    print("preloaded refused urls:", n)


def fetch(url, who, kind, timeout=40, expect_api=False):
    """-> (response or None, status string, outcome). outcome: ok | refused | no_answer | blocked_by_list"""
    host = up.urlsplit(url).netloc; c = canon(url)
    if host in CLOSED: print("  NOT REQUESTED (site closed for this run): " + url); return None, "site_closed", "blocked_by_list"
    if c in refused():
        print("  NOT REQUESTED (in the refused list): " + url); return None, "in_refused_list", "blocked_by_list"
    for i in range(2):
        slot(host); r = None
        try:
            r = requests.get(url, headers=UA, timeout=timeout); st = str(r.status_code)
        except requests.RequestException as e: st = type(e).__name__
        why = ""
        if r is not None:
            if r.status_code in REFUSE: why = "refused"
            elif not expect_api and LOGIN.search(r.url) and not LOGIN.search(url): why = "login page"
            elif not expect_api and "html" in (r.headers.get("content-type") or "").lower() and len(r.content) < 60000 and WALL.search(r.text): why = "verification page"
            elif not expect_api and r.status_code == 202 and len(r.content) < 5000: why = "verification page"
        out = "refused" if why else ("ok" if r is not None and r.status_code == 200 else "no_answer")
        append(REQ, {"time": now(), "who": who, "kind": kind, "url": url, "canon": c, "final": r.url if r is not None else None, "status": st,
                     "bytes": len(r.content) if r is not None else 0, "outcome": out, "why": why})
        if why:
            for u in {url, r.url}: append(REF, {"time": now(), "who": who, "url": u, "canon": canon(u), "status": st, "why": why})
            return r, st, "refused"
        if out == "ok": return r, st, "ok"
        if (r is None or r.status_code >= 500) and i == 0: time.sleep(3); continue
        return r, st, out


def clean(s): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(s or ""))).strip()


# ---------- parsers of saved raw answers (also used by the check script through the same raw files, but re-implemented there) ----------
def p_arxiv(b):
    ns = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}
    x = ET.fromstring(b); its = []
    for en in x.findall("a:entry", ns):
        i = en.findtext("a:id", "", ns)
        if "/api/errors" in i: raise ValueError("arXiv error entry")      # an error entry is not an answer
        its.append({"id": "arXiv:" + re.sub(r"v\d+$", "", i.split("/abs/")[-1]), "title": clean(en.findtext("a:title", "", ns)), "year": en.findtext("a:published", "", ns)[:10],
                    "by": clean(en.findtext("a:author/a:name", "", ns)), "venue": "arXiv", "abs": clean(en.findtext("a:summary", "", ns)), "oa": ""})
    return int(x.findtext("o:totalResults", "0", ns)), its


def p_openalex(b):
    j = json.loads(b); its = []
    for w in j["results"]:
        inv = w.get("abstract_inverted_index") or {}; ax = ""
        for l in w.get("locations") or []:
            m = re.search(r"arxiv\.org/(?:abs|pdf)/([\w.\-/]+?)(?:v\d+)?$", (l.get("landing_page_url") or ""))
            if m: ax = m.group(1)
        i = (w.get("doi") or w.get("id") or "").replace("https://doi.org/", "doi:")
        m = re.match(r"doi:10\.48550/arxiv\.(.+)$", i, re.I)
        if m: i = "arXiv:" + m.group(1)
        its.append({"id": i, "alt": ("arXiv:" + ax) if ax else "", "title": clean(w.get("display_name")), "year": str(w.get("publication_year") or ""),
                    "by": ((w.get("authorships") or [{}])[0].get("author") or {}).get("display_name", "") if w.get("authorships") else "",
                    "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or "",
                    "abs": " ".join(k for _, k in sorted((p, k) for k, v in inv.items() for p in v)), "oa": (w.get("open_access") or {}).get("oa_url") or ""})
    return j["meta"]["count"], its


def p_crossref(b):
    m = json.loads(b)["message"]; its = []
    for w in m["items"]:
        au = (w.get("author") or [{}])[0]; y = ((w.get("issued") or {}).get("date-parts") or [[None]])[0][0]
        its.append({"id": "doi:" + w.get("DOI", ""), "title": clean((w.get("title") or [""])[0]), "year": str(y or ""), "by": clean(au.get("family") or au.get("name")),
                    "venue": clean((w.get("container-title") or [""])[0]), "abs": clean(w.get("abstract")), "oa": ""})
    return m["total-results"], its


def p_s2(b):
    j = json.loads(b); its = []
    for w in j.get("data") or []:
        x = w.get("externalIds") or {}
        i = "arXiv:" + x["ArXiv"] if x.get("ArXiv") else ("doi:" + x["DOI"] if x.get("DOI") else "S2:" + (w.get("paperId") or ""))
        its.append({"id": i, "alt": ("doi:" + x["DOI"]) if x.get("ArXiv") and x.get("DOI") else "", "title": clean(w.get("title")), "year": str(w.get("year") or ""),
                    "by": ((w.get("authors") or [{}])[0] or {}).get("name", ""), "venue": w.get("venue") or "", "abs": clean(w.get("abstract")), "oa": ""})
    return j.get("total"), its


PARSE = {"arxiv": p_arxiv, "openalex": p_openalex, "crossref": p_crossref, "s2": p_s2}


def url_for(ch, q, n, start=0):
    if ch == "arxiv":
        p = {"search_query": q, "max_results": n, "sortBy": "relevance"}
        if start: p["start"] = start
        return "https://export.arxiv.org/api/query?" + up.urlencode(p)
    if ch == "openalex": return "https://api.openalex.org/works?" + up.urlencode({"search": q, "per-page": n})
    if ch == "openalex_bool": return "https://api.openalex.org/works?" + up.urlencode({"filter": "title_and_abstract.search:" + q, "per-page": n})
    if ch == "openalex_doi": return "https://api.openalex.org/works?" + up.urlencode({"filter": "doi:" + q, "per-page": n})
    if ch == "crossref": return "https://api.crossref.org/works?" + up.urlencode({"query.bibliographic": q, "rows": n})
    if ch == "s2": return "https://api.semanticscholar.org/graph/v1/paper/search?" + up.urlencode(
        {"query": q.replace('"', ""), "limit": n, "fields": "title,year,authors,venue,externalIds,abstract,citationCount"})
    raise ValueError(ch)


def search_once(who, ch, q, n, sel=None, orig=None, as_is=True, start=0, scope="1"):
    """One search request; the answer is saved unchanged; the log line holds hits = null when there was no answer."""
    base = ch.split("_")[0]; url = url_for(ch, q, n, start); r, st, out = fetch(url, who, "search", expect_api=True)
    if out == "blocked_by_list": return None
    hits, its, raw, sha = None, [], None, None
    if out == "ok":
        os.makedirs(RAW, exist_ok=True); sha = hashlib.sha256(r.content).hexdigest()
        raw = "records/raw/%s_%s_%s.%s" % (re.sub(r"\W", "_", who), base, sha[:16], "xml" if base == "arxiv" else "json")
        open(os.path.join(OUT2, raw), "wb").write(r.content)
        try: hits, its = PARSE[base](r.content)
        except Exception as e: st = "unreadable answer " + type(e).__name__; hits, its = None, []
    rec = {"time": now(), "who": who, "kind": "search", "scope": scope, "sel": sel, "orig": orig, "channel": base, "mode": ch, "as_is": as_is, "query": q, "from": None, "to": None,
           "start": start, "hits": hits, "returned": len(its) if hits is not None else None, "status": st, "url": url, "raw": raw, "raw_sha256": sha, "ids": [i["id"] for i in its]}
    append(os.path.join(LOG, re.sub(r"[^\w.-]", "_", who) + ".jsonl"), rec)
    rec["_items"] = its; return rec


def cmd_search(a):
    for ch in a.channels.split(","):
        q = a.q
        if ch == "arxiv": q = a.aq or " AND ".join("all:" + p for p in re.findall(r'"[^"]+"|\S+', a.q))
        rec = search_once(a.who, ch, q, a.n, scope=a.scope)
        if rec is None: continue
        print("\n== %s | hits=%s returned=%s status=%s" % (ch, rec["hits"], rec["returned"], rec["status"]))
        for i in rec["_items"]:
            print("- %s | %s | %s | %s | %s" % (i["id"], i["year"], i["by"], i["title"], i["venue"]))
            if i.get("oa"): print("    oa: " + i["oa"])
            if a.abs and i["abs"]: print("    " + i["abs"][:a.abs])


# ---------- full text ----------
class T(HTMLParser):
    SKIP = {"script", "style", "nav", "header", "footer", "annotation", "annotation-xml", "button"}
    BLK = {"p", "div", "section", "li", "tr", "table", "figcaption", "h1", "h2", "h3", "h4", "h5", "h6", "br", "blockquote"}
    def __init__(s): super().__init__(); s.o = []; s.sk = 0; s.meta = []
    def handle_starttag(s, t, at):
        d = dict(at)
        if t == "meta":
            n = d.get("name") or d.get("property") or ""
            if n.lower().startswith(("citation_", "dc.", "og:title")): s.meta.append((n, d.get("content") or ""))
        if t in s.SKIP: s.sk += 1
        elif t in s.BLK:
            s.o.append("\n")
            if t[0] == "h" and t[1:].isdigit(): s.o.append("#" * int(t[1]) + " ")
        elif t in ("td", "th"): s.o.append(" | ")
    def handle_endtag(s, t):
        if t in s.SKIP: s.sk = max(0, s.sk - 1)
        elif t in s.BLK: s.o.append("\n")
    def handle_data(s, d):
        if not s.sk: s.o.append(d.replace("\n", " "))
    def text(s): return re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", "".join(s.o)))


def pdf_text(b):
    import fitz
    d = fitz.open(stream=b, filetype="pdf"); o = []
    for i, p in enumerate(d): o.append("[[PAGE %d]]" % (i + 1)); o.append(p.get_text("text"))
    return "\n".join(o), len(d)


def cmd_get(a):
    dst = os.path.join(FT, re.sub(r"[^\w.-]", "_", a.key))
    if os.path.exists(dst): print("KEY EXISTS, nothing fetched and nothing overwritten: " + dst + " | " + " ".join(os.listdir(dst))); return
    os.makedirs(dst); meta = {"key": a.key, "time": now(), "requests": []}; page, pdf, htm = a.page, a.pdf, a.html
    if a.arxiv: page = "https://arxiv.org/abs/" + a.arxiv; pdf = "https://arxiv.org/pdf/" + a.arxiv
    def go(u):
        r, st, out = fetch(u, a.who, "open", timeout=60)
        meta["requests"].append({"url": u, "status": st, "outcome": out, "bytes": len(r.content) if r is not None else 0, "final": r.url if r is not None else None,
                                 "type": r.headers.get("content-type") if r is not None else None})
        return r if out == "ok" else None
    ok = []
    def save(name, text):
        b = text.encode("utf-8", "replace"); open(os.path.join(dst, name), "wb").write(b)
        meta.setdefault("files", {})[name] = {"sha256": hashlib.sha256(b).hexdigest(), "chars": len(text), "lines": text.count("\n") + 1}; ok.append("%s (%d chars)" % (name, len(text)))
    if page:
        r = go(page)
        if r is not None and r.content[:5] == b"%PDF-": pdf, page_pdf = None, r; t, n = pdf_text(r.content); meta["pages"] = n; save("text.txt", t); open(os.path.join(dst, "original.pdf"), "wb").write(r.content)
        elif r is not None:
            p = T(); p.feed(r.content.decode(r.encoding if r.encoding and r.encoding.lower() != "iso-8859-1" else "utf-8", "replace")); meta["citation_meta"] = p.meta[:60]; save("page.txt", p.text())
            if not pdf:
                c = [v for n, v in p.meta if n.lower() == "citation_pdf_url"]
                if c: pdf = up.urljoin(r.url, c[0])
    if pdf:
        r = go(pdf)
        if r is not None and r.content[:5] == b"%PDF-":
            t, n = pdf_text(r.content); meta["pages"] = n; meta["pdf_sha256"] = hashlib.sha256(r.content).hexdigest(); save("text.txt", t); open(os.path.join(dst, "original.pdf"), "wb").write(r.content)
        elif r is not None: meta["note"] = "pdf url did not return a PDF"
    if htm:
        r = go(htm)
        if r is not None:
            p = T(); p.feed(r.content.decode("utf-8", "replace")); meta.setdefault("citation_meta", p.meta[:60]); save("html.txt", p.text())
    json.dump(meta, open(os.path.join(dst, "meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("key=%s saved=%s pages=%s" % (a.key, ok, meta.get("pages"))); print("dir=" + dst)
    for q in meta["requests"]: print("  %s %s %s %sB" % (q["status"], q["outcome"], q["url"], q["bytes"]))
    for n, v in (meta.get("citation_meta") or [])[:14]: print("  %s = %s" % (n, v[:200]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="c", required=True)
    s = sp.add_parser("search"); s.add_argument("--who", required=True); s.add_argument("--scope", default="1"); s.add_argument("--q", default=""); s.add_argument("--aq")
    s.add_argument("--channels", default="arxiv,openalex"); s.add_argument("--n", type=int, default=20); s.add_argument("--abs", type=int, nargs="?", const=700, default=0)
    g = sp.add_parser("get"); g.add_argument("--who", required=True); g.add_argument("--key", required=True)
    for x in ("arxiv", "page", "pdf", "html"): g.add_argument("--" + x)
    sp.add_parser("preload")
    a = ap.parse_args(); preload()
    {"search": cmd_search, "get": cmd_get, "preload": lambda a: None}[a.c](a)
