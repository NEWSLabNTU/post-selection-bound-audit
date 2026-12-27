# -*- coding: utf-8 -*-
"""Run each acceptance check on the real files (must pass) and on a copy in which one single field is wrong (must fail).
usage: run_checks.py RUNNAME p1 p2 ...    Output goes to records/checks/RUNNAME/."""
import hashlib, json, os, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O1 = os.path.join(os.path.dirname(H), "out"); T = os.path.join(H, "tools", "checks.py")
run = sys.argv[1]; D = os.path.join(H, "records", "checks", run)
if os.path.exists(D): sys.exit("exists: " + D)
os.makedirs(D); J = lambda p: json.load(open(p, encoding="utf-8")); rec = lambda n: os.path.join(H, "records", n)
norm = lambda q: re.sub(r"\s+", " ", q or "").strip().lower()


def dump(n, o):
    p = os.path.join(D, n); json.dump(o, open(p, "w", encoding="utf-8"), ensure_ascii=False); return p
def lines(n, L):
    p = os.path.join(D, n); open(p, "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n"); return p
def jl(p): return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def neg(p):
    """-> (what is changed, extra arguments)"""
    if p == "p1":
        d = J(os.path.join(O1, "SEARCH_LOG_NOVELTY_DEEP_20261223.json")); q = J(rec("selected.json"))[0]["norm"]
        r = next(r for r in d["records"] if norm(r["query"]) == q and r["hits"] is None); r["hits"] = 5
        return "log copy: record n=%d hits null -> 5" % r["n"], ["--log", dump("neg_p1_log.json", d)]
    if p == "p2":
        R = jl(rec("searchlog_rerun_all.jsonl")); r = next((r for r in R if r.get("sel") and r["hits"] is None), None)
        if r: w = "search record copy: %s %s (status %s) hits null -> 0" % (r["sel"], r["channel"], r["status"]); r["hits"] = 0
        else: r = R[0]; w = "search record copy: %s %s status 200 -> 429, hits kept" % (r["sel"], r["channel"]); r["status"] = "429"
        return w, ["--searchlog", lines("neg_p2.jsonl", [json.dumps(x, ensure_ascii=False) for x in R])]
    if p in ("p3", "p4"):
        X = J(rec("readings.json"))
        x = next(x for x in X if x["status"] == "读过正文" and (x["verdict"] == "没有做" if p == "p3" else bool(re.search("RetroMotion|Forecast-PEFT", x["title"])))); x["status"] = "只读过摘要"
        return "reading record copy: %s status 读过正文 -> 只读过摘要, verdict %s kept" % (x["key"], x["verdict"]), ["--readings", dump("neg_%s.json" % p, X)]
    if p == "p5":
        L = open(os.path.join(H, "REPORT_NOVELTY_DEEP_SUPP01_20261223.md"), encoding="utf-8").read().splitlines(); i = next(i for i, l in enumerate(L) if l.startswith("| （a）"))
        L[i] = L[i].replace("已答复", "没有答复"); return "report copy: state in the first section (a) row 已答复 -> 没有答复", ["--report", lines("neg_p5.md", L)]
    if p == "p6":
        q = os.path.join(D, "neg_p6.md"); open(q, "wb").write(open(os.path.join(O1, "REPORT_NOVELTY_DEEP_20261223.md"), "rb").read() + b" "); return "copy of the delivered report with one space added at the end", ["--oldreport", q]
    if p == "e1":
        R = jl(rec("requests.jsonl")); r = next(r for r in R if r["outcome"] == "refused"); s = dict(r); s["time"] = R[-1]["time"]
        return "request record copy: one refused url requested once more", ["--requests", lines("neg_e1.jsonl", [json.dumps(x, ensure_ascii=False) for x in R + [s]])]
    if p == "e2":
        b = os.path.join(D, "briefs"); os.makedirs(b)
        for k, f in enumerate(sorted(os.listdir(rec("briefs")))):
            t = open(os.path.join(rec("briefs"), f), encoding="utf-8").read(); open(os.path.join(b, f), "w", encoding="utf-8", newline="\n").write(t.replace("不再请求这个网址", "") if k == 0 else t)
        return "briefs copy: the no-repeat rule cut from the first brief", ["--briefs", b]
    if p == "e3":
        X = J(rec("readings.json")); x = next(x for x in X if x["level"] in ("A", "B", "C", "D") and re.search(r"\.\d", x["results"])); x["results"] += " 7.77777"
        return "reading record copy: one number that is not in the text added to %s" % x["key"], ["--readings", dump("neg_e3.json", X)]


out = []; allok = True
def go(p, extra, tag):
    r = subprocess.run([sys.executable, "-B", T, p] + extra, capture_output=True); t = r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")
    open(os.path.join(D, "%s_%s.txt" % (p, tag)), "w", encoding="utf-8").write(t); return r.returncode, t
out.append("checks.py sha256 " + hashlib.sha256(open(T, "rb").read()).hexdigest())
for p in sys.argv[2:]:
    c, t = go(p, [], "real"); out.append("%s real files: exit %d (0 wanted) %s" % (p, c, t.strip().splitlines()[-1] if t.strip() else "")); allok &= c == 0
    try: w, e = neg(p)
    except StopIteration: out.append("%s wrong copy: cannot be built, no such record" % p); allok = False; continue
    c, t = go(p, e, "wrong"); ok = c == 1 and ("RESULT %s: FAIL" % p) in t; out.append("%s wrong copy (%s): exit %d (1 wanted) %s" % (p, w, c, t.strip().splitlines()[-1] if t.strip() else "")); allok &= ok
out.append("ALL AS WANTED" if allok else "NOT AS WANTED"); open(os.path.join(D, "SUMMARY.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n"); print("\n".join(out)); sys.exit(0 if allok else 1)
