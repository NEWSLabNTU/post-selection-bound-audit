# -*- coding: utf-8 -*-
"""Acceptance checks for SUPP01. Every sub-command prints the observed and the expected value and exits 0 (pass) or 1 (fail).
Raw interface answers are parsed here with code of its own (not imported from lit2.py)."""
import argparse, collections, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
B = "D:/Codex/2026-10-23/task-5/cl_mainline_novelty_deep_20261223"; O1 = B + "/out"; O2 = B + "/out2"
GATE = "D:/Codex/2026-10-23/task-5/cl_mainline_novelty_gate_20261223"
ap = argparse.ArgumentParser(); ap.add_argument("prop")
for k, v in dict(log=O1 + "/SEARCH_LOG_NOVELTY_DEEP_20261223.json", oldreport=O1 + "/REPORT_NOVELTY_DEEP_20261223.md", recount=GATE + "/RECOUNT_NOVELTY_LOG_20261223.md",
                 supp=GATE + "/SUPP01_NOVELTY_DEEP_TRAJ_SCOPE_20261223.md", selected=O2 + "/records/selected.json", searchlog=O2 + "/records/searchlog_rerun_all.jsonl",
                 newlog=O2 + "/SEARCH_LOG_NOVELTY_DEEP_SUPP01_20261223.json", report=O2 + "/REPORT_NOVELTY_DEEP_SUPP01_20261223.md", screen=O2 + "/records/screen.json",
                 readings=O2 + "/records/readings.json", merged=O1 + "/records/merged.json", requests=O2 + "/records/requests.jsonl", refused=O2 + "/records/refused_urls.jsonl",
                 commands=O2 + "/records/commands_all.jsonl", briefs=O2 + "/records/briefs", snapshot=O2 + "/records/out_snapshot_before.json", outdir=O1).items():
    ap.add_argument("--" + k, default=v)
