# -*- coding: utf-8 -*-
"""S7 滚雪球：对种子论文取后向引用（references）与前向引用（citations），按关键词筛出候选。

来源：Semantic Scholar Graph API 的公开端点（无 key）；失败时退到 OpenAlex 公开端点（无 key）。
只用标准库。429/403/5xx 退避重试，最多 3 次；仍失败就记为 FAILED，由主代理记入 UNVERIFIED.md。

用法:  python -I snowball.py <out_json> <round_label> <arxiv_id> [<arxiv_id> ...]
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.error

UA = "lit-review-snowball/1.0 (python-urllib; academic literature check)"
S2 = "https://api.semanticscholar.org/graph/v1/paper/"
FIELDS = "title,year,venue,citationCount,externalIds"

KEYWORDS = re.compile(
    r"trajector|motion forecast|motion predict|driving|agent|exhaustive|brute[- ]force|ground[- ]truth|exact|oracle|"
    r"leave[- ]one[- ]out|counterfactual|maxim|minim|extreme|worst[- ]case|arg ?max|top[- ]?k|best[- ]of|"
    r"finite population|survey|control variate|proxy|proxies|surrogate|attribution|ablation|patching|"
    r"interaction|subset selection|combinatorial|swap|replace|perturbation|headroom|upper bound|confidence interval",
    re.I)


def get(url):
    status = None
    for attempt, backoff in enumerate((0, 5, 15, 40)):
        if backoff:
            time.sleep(backoff)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = json.loads(r.read().decode("utf-8", "replace"))
            time.sleep(1.2)
            return 200, data
        except urllib.error.HTTPError as e:
            status = e.code
            if e.code in (429, 403, 500, 502, 503, 504) and attempt < 3:
                continue
            return status, None
        except Exception as e:  # noqa
            status = "ERR:" + type(e).__name__
            if attempt < 3:
                continue
            return status, None
    return status, None


def s2_list(arxiv_id, kind):
    """kind = references | citations；最多取 1000 条（citations 按 API 默认顺序）。"""
    out, offset = [], 0
    key = "citedPaper" if kind == "references" else "citingPaper"
    while offset < 1000:
        url = f"{S2}arXiv:{arxiv_id}/{kind}?fields={FIELDS}&limit=500&offset={offset}"
        st, data = get(url)
        if st != 200 or not data:
            return st, out
        rows = data.get("data") or []
        for r in rows:
            p = r.get(key) or {}
            if p.get("title"):
                out.append({"title": p["title"], "year": p.get("year"), "venue": p.get("venue"),
                            "cites": p.get("citationCount"), "ids": p.get("externalIds") or {}})
        if "next" not in data or not rows:
            break
        offset = data["next"]
    return 200, out


def openalex_list(arxiv_id, kind):
    st, w = get("https://api.openalex.org/works/https://doi.org/10.48550/arXiv." + arxiv_id)
    if st != 200 or not w:
        return st, []
    wid = w["id"].rsplit("/", 1)[-1]
    flt = ("cited_by:" if kind == "references" else "cites:") + wid
    out, cursor = [], "*"
    while cursor and len(out) < 1000:
        url = ("https://api.openalex.org/works?filter=" + flt +
               "&per-page=200&select=title,publication_year,cited_by_count,doi,primary_location&cursor=" +
               urllib.parse.quote(cursor))
        st, data = get(url)
        if st != 200 or not data:
            return st, out
        for p in data.get("results", []):
            if p.get("title"):
                src = ((p.get("primary_location") or {}).get("source") or {}).get("display_name")
                out.append({"title": p["title"], "year": p.get("publication_year"), "venue": src,
                            "cites": p.get("cited_by_count"), "ids": {"DOI": p.get("doi")}})
        cursor = (data.get("meta") or {}).get("next_cursor")
    return 200, out


def main():
    out_json, label, seeds = sys.argv[1], sys.argv[2], sys.argv[3:]
    try:
        with open(out_json, encoding="utf-8") as f:
            allres = json.load(f)
    except Exception:
        allres = {}
    for sid in seeds:
        rec = {"round": label}
        for kind in ("references", "citations"):
            st, rows = s2_list(sid, kind)
            src = "semanticscholar"
            if st != 200:
                st2, rows2 = openalex_list(sid, kind)
                if st2 == 200:
                    st, rows, src = st2, rows2, "openalex"
                else:
                    src = f"FAILED(s2={st},openalex={st2})"
            hits = [r for r in rows if KEYWORDS.search(r["title"] or "")]
            rec[kind] = {"source": src, "status": st, "n": len(rows), "n_keyword": len(hits), "rows": rows}
            print(f"{sid} {kind:<10} src={src} n={len(rows)} keyword_hits={len(hits)}", flush=True)
        allres[sid] = rec
        with open(out_json, "w", encoding="utf-8") as f:
            json.dump(allres, f, ensure_ascii=False)


if __name__ == "__main__":
    main()
