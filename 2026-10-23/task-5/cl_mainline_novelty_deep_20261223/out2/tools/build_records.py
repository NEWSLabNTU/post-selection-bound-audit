# -*- coding: utf-8 -*-
"""Write records/screen.json (one decision per returned work) and records/readings.json (one record per work marked for opening, plus the named ones).
Final verdicts: tools/final_cards.py overrides the first readers where the main session decided after the second reading."""
import collections, importlib.util, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace("\\", "/"); J = lambda f: json.load(open(H + "/records/" + f, encoding="utf-8"))
sp = importlib.util.spec_from_file_location("fc", H + "/tools/final_cards.py"); fc = importlib.util.module_from_spec(sp); sp.loader.exec_module(fc)
W = {w["uid"]: w for w in J("items_dom.json")}; X = J("reads_raw.json"); C = J("screen_codes.json"); WHY = J("open_why.json"); SAME = {a: c for a, b, c in J("read_same.json")}; F = {}
for l in open(H + "/records/fetch_status.jsonl", encoding="utf-8"): j = json.loads(l); F[j["uid"]] = j if j["ok"] or j["uid"] not in F else F[j["uid"]]
AL = {"W2366": "W2328", "W2368": "W2328", "W2422": "W2424"}                     # review page of PRANK; second link to the Chalmers thesis
SUPPL = {"W2371": "SmartRefine", "W2374": "RAG-TP", "W2382": "KnowMTP"}
M = json.load(open(H + "/../out/records/merged.json", encoding="utf-8"))["papers"]; tk = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower()); mt = {}
for k, p in M.items(): mt[tk(p["title"])] = k
def supp_key(n): c = [k for t, k in mt.items() if tk(n) in t and M[k]["opened_by"]]; return c[0] if c else None
R = {"N1": "题名和摘要只讲新结构、表示、损失、预训练或训练办法，没有两侧做法的迹象", "N2": "综述、数据集、基准或评测指标", "N3": "不是预测或规划轨迹与运动的工作（控制、跟踪、建图、抓取、视频生成等）", "O": "摘要显示有输出侧做法", "P": "摘要显示有输入侧做法", "U": "摘要不足以判断", "N4": "没有摘要，题名看不出"}
T = {"no abstract in any answer, title alone cannot decide": "没有摘要，单看题名不能判断", "link without a usable title": "网页检索给的链接，没有可用题名", "second look by the main session: title or abstract names a filter, a correction, a constraint or an input that is repaired": "主会话复看：题名或摘要提到过滤、修正、约束或输入修复", "marked outside by the word rule, may concern moving agents": "按词表划在领域外，复看后认为可能与运动对象有关"}
out = []; rd = []; prob = []
def body(k):
    d = "%s/fulltext/%s/" % (H, k); c = [(os.path.getsize(d + f), f) for f in ("text.txt", "html.txt", "page.txt") if os.path.exists(d + f)]; t = [x for x in c if x[1] == "text.txt" and x[0] > 8000] or sorted(c)[-1:]; return "fulltext/%s/%s" % (k, t[0][1])
for u, w in W.items():
    t = w["title"] or w["ids"][0]; r = {"uid": u, "ids": w["ids"], "title": t, "year": w["year"], "by": w["by"], "seen": w["seen"], "merged_key": None}
    if u in SAME: r.update(decision="已在合并记录", reason="打开后确认与第一次交付读过的是同一篇", merged_key=SAME[u])
    elif u in SUPPL: r.update(decision="已在合并记录", reason="第一次交付读过的 %s 的附录" % SUPPL[u], merged_key=supp_key(SUPPL[u])); prob += [] if r["merged_key"] else [("no key", u)]
    elif w["dom"] == "merged": r.update(decision="已在合并记录", reason="第一次交付已打开正文", merged_key=w["merged_key"])
    elif u in WHY: why = WHY[u]; r.update(decision="打开正文", reason=T.get(why) or R[why.split()[-1]])
    elif w["dom"] is True: r.update(decision="与两侧做法无关", reason=R[C["code"][u]])
    else: r.update(decision="领域外", reason=w.get("note") or ("复看后仍不属于轨迹、运动或驾驶" if u in C["outside"] else "题名和摘要不涉及预测或规划轨迹、运动、驾驶"))
    out.append(r)
grp = collections.defaultdict(list)
for r in out:
    if r["decision"] == "打开正文": grp[AL.get(r["uid"], r["uid"])].append(r["uid"])
for u, us in grp.items():
    w = W[u]; ids = [i for v in us for i in W[v]["ids"]]; o = dict(fc.READ.get(u, {})); p = X.get(u)
    if p and p["status"] == "read":
        f = body(F[u]["key"]); x = open("%s/%s" % (H, f), encoding="utf-8").read(); fl = tk(x + " " + " ".join(v for _, v in json.load(open("%s/%s/meta.json" % (H, os.path.dirname(f)), encoding="utf-8")).get("citation_meta") or [])); n = x.count("\n") + 1
        t = next((c for c in (fc.TITLE.get(u), p["title"], w["title"]) if c and len(tk(c)) > 12 and tk(c)[:40] in fl), None)
        if not t: prob.append(("title", u, p["title"][:90], w["title"][:90])); t = p["title"]
        tb = [s for s in p["tables"] if re.findall(r"\d+", s["lines"]) and max(int(v) for v in re.findall(r"\d+", s["lines"])) <= n]
        if len(tb) != len(p["tables"]): prob.append(("lines", u, len(p["tables"]) - len(tb), n))
        if len(x) < 8000: prob.append(("short", u, len(x), t[:70]))
        e = {"key": F[u]["key"], "uids": us, "ids": ids, "title": t, "first_author": p["first_author"], "year": p["year"], "venue": p["venue"], "url": F[u]["via"], "status": "读过正文", "read_depth": "experiments_read", "file": f, "tables_checked": tb, "sides": p["sides"], **{"c%d" % i: p["c%d" % i] for i in range(1, 6)}, "verdict": p["verdict"], "level": p["level"], "results": "", "read_by": p["reader"], "note": p["note"]}
    else:
        h = F.get(u, {}); e = {"key": (h.get("key") or u.lower()), "uids": us, "ids": ids, "title": w["title"] or w["ids"][0], "first_author": w["by"], "year": w["year"], "venue": w["venue"], "url": h.get("via") or w["ids"][0], "status": "只读过摘要" if w["abs"] else "未能访问", "verdict": "不判", "level": None, "why_no_body": h.get("how") or "没有找到公开副本", "results": ""}
    e.update(o); rd.append(e)
rd += fc.NAMED; json.dump(out, open(H + "/records/screen.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0); json.dump(rd, open(H + "/records/readings.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("works", len(out), dict(collections.Counter(r["decision"] for r in out))); print("readings", len(rd), dict(collections.Counter((e["status"], e["verdict"], e["level"]) for e in rd))); print("problems", len(prob)); [print("  ", q) for q in prob]