a = ap.parse_args(); bad = []
norm = lambda q: re.sub(r"\s+", " ", q or "").strip().lower()
tkey = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower())[:60]
nid = lambda s: re.sub(r"v\d+$", "", re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|https?://arxiv\.org/abs/|arxiv:|doi:)", "", (s or "").strip().lower())).replace("10.48550/arxiv.", "")
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
J = lambda p: json.load(open(p, encoding="utf-8"))
JL = lambda p: [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
LAB = {"arxiv": "arXiv", "openalex": "OpenAlex", "crossref": "Crossref", "s2": "Semantic Scholar"}


def say(name, observed, expected):
    ok = observed == expected
    print("%-58s observed %s | expected %s | %s" % (name, observed, expected, "OK" if ok else "DIFFERENT"))
    if not ok: bad.append(name)


def need(name, items, limit=12):
    say(name + " (violations)", len(items), 0)
    for i in items[:limit]: print("     -", i)


def p1():
    R = [r for r in J(a.log)["records"] if r["type"] == "keyword_search"]
    st = collections.defaultdict(lambda: [False, False])            # norm text -> [unanswered in scope 1, answered anywhere]
    for r in R:
        s = st[norm(r["query"])]
        if r["hits"] is None: s[0] |= str(r["scope"]) == "1"
        else: s[1] = True
    mine = {q for q, (u, ans) in st.items() if u and not ans}
    L = open(a.recount, encoding="utf-8").read().splitlines()
    say("number of never-answered scope-1 searches", len(mine), int(re.search(r"(\d+) never answered", L[6]).group(1)))
    listed = {norm(m.group(1)) for m in (re.match(r"^\s+\d+ (.+)$", l) for l in L[20:52]) if m}
    # the recount record cuts long texts, so a listed text may be a prefix of the full one
    left = [q for q in mine if not any(q == l or q.startswith(l) for l in listed)]
    say("texts listed in the recount record, lines 21-52", len(listed), len(mine)); need("selected texts absent from the recount record", left)
    S = J(a.selected); say("selected.json holds the same set", {norm(s["query"]) for s in S} == mine and len(S) == len(mine), True)


def raw_hits(ch, p):
    b = open(p, "rb").read().decode("utf-8")
    if ch == "arxiv": return int(re.search(r"totalResults[^>]*>(\d+)<", b).group(1)), len(re.findall(r"<entry>", b))
    j = json.loads(b)
    if ch == "openalex": return j["meta"]["count"], len(j["results"])
    if ch == "crossref": return j["message"]["total-results"], len(j["message"]["items"])
    return j.get("total"), len(j.get("data") or [])


def p2():
    S = J(a.selected); R = [r for r in JL(a.searchlog) if r.get("sel")]; by = collections.defaultdict(list); wrong = []; raws = []
    for r in R:
        by[r["sel"]].append(r); ok = r["status"] == "200"
        if ok != (r["hits"] is not None): wrong.append((r["sel"], r["channel"], r["status"], "hits", r["hits"]))
        if ok:
            p = os.path.join(O2, r["raw"])
            if sha(p) != r["raw_sha256"]: raws.append((r["sel"], r["channel"], "raw file digest"))
            elif raw_hits(r["channel"], p) != (r["hits"], r["returned"]): raws.append((r["sel"], r["channel"], raw_hits(r["channel"], p), (r["hits"], r["returned"])))
    need("records whose hit count contradicts the status", wrong); need("hit counts that differ from the saved raw answer", raws)
    need("search text sent under another original text", [r["sel"] for r in R if norm(r["orig"]) != next(s["norm"] for s in S if s["sel"] == r["sel"])])
    un = [s["sel"] for s in S if not any(r["status"] == "200" for r in by[s["sel"]])]
    print("searches answered by at least one channel: %d of %d; not answered by any: %s" % (len(S) - len(un), len(S), un))
    T = open(a.report, encoding="utf-8").read().splitlines(); miss = []
    for s in S:
        row = [l for l in T if l.startswith("| " + s["sel"] + " |")]
        if len(row) != 1: miss.append((s["sel"], "rows", len(row))); continue
        if s["query"] not in row[0]: miss.append((s["sel"], "query text"))
        for ch in {r["channel"] for r in by[s["sel"]]}:
            rs = [r for r in by[s["sel"]] if r["channel"] == ch]; first = next((r for r in rs if r["status"] == "200"), None)
            w = "%s %d" % (LAB[ch], first["hits"]) if first else "%s 没有答复（%s）" % (LAB[ch], rs[0]["status"])
            if not re.search(re.escape(w) + r"(?!\d)", row[0]): miss.append((s["sel"], "row lacks", w))
        if (s["sel"] in un) != ("所有渠道都没有答复" in row[0]): miss.append((s["sel"], "overall state"))
    need("report rows that differ from the search records", miss)
    N = J(a.newlog)["records"]; k = lambda r: (r["query"], r["channel"], r["time"], r["hits"], r["status"])
    need("search records missing or different in the new log", [k(r)[:2] for r in R if k(r) not in {k(x) for x in N if x["type"] == "keyword_search"}])


def level_ok(x):
    c = [x["c%d" % i] for i in range(1, 6)]; L = x["level"]
    if L == "A": return all(v == "是" for v in c)
    if L == "B": return c[0] == "是" and c[2] in ("是", "部分") and c[3] in ("是", "部分") and not all(v == "是" for v in c)
    if L == "none": return not (c[0] == "是" and c[2] == "是" and c[3] in ("是", "部分"))
    return L in ("C", "D")


def reading_faults(x):
    f = []; k = x["key"]
    if x["status"] == "读过正文":
        p = os.path.join(O2, x["file"])
        if not os.path.exists(p): return [(k, "no saved text")]
        t = open(p, encoding="utf-8").read(); n = t.count("\n") + 1; m = J(os.path.join(os.path.dirname(p), "meta.json"))
        if m["files"][os.path.basename(p)]["sha256"] != sha(p): f.append((k, "saved text changed"))
        if len(t) < 8000: f.append((k, "saved text too short to be a body", len(t)))
        if x["read_depth"] != "experiments_read": f.append((k, "experiments not read"))
        if not x["tables_checked"]: f.append((k, "no table or result section named"))
        for s in x["tables_checked"]:
            r = [int(v) for v in re.findall(r"\d+", s["lines"])]
            if not r or max(r) > n: f.append((k, "line range outside the text", s["lines"]))
        if tkey(x["title"])[:40] not in tkey_all(t + " " + " ".join(v for _, v in m.get("citation_meta") or [])): f.append((k, "title not found in the opened text"))
        if x["verdict"] not in ("做了", "没有做", "不在分母") or x["level"] not in ("A", "B", "C", "D", "none"): f.append((k, "no verdict or level"))
        elif not level_ok(x): f.append((k, "level does not follow from c1-c5", x["level"], [x["c%d" % i] for i in range(1, 6)]))
        elif (x["level"] in "ABC") != (x["verdict"] == "做了"): f.append((k, "verdict and level disagree"))
    else:
        if x["status"] not in ("只读过摘要", "未能访问"): f.append((k, "unknown status", x["status"]))
        if x["verdict"] != "不判" or x["level"] is not None: f.append((k, "verdict given without the body", x["verdict"], x["level"]))
    return f


def tkey_all(s): return re.sub(r"[^a-z0-9]", "", s.lower())


def p3():
    S = J(a.screen); idx = {}; R = [r for r in JL(a.searchlog) if r["status"] == "200"]
    for s in S:
        for i in s["ids"]: idx[nid(i)] = s
    miss = [i for r in R for i in r["ids"] if nid(i) not in idx]
    print("returned entries %d, distinct works in the screening table %d" % (sum(len(r["ids"]) for r in R), len(S))); need("returned entries absent from the screening table", miss)
    print("decisions:", dict(collections.Counter(s["decision"] for s in S)))
    need("entries without a known decision or reason", [s["title"][:70] for s in S if s["decision"] not in ("已在合并记录", "领域外", "与两侧做法无关", "打开正文") or not s["reason"]])
    P = J(a.merged)["papers"]; mid = {nid(i) for p in P.values() if p["opened_by"] for i in p["ids"]}; mt = {tkey(p["title"])[:45] for p in P.values() if p["opened_by"]}
    inm = lambda s: any(nid(i) in mid for i in s["ids"]) or tkey(s["title"])[:45] in mt
    need("marked as already in the merged record but not found there", [s["title"][:70] for s in S if s["decision"] == "已在合并记录" and not inm(s) and not s.get("merged_key")])
    X = J(a.readings); keys = {u for x in X for u in x["uids"]}
    need("marked for opening but without a reading record", [s["title"][:70] for s in S if s["decision"] == "打开正文" and s["uid"] not in keys])
    f = [y for x in X for y in reading_faults(x)]; print("reading records %d: %s" % (len(X), dict(collections.Counter((x["status"], x["verdict"]) for x in X)))); need("reading records that break the rule", f)


NAMED = {"Forecast-PEFT": "forecastpeft", "EARefiner": "earefiner", "PIRR": "10.1109/icus70319.2026.11800751", "RetroMotion": "retromotion"}


def p4():
    X = J(a.readings); T = open(a.report, encoding="utf-8").read()
    for n, k in NAMED.items():
        x = [x for x in X if k in tkey_all(x["title"]) or k in [nid(i) for i in x["ids"]] or k in x.get("alias", "")]
        say("reading records for " + n, len(x), 1)
        if x: need(n + " follows the reading rule", reading_faults(x[0])); say(n + " is named in the report", n in T, True)
        if x: print("     ", n, x[0]["status"], x[0]["verdict"], x[0]["level"])
    z = [x for x in X if "10.5281/zenodo.23009640" in [nid(i) for i in x["ids"]]]
    say("Zenodo 23009640 recorded once", len(z), 1)
    if z: say("Zenodo 23009640 state", (z[0]["status"], z[0]["verdict"], z[0]["level"]), ("只读过摘要", "不判", None))
    say("report lines naming Zenodo 23009640 as abstract only", sum("23009640" in l and "只读过摘要" in l for l in T.splitlines()) >= 1, True)


def p5():
    L = open(a.oldreport, encoding="utf-8").read().splitlines(); i0 = next(i for i, l in enumerate(L) if l.startswith("### （a）")); i1 = next(i for i, l in enumerate(L) if l.startswith("### （b）"))
    qs = [q for l in L[i0:i1] if l.startswith("- ") and not l.startswith("- 网页检索") for q in re.findall(r"`([^`]+)`", l)]
    R = [r for r in J(a.log)["records"] if r["type"] == "keyword_search"]; un = []
    for q in qs:
        pat = "^" + ".*".join(re.escape(norm(p)) for p in re.split(r"…|/", q)) .replace(r"\(\ ", r"\(") + "$"
        hit = [r for r in R if re.match(pat, norm(r["query"]))]
        if not hit: print("     abbreviated in the report, no direct match in the log:", q); continue
        if all(r["hits"] is None for r in hit): un.append((q, {norm(r["query"]) for r in hit}))
    C = open(a.recount, encoding="utf-8").read().splitlines(); n = int(re.search(r"no answered record: (\d+)", C[7]).group(1))
    say("section (a) searches without an answer in the first delivery", len(un), n)
    say("same texts as recount record lines 9-12", sorted(norm(q) for q, _ in un), sorted(norm(l.split("listed, no answer:")[1]) for l in C[8:8 + n]))
    S = {s["norm"]: s["sel"] for s in J(a.selected)}; T = open(a.report, encoding="utf-8").read().splitlines(); miss = []; J2 = [r for r in JL(a.searchlog) if r.get("sel")]
    for q, full in un:
        sel = S[sorted(full)[0]]; row = [l for l in T if l.startswith("| （a）") and "`" + q + "`" in l]
        if len(row) != 1: miss.append((q, "rows", len(row))); continue
        ans = [r for r in J2 if r["sel"] == sel and r["status"] == "200"]
        if sel not in row[0]: miss.append((q, "no", sel))
        if ("已答复" in row[0]) != bool(ans): miss.append((q, "state"))
        for r in ans:
            if not r["start"] and "%s %d" % (LAB[r["channel"]], r["hits"]) not in row[0]: miss.append((q, LAB[r["channel"]], r["hits"]))
    need("section (a) rows missing or different in the new report", miss)


def p6():
    T = open(a.supp, encoding="utf-8").read(); want = dict(re.findall(r"^C0[12] \| sha \| .*\\([^\\|]+) \| ([0-9a-f]{64})", T, re.M))
    say("delivered report SHA-256", sha(a.oldreport), want["REPORT_NOVELTY_DEEP_20261223.md"]); say("delivered log SHA-256", sha(a.log), want["SEARCH_LOG_NOVELTY_DEEP_20261223.json"])
    old = J(a.snapshot)["files"]; new = {}
    for d, _, fs in os.walk(a.outdir):
        for f in fs: p = os.path.join(d, f); new[os.path.relpath(p, a.outdir).replace("\\", "/")] = [os.path.getsize(p), sha(p)]
    say("files under out", len(new), len(old)); need("files under out added, removed or changed since the snapshot", [k for k in set(old) | set(new) if old.get(k) != new.get(k)])


def e1():
    seen = {}; again = []
    for r in JL(a.requests):
        if r["canon"] in seen: again.append((r["url"], seen[r["canon"]], r["time"]))
        if r["outcome"] == "refused": seen.setdefault(r["canon"], r["time"])
    print("requests %d, refused urls met in this run %d" % (len(JL(a.requests)), len(seen))); need("requests sent to a url after it had refused", again)
    ref = {}
    for r in JL(a.refused): ref.setdefault(r["canon"], r["time"])
    bare = {re.sub(r"^https://(?:www\.)?", "", c): t for c, t in ref.items()}; hit = []; other = []
    for c in JL(a.commands):                                        # every tool call of the main session and of the subagents in this run
        s = re.sub(r"<<\s*'?(\w+)'?[^\n]*\n.*?\n\1(?=\n|$)", " ", c["text"], flags=re.S)      # script text written to a file is not a command
        if c["tool"] in ("WebSearch", "StructuredOutput", "Write", "Edit", "__brief__", "ToolSearch", "Workflow", "SendUserFile") or "ccd_turn" in c["tool"]: continue
        if c["tool"] not in ("Bash", "PowerShell", "Read", "Glob", "Grep") and re.search(r"https?://", s): other.append((c["who"], c["time"], c["tool"], s[:120]))
        if re.search(r"(?:^|[\s;|&(])(?:curl|wget|Invoke-WebRequest|iwr|Invoke-RestMethod)\s", s): other.append((c["who"], c["time"], s[:120]))
        if "lit2.py" in s: continue                                 # the fetch tool refuses such a url by itself; its requests are checked above
        for u in re.findall(r"https?://[^\s\"'<>)\\]+", s):
            k = re.sub(r"^https?://(?:www\.)?", "", u).rstrip("/")
            if k in bare and c["time"] > bare[k]: hit.append((c["who"], c["time"], u))
    print("tool calls scanned %d" % len(JL(a.commands))); need("refused urls opened with another tool", hit); need("page requests made outside the fetch tool", other)


RULE = "同一个网址一旦对取文脚本返回验证页、登录页或拒绝，本次运行里任何工具都不再请求这个网址"


def e2():
    A = [c for c in JL(a.commands) if c["tool"] == "__brief__"]; F = {f: open(os.path.join(a.briefs, f), encoding="utf-8").read() for f in (os.listdir(a.briefs) if os.path.isdir(a.briefs) else [])}
    print("subagents in the session record %d, saved briefs %d" % (len(A), len(F)))
    need("subagents whose brief is not saved word for word", [c["who"] for c in A if not any(t.strip() in c["text"] for t in F.values())])
    need("saved briefs without the no-repeat rule", [f for f, t in F.items() if RULE not in t])


def e3():
    X = [x for x in J(a.readings) if x["level"] in ("A", "B", "C", "D")]; f = []; k = 0
    for x in X:
        t = open(os.path.join(O2, x["file"]), encoding="utf-8").read(); flat = re.sub(r"\s", "", t)
        for v in re.findall(r"(?<![\d.])\d*\.\d+", x["results"]):
            k += 1
            if v not in flat: f.append((x["key"], v))
    print("cards %d, decimals looked up %d" % (len(X), k)); need("decimals in the cards that are not in the saved text", f)


globals()[a.prop](); print("RESULT %s: %s" % (a.prop, "FAIL " + "; ".join(bad) if bad else "PASS")); sys.exit(1 if bad else 0)
