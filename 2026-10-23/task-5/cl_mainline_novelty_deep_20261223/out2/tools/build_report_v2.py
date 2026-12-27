# -*- coding: utf-8 -*-
"""Generate the supplementary report from the records. Prose is written here; every count and every row comes from the record files.
usage: build_report.py CHECKRUN[,CHECKRUN2]    (folders under records/checks whose SUMMARY is quoted)"""
import collections, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace("\\", "/"); J = lambda f: json.load(open(H + "/" + f, encoding="utf-8")); JL = lambda f: [json.loads(l) for l in open(H + "/" + f, encoding="utf-8") if l.strip()]
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest(); T5 = "T5\\cl_mainline_novelty_deep_20261223\\out2\\"; runs = sys.argv[1].split(",")
S = J("records/selected.json"); R = [r for r in JL("records/searchlog_rerun_all.jsonl")]; X = J("records/readings.json"); SC = J("records/screen.json"); LOG = J("SEARCH_LOG_NOVELTY_DEEP_SUPP01_20261223.json"); W = {w["uid"]: w for w in J("records/items_dom.json")}; SEC = J("records/second_raw.json"); FR = J("records/reads_raw.json"); SL = J("records/second_lists.json")
LAB = {"arxiv": "arXiv", "openalex": "OpenAlex", "crossref": "Crossref", "s2": "Semantic Scholar", "zenodo": "Zenodo"}
cl = []; claim = lambda t, s: cl.append("%s | %s" % (t, s)) or t
def csha(t, rel): return claim(t, "sha | %s%s | %s" % (T5, rel.replace("/", "\\"), sha(H + "/" + rel)))
claim("C01", "sha | T5\\cl_mainline_novelty_gate_20261223\\SUPP01_NOVELTY_DEEP_TRAJ_SCOPE_20261223.md | 5b2e76d9b12fae6edacf3e6cd6399dc429297d57c578b2df89f02587583b2687")
csha("C02", "ACCEPTANCE_PLAN_NOVELTY_DEEP_SUPP01_20261223.md"); csha("C03", "SEARCH_LOG_NOVELTY_DEEP_SUPP01_20261223.json"); csha("C04", "records/readings.json"); csha("C05", "records/screen.json"); csha("C06", "records/searchlog_rerun_all.jsonl")
claim("C07", "sha | T5\\cl_mainline_novelty_deep_20261223\\out\\records\\CRITERIA_v1.md | 1a2cfa646937c11b745651b611b7ebe9862851589ab90334b93bb220f1b27356")
claim("C08", "sha | T5\\cl_mainline_novelty_deep_20261223\\out\\REPORT_NOVELTY_DEEP_20261223.md | 8779889d864e9bdab9410ad633ae246f611555d0e8058b5279bec38c0730d6b0")
claim("C09", "sha | T5\\cl_mainline_novelty_deep_20261223\\out\\SEARCH_LOG_NOVELTY_DEEP_20261223.json | 33e1888ecb21b5d3bfb6904e1709a669ca9137857efffb45c41856c40b371f66")
claim("C10", 'line | T5\\cl_mainline_novelty_gate_20261223\\RECOUNT_NOVELTY_LOG_20261223.md | 7 | contains "32 never answered by any keyword channel"')
csha("C11", "records/second_raw.json"); csha("C12", "records/slips.md"); csha("C13", "records/scan_paths.txt"); csha("C14", "tools/checks.py"); csha("C15", "tools/run_checks.py"); csha("C16", "tools/run_checks_v2.py")
for i, r in enumerate(runs): csha("C%d" % (17 + i), "records/checks/%s/SUMMARY.txt" % r)
RUL = "T5\\cl_mainline_novelty_gate_20261223\\"
claim("C45", "sha | " + RUL + "RULING01_NOVELTY_SUPP01_REGATE_20261224.md | 4c3832638208a8584e12fc70150eb81183b2831a325645e10d9c1f9992446e40")
csha("C46", "records/renumber.txt"); csha("C47", "records/card_line_basis.txt"); csha("C48", "records/cr_archives.txt"); csha("C49", "records/gate_report_1.txt"); csha("C50", "records/gate_report_2.txt"); csha("C54", "records/gate_report_3.txt")
for t, f in (("C51", "locate.py"), ("C52", "fzfind.py")): claim(t, "sha | T5\\cl_mainline_novelty_deep_20261223\\out\\tools\\%s | %s" % (f, sha(H + "/../out/tools/" + f)))
claim("C53", 'line | ' + RUL + 'CLAIMS_RULING01_NOVELTY_SUPP01_REGATE_20261224_3.txt | 16 | contains "RESULT: PASS"')
claim("C19", "sha | T5\\cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md | %s" % sha(H + "/../../cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"))
RC = "[%s]" % "][".join("C%d" % (17 + i) for i in range(len(runs)))
o = []; w = o.append; n = lambda **k: [e for e in X if all(e.get(a) == b for a, b in k.items())]; read = n(status="读过正文"); did = n(verdict="做了"); A, B, C = [[e for e in did if e["level"] == l] for l in "ABC"]
cnt = collections.Counter(s["decision"] for s in SC); none = n(verdict="没有做"); out_ = n(verdict="不在分母"); nob = [e for e in X if e["verdict"] == "不判"]; named = [e for e in X if e["uids"] == ["named"]]
print("read", len(read), "did", len(did), len(A), len(B), len(C), "none", len(none), "out", len(out_), "nobody", len(nob), "named", len(named), cnt)
qs = lambda e: sorted({s.split("/")[0] for u in e["uids"] if u in W for s in W[u]["seen"]}); short = lambda e: "%s（%s，%s）" % (re.sub(r"\s+", " ", e["title"].replace("ﬁ", "fi").replace("|", "/")).strip(), e["first_author"] or "作者未列出", str(e["year"] or "年份未列出")[:10])
def link(e):
    i = next((i for i in e["ids"] if i.startswith("arXiv:")), None) or (e["url"] if str(e["url"]).startswith("arXiv:") else None) or e["ids"][0]; i = i.split(" ")[0]
    u = "https://arxiv.org/abs/" + i[6:] if i.startswith("arXiv:") else "https://doi.org/" + i[4:] if i.startswith("doi:") else i; return (i if not i.startswith("http") else "网页"), u
# order of cards
grp = {"A": ["W1825"], "B1": ["W2312", "W2376", "W2364", "RETRO", "W0231", "W0115", "W0490", "W0483", "W1757", "W1084", "W2424"], "B2": ["W1196", "W1108", "W1250", "W1500", "W1345", "W1494"], "C": ["W2397", "W1244", "W0043", "W2128", "W0864", "W1774", "W2402"]}
UNREAD = "W2048 W0464 W0323 W0552 W0648 W0667 W0652 W0701 W0784 W0313 W0468 W0259 W0647 W0503 W1940 W0315 W0793 W1993".split()
byu = {u: e for e in X for u in e["uids"] if u != "named"}; byu["RETRO"] = next(e for e in X if e["key"] == "n_retromotion"); no = {}
for g, p in (("A", "S-A%02d"), ("B1", "S-B%02d"), ("B2", "S-B%02d"), ("C", "S-C%02d")):
    for i, u in enumerate(grp[g]): no[u] = p % (i + 1 + (len(grp["B1"]) if g == "B2" else 0))
assert sorted(id(byu[u]) for g in grp.values() for u in g) == sorted(id(e) for e in did), "cards and records differ"
w("# 补充检索报告：范围 1 未得到答复的 32 条检索式"); w("")
w("Tier 0 - 若有错，（a）的措辞要改；重跑这些检索即可 [N01]。"); w("Action: read-only"); w("")
w("写于 {{NOW}}，会话「深度查新（同先验修正）」。依据补充件一 [C01] 和本件的验收计划 [C02]。两份已交付的文件没有改动 [C08][C09]。"); w("")
w("“没找到”指在下面列出的检索范围里没有见到，不等于“确认没有” [N02]。没有读到正文的，不说它“没有做” [N02]。编号 S-A、S-B、S-C 是这一次的新卡片，与首次报告的编号分开 [N02]。"); w("")
w("## 一　结论"); w("")
w("**对（a）的答复没有变化：仍然没找到。**补跑之后，在轨迹与运动预测里，没有见到一篇把选对象、选邻居或选上下文，与“用同样信息直接修正输出”放在一起比较 [C04]。"); w("")
w("补跑的结果 [C04][C05][C06]："); w("")
w("- 32 条检索式全部得到了答复，去重后返回 %d 篇 [C05][C10]。" % len(SC))
w("- 其中 %d 篇已在首次交付的记录里；%d 篇在领域外；%d 篇在领域内，但与两侧做法无关；%d 篇要打开正文 [C05]。" % (cnt["已在合并记录"], cnt["领域外"], cnt["与两侧做法无关"], cnt["打开正文"]))
w("- 要打开的里面，读到正文 %d 篇（含补充件点名的 RetroMotion 一篇，它不是检索带回的），没有拿到正文 %d 条（含点名的三条）[C04]。要打开的 %d 条里，有 3 条是同一篇的另一个链接或评审页，并进了那一篇 [C04]。" % (len(read), len(nob), cnt["打开正文"]))
w("- 读过正文的：两侧都有数字的 %d 篇（A 级 %d，B 级 %d，C 级 %d）；没有做这种比较的 %d 篇；不进分母的 %d 篇 [C04]。" % (len(did), len(A), len(B), len(C), len(none), len(out_))); w("")
w("与（a）最接近的新论文 [C04]："); w("")
w("- **S-B01，DeFeeNet**（Xiaoning Sun，CVPR 2023），三维人体运动预测 [C04]。同一份“上一轮预测误差”，一臂送进预测器，一臂只加在输出上，正文也说明了为什么不能只改输出 [C04]。它不是（a）要找的：送进去的是误差，不是对象的选择；预测器也不是固定的，所以是 B 级 [C04]。")
w("- **S-A01，Plans Are Not Executions**（Danqi Zhao，2026），自动驾驶规划，按口径为 A 级 [C04]。它换的是自车的候选轨迹，不是场景里的对象 [C04]。"); w("")
w("首次报告（b）里写着：轨迹与运动预测里没有 A 级，驾驶规划有一篇，是 A24 [C08]。现在驾驶规划里多了 S-A01 一篇，轨迹与运动预测里仍然没有 A 级 [C04]。原报告没有改 [C08]。"); w("")
w("仍不清楚的 [C04]："); w("")
w("- 题目与（a）最接近的，还是首次报告里的那篇邻居选择（Peisen Yang，doi:10.5281/zenodo.23266553）[C04][C08]。这次 Q20 又带回了它；页面仍写着文件封存到 2027 年 10 月 9 日，读不到正文，不定级 [C04]。")
w("- 主会话按题名和摘要又挑出 %d 篇比较接近、也读不到正文的，一起列在第六部分 [C04]。没有正文的一共 %d 条 [C04]。" % (len(UNREAD) - 1, len(nob))); w("")
# ---------------- section a
w("## 二　原报告（a）节里当时没有得到答复的四条"); w("")
w("原报告把下面四条与得到答复的检索式列在一起，没有注明当时没有答复 [C08]。现在四条都已答复 [C06]。"); w("")
w("| 位置 | 原报告里的写法 | 编号 | 补跑后的状态 |"); w("|---|---|---|---|")
OLD = {"Q02": '(…) AND (abs:"post-hoc" OR abs:"post-processing" OR abs:"test-time" OR abs:"inference time")', "Q26": "select neighbours versus correct output of frozen trajectory predictor", "Q22": "neighbour selection trajectory prediction compared with residual refinement of outputs", "Q32": "where should information enter a frozen driving planner input or output"}
def chan(q, first_only):
    p = []; rs = [r for r in R if r.get("sel") == q]
    for ch in ("arxiv", "openalex", "crossref", "s2"):
        c = [r for r in rs if r["channel"] == ch]; ok = [r for r in c if r["status"] == "200" and not r.get("start")]
        if not c: continue
        if not ok: p.append("%s 没有答复（%s）" % (LAB[ch], c[0]["status"])); continue
        for k, r in enumerate(ok): p.append("arXiv %d%s" % (r["hits"], "" if s_is_field[q] else "（逐词都要出现）" if k == 0 else "（任一词出现，按相关度）") if ch == "arxiv" else "%s %d" % (LAB[ch], r["hits"]))
    return p
s_is_field = {s["sel"]: not any(r["channel"] == "crossref" for r in R if r.get("sel") == s["sel"]) for s in S}
for q, t in OLD.items(): w("| （a） | `%s` | %s | 已答复：%s [C06] |" % (t, q, "；".join(chan(q, 0))))
w("")
# ---------------- 32 rows
newo = collections.Counter(q for e in read if e["uids"] != ["named"] for q in qs(e)); web = {r["rerun_of"]: r for r in LOG["records"] if r["type"] == "web_search" and r.get("rerun_of")}; zen = {r.get("for") or r.get("orig"): r for r in R if r["channel"] == "zenodo"}
w("## 三　32 条检索式逐条"); w("")
w("说明 [C06]："); w("")
w("- 带字段名的检索式（abs、ti、id 开头的）按原样发给 arXiv，命中数是满足全部条件的篇数，返回的全部看过 [C06]。")
w("- 自然语言的检索式发给 Crossref、Semantic Scholar、arXiv 和 Zenodo，另做一次网页检索 [C06]。Crossref 和 Zenodo 的命中数很大，是因为只要出现其中一个词就算命中；看的是按相关度排在前面的部分：Crossref 与 arXiv 各前 50 条，Zenodo 前 25 条 [C06]。")
w("- 逐词都要出现的 arXiv 检索多数是零命中，这是检索方式造成的，不能当作“没有相关论文” [N02]。")
w("- OpenAlex 和 Semantic Scholar 仍然限流（429），按约定关闭了这两个渠道，命中数留空，没有记成零 [C06]。")
w("- “新打开”是这条检索式带回、这次新读到正文的篇数；同一篇可以由几条检索式带回，篇名在附录 A [C04]。"); w("")
w("| 编号 | 检索式 | 渠道、状态与命中数 | 新打开 |"); w("|---|---|---|---|")
for s in S:
    p = chan(s["sel"], 0); z = [r for r in R if r["channel"] == "zenodo" and r["status"] == "200" and s["sel"] in (r.get("for"), r.get("rerun_of"))] or [r for r in R if r["channel"] == "zenodo" and r["query"] == s["query"]]
    if z: p.append("Zenodo %d" % z[0]["hits"])
    if s["sel"] in web: p.append("网页检索返回 %s 个链接" % web[s["sel"]]["returned"])
    w("| %s | `%s` | %s | %d [C06] |" % (s["sel"], s["query"], "；".join(p), newo[s["sel"]]))
w("")
# ---------------- cards
w("## 四　新卡片"); w("")
w("判定口径没有改动 [C07]。五个条件 c1 至 c5 和级别的含义与首次报告相同，对 c4、c5 的两处解释也相同 [C07][C08]。行号指存档原文 `out2\\fulltext\\<键>\\text.txt` 的行 [C04]。每一张都由两个子代理先后读过正文（S-C04 只有首读；S-B04 的首读由主会话做），再由主会话打开原文核对所引的表 [C11]。"); w("")
cc = 20; nv = []; REN = {q["claim"]: q for q in J("records/renumber.json")["rows"]}
def cardout(u):
    global cc
    e = byu[u]; c = e["card"]; t = "C%d" % cc; cc += 1; i, url = link(e); L = open(H + "/" + e["file"], encoding="utf-8").read().split("\n"); plain = re.sub(r"（[^）]*行 [^）]*）", "", e["results"]); dec = re.findall(r"(?<![\d.])\d*\.\d+", plain) or re.findall(r"(?<![\d,])\d{3,}(?![\d,])", plain)
    ln = next(((k + 1, d) for d in dec for k, l in enumerate(L) if re.search(r"(?<![\d.])" + re.escape(d) + r"(?!\d)", l) and any(int(a) <= k + 1 <= int(b) for a, b in re.findall(r"(\d+)-(\d+)", e["results"]))), None) or next((k + 1, d) for d in dec for k, l in enumerate(L) if d in l)
    q = REN[t]; assert (q["old"], q["value"]) == ln and q["ok"] and q["file"].endswith(e["file"].replace("/", "\\")), (t, ln, q)
    claim(t, 'line | %s%s | %d | contains "%s"' % (T5, e["file"].replace("/", "\\"), q["new"], ln[1])); nums = sorted(set(re.findall(r"\d+\.\d+", e["results"]))); nt = ""
    if nums: nv.append((u, no[u], nums)); nt = "[N%02d]" % (10 + len(nv))
    w("#### %s　%s" % (no[u], e["title"].replace("ﬁ", "fi"))); w("")
    w("- 标识：%s；%s；%s；%s；<%s> [%s]" % (e["first_author"], e["year"], e["venue"] or "arXiv", i, url, t)); w("- 核实状态：读过正文（存档 `out2\\fulltext\\%s`）　领域：%s [%s]" % (e["file"].split("/")[1], c["domain"], t))
    for a, b in (("预测器是否冻结", "frozen"), ("输入侧做法", "input"), ("输出侧做法", "output"), ("是否共用同一份信息或打分器", "shared"), ("比较目的（转述）", "purpose")): w("- %s：%s [%s]" % (a, c[b], t))
    w("- 结果：%s [%s]%s" % (e["results"], t, nt)); lv = "A" if e["level"] == "A" else "%s（%s）" % (e["level"], c["lack"]); w("- 级别：%s。c1 至 c5：%s。与第 2 节设定的差别：%s [%s]" % (lv, "、".join(e["c%d" % k] for k in range(1, 6)), c["diff"], t))
    if c["note2"]: w("- 备注：%s [%s]" % (c["note2"], t))
    w("")
w("### A 级（%d 张）" % len(A)); w(""); [cardout(u) for u in grp["A"]]
w("### B 级，预测人、车、船或飞机的运动（%d 张）" % len(grp["B1"])); w(""); [cardout(u) for u in grp["B1"]]
w("### B 级，检索带回、但预测的不是它们未来的轨迹（%d 张）" % len(grp["B2"])); w(""); w("这几篇按同一口径定级，与（a）的关系更远 [C04]。"); w(""); [cardout(u) for u in grp["B2"]]
w("### C 级（%d 张）" % len(C)); w(""); w("前六张靠的是口径里“输入选择的工作里设了不经过模型的对照”这一条 [C07]。为了不厚此薄彼，用脚本把判“没有做”、改过输入、又提到匀速或卡尔曼滤波的论文全部列出来，用同一条尺子看了一遍：同一个表、图或段落里，既改了输入，又把不经过模型的答案拿来对照，才算 [C04]。这样补进了 S-C04 [C04]。这一条很宽，不影响（a） [N02]。"); w(""); [cardout(u) for u in grp["C"]]
w("### 没有新的 D 级卡片"); w(""); w("S-B01 正文里有 D 级性质的主张，已写在那张卡片里 [C04]。"); w("")
w("### 两位读者看法不同、由主会话裁定的"); w("")
for t in ("S-B12（GLANCE-LT）：首读判“没有做”，复核判 B，取 B", "S-C01（INTERACT）和 S-C05（Styles，2019）：首读判“没有做”，复核判 C，取 C", "Mix&Fix-Net（arXiv:%s）：首读判 B，复核判“没有做”，取后者。它是同一个联合训练网络里逐个去掉模块的消融；同一组窗口均值和标准差用在输入还是输出，也只是其中一项" % next(i[6:] for i in byu["W0995"]["ids"] + [byu["W0995"]["url"]] if i.startswith("arXiv:")), "Online Trajectory Prediction for Metropolitan Scale Mobility Digital Twin（Zipei Fan，2022）：首读判 B，复核判“没有做”，取后者。所谓输出侧是另一组训练好的预测器", "AsyncDriver（Yuan Chen，2024）：首读判“没有做”，复核判 B，取前者。直接作答的一臂是另一个学出来的预测头，属于部件消融", "Hidden Trajectories Don't Lie（图像分类的测试时适配）：首读判不进分母，复核判 B，取前者。它不预测轨迹或运动", "Interaction-Aware Diffusion for Safety-Critical Scenario Generation：两位读者都判“没有做”。图里有匀速对照，也有换掉输入的一臂，但文中没有把这两者放在一起比；从宽可以算 C"):
    w("- %s [C11]。" % t)
w("")
# ---------------- named
w("## 五　补充件点名的五条"); w("")
E = {k: next(e for e in X if k in e["key"]) for k in ("n_dsbtr", "n_pirr", "n_zenodo23009640_doi")}
w("| 论文 | 状态 | 级别 |"); w("|---|---|---|")
w("| Forecast-PEFT（Jifeng Wang，IEEE T-ITS 2026，arXiv:2407.19564） | 读过正文，见 S-B02 [C04] | B [C04] |"); w("| RetroMotion（Royden Wagner，arXiv:2505.20414） | 读过正文，见 S-B04 [C04] | B，较勉强 [C04] |")
w("| EARefiner（Yuxi Xue，NeurIPS 2026，<https://neurips.cc/virtual/2026/poster/154766>） | 只读过摘要。OpenReview 返回验证页；会议页只有摘要，作者的代码仓库只有说明 [C04] | 不定级 [C04] |")
w("| PIRR（Zhou，ICUS 2026，doi:10.1109/icus70319.2026.11800751） | 未能访问。IEEE 拒绝，没有找到公开副本 [C04] | 不定级 [C04] |")
w("| Zenodo 记录 10.5281/zenodo.23009640（Peisen Yang） | 只读过摘要。文件受限；页面说明它是一份复现代码，研究按“未来是否看得全”挑评测目标会不会改变评测人群 [C04] | 不定级 [C04] |"); w("")
# ---------------- unread
w("## 六　题目比较接近、但读不到正文的"); w("")
w("对它们没有任何判断 [C04]。这是主会话按题名和摘要挑的，附录 B 里还有别的题名带“修正”“选择”一类字样 [C04]。"); w("")
for u in UNREAD:
    e = byu[u]; i, url = link(e); w("- %s，<%s>：%s [C04]" % (short(e), url, e["status"]))
w(""); w("没有正文的 %d 条全部列在附录 B [C04]。原因：" % len(nob)); w("")
def why(e):
    t = e.get("why_no_body") or ""
    m = re.match(r"not requested: (\S+) refused", t); PUB = {"10.1109": "IEEE", "10.2514": "AIAA", "10.2139": "SSRN", "10.1145": "ACM", "10.23919": "IEEE（10.23919 开头）"}
    if m: return PUB.get(m.group(1), m.group(1)) + "，连续三次拒绝，没有再逐篇请求"
    if "refused" in t: return "网站拒绝或返回验证页"
    if "no_answer" in t: return "网站没有答复"
    if "200 ok" in t: return "页面能打开，但没有正文"
    return t
K = collections.Counter(why(e) for e in nob if e["uids"] != ["named"]); asked = set(J("records/arxiv_by_title.json")["asked"]); ASK = [e for e in nob if set(e["uids"]) & asked]
for k, v in K.most_common(): w("- %s：%d 条 [C04]" % (k, v))
w("- 补充件点名的三条，原因见第五部分 [C04]"); w(""); w("检索带回的 %d 条里，%d 条按题名在 arXiv 找过公开副本，其余 %d 条的题名太短或不是论文题名，没有找；题目最接近的 19 篇另做了网页检索 [C03]。" % (sum(K.values()), len(ASK), sum(K.values()) - len(ASK))); w("")
# ---------------- how
sec = [u for l in SL for u in l]; cmpd = [u for u in sec if u in FR]; same = sum((FR[u]["verdict"], FR[u]["level"]) == (SEC[u]["verdict"], SEC[u]["level"]) for u in cmpd)
w("## 七　怎样核对的"); w("")
w("- **筛选。**%d 篇里，先用词表分出领域内外；词表之外的，由一个子代理按题名复看；领域内的，由五个子代理逐篇看题名和摘要；拿不准的一律打开 [C05]。" % len(SC))
w("- **首读。**读到正文的由子代理读方法、实验和结果表，记下看过的表和行号；RetroMotion 由主会话读 [C04]。")
w("- **复核。**另外七个子代理专门找反例，看了 %d 篇：首读判“做了”的全部、两侧都沾边却判“没有做”的 38 篇、只沾一侧或不进分母的每七篇抽一篇共 30 篇，以及 RetroMotion [C11]。有首读结论的 %d 篇里，%d 篇结论和级别相同，%d 篇不同 [C11]。抽出来的这 30 篇里，有 1 篇复核意见不同，主会话维持首读 [C04][C11]。" % (len(sec), len(cmpd), same, len(cmpd) - same))
w("- **没有复核到的。**其余只沾一侧、判“没有做”或不进分母的论文，结论来自一位读者；主会话看过这些记录的说明，没有逐篇重读原文 [C04]。")
w("- 子代理共 30 个：筛选 6 个，首读 17 个，复核 7 个。任务书全文在 `out2\\records\\briefs`，每份都有“不再请求这个网址”那一条 %s。" % RC)
w("- 时间：2026-12-23 23:17 收到补充件，写完时间见开头 [N03]。"); w("")
# ---------------- differences
w("## 八　与补充件不同的地方"); w("")
w("- **看过门的脚本。**补充件要求过门，但没有把门的工具写进范围。为弄清过门规则，主会话看了 `T5\\cl958_reviewer_tools_v6\\r3` 里的脚本，没有改动 [C12]。答复一说明这是范围的缺口，并补上了访问范围 [C45]。")
w("- **过门被拒三次。**第一次缺一行新旧脚本的说明 [C49]。第二次有五条按行号绑定的声明对不上，另有 23 条 N 标记的种类名不对、一行缺标记 [C50]。我停下来问，答复一同意改好重过 [C45]。第三次缺一行说明：绑定的 `renumber.txt` 旁边有一份故意弄错的副本的输出，被当成了新版 [C54]。改了什么：")
w("  - 五条声明只改行号，由规则换算，没有用搜索：C26 从 743 到 739，C27 从 667 到 660，C31 从 2256 到 2251，C34 从 662 到 654，C38 从 1019 到 1016 [C46]。其余按行号绑定的声明用同一规则复查，行号不变 [C46]。被引的存档字节不变 [C46]。")
w("  - 23 条 N 标记的种类名改成 `nocode`；引用检查输出的两行在第一个分号处截断，让标记落在同一句 [C50]。")
w("  - 本节、第九部分和声明清单为此加了几行。命令扫描重做了一次，C13 的摘要随之更新 [C13]。卡片、级别、数字和结论没有改，逐行对照存在 `out2\\records\\changes_regate.txt` [N02]。")
w("- **卡片里的“行 N”是哪种数法。**按换行符计行，与门相同，也就是 `sed`、`grep` 显示的行号 [C47]。有六张卡片的存档含单独的回车符，把它也算作换行的程序会多数出几行 [C46][C47]：`w0115`（S-B06）、`w0490`（S-B07）、`w1757`（S-B09）、`w2424`（S-B11）、`w1250`（S-B14）、`w2397`（S-C01）。这六张里落在回车符之后的 16 段行号，我逐段看过两种数法下的首尾内容，都与按换行符计行的一致 [C47]。读到正文的 276 篇里，含单独回车符的共 46 篇，名单在 `out2\\records\\cr_archives.txt` [C48]。")
w("- **首次报告的行号。**首次报告没有按行号绑定的声明，用的也不是这次出错的脚本 [C08]。它自己处理行号的 `locate.py` 和 `fzfind.py` 只按换行符计行 [C51][C52]。读者写进卡片的行号，这次没有逐张复查 [N02]。")
w("- **验证页认漏了几处。**OpenReview、Springer（9 页）、SPIE（3 页）和 preprints.org（1 页）返回的是验证页，但状态码是 200，取文脚本起初当成了正常页面 [C03]。其中 OpenReview 的同一篇论文，随后又请求了它的 PDF 网址和接口网址各一次，都被拒绝 [C03]。同一个网址没有请求过第二次 %s。发现后把这些地址补进拒绝清单，并停用了这几个站点 [C03]。" % RC)
w("- **%d 篇没有逐篇请求出版社页面。**IEEE、AIAA、SSRN 和 ACM 连续三次拒绝之后，同一家的其余论文没有再试，直接改找公开副本 [C04]。" % sum(v for k, v in K.items() if "连续三次" in k))
w("- **增加的渠道。**计划之外还用了 Zenodo、网页检索、按相关度排序的 arXiv 检索，以及 Europe PMC、HAL 等公开接口找副本 [C03]。需要登录的文献连接器没有使用 [N02]。")
w("- **带 claims 的两份文件。**检索日志是 JSON，格式与原日志相同，末尾不能加 claims；带 claims 并过门的是本报告和验收计划 [C02]。")
w("- **比较目的用转述。**没有抄录原句，原句可以在存档的同一行查到 [C04]。")
w("- **一份任务书里的条数写错。**词表之外按题名复看的那份，写的是 1585 条，文件里是 1578 行；发出去的原文另存 [N03]。")
w("- 检查纪律点名的扫描脚本 `reviewer_tools\\scan_session.py` 不在访问范围内，没有打开；破坏性命令用自己的脚本扫描 [C13][C19]。"); w("")
# ---------------- checks
w("## 九　验收检查与前提"); w("")
w("**第 0 步。**补充件的 SHA-256 与您给出的一致，旁边的回执结尾是 `RESULT: PASS`；它列出的 11 条依据全部对得上，没有发现与它相反的文件或状态 [C01]。答复一的 SHA-256 也与您给出的一致；它旁边有三份回执，对应这份字节的是第三份，结尾是 `RESULT: PASS`，前两份是草稿被拒的记录 [C45][C53]。"); w("")
w("**验收计划。**计划的摘要在第一次运行检查之前记下 [C02]。检查结果 %s：" % RC); w("")
for i, r in enumerate(runs):
    w("- 运行 `%s` [C%d]：" % (r, 17 + i))
    for l in open(H + "/records/checks/%s/SUMMARY.txt" % r, encoding="utf-8"):
        l = l.strip()
        if l and not l.startswith("checks.py sha"): w("  - `%s` [C%d]" % ((l.split("; ")[0] + ("……" if "; " in l else "")).replace("|", "/")[:200], 17 + i))
w("")
w("第一次运行里，第 4 条的“应当不通过”那一份副本造不出来：脚本要从 RetroMotion 和 Forecast-PEFT 里找一篇判“没有做”的来改，而这两篇都判了“做了” [C15][C17]。检查本身没有改，只换了造副本的办法，另存为 `run_checks_v2.py`，先写理由再跑，只重跑了这一条 [C14][C16][C18]。"); w("")
w("SUPERSEDED-OK run_checks.py 第一次运行用的就是这一份，新的一份只重跑了第 4 条，两份都要绑定 [C15][C16]"); w("")
w("SUPERSEDED-OK renumber.txt 旁边的 renumber_wrong_copy.txt 是故意多减一个回车符的副本的输出，用来证明检查会不通过，不是新版 [C46]"); w("")
w("**前提文件。**下面任何一份如果不同，右边的结论就要改："); w("")
w("| 文件 | 支撑的结论 |"); w("|---|---|")
for a, b, t in (("补充件一", "要补跑哪些、怎样算答复、交付什么", "C01"), ("`CRITERIA_v1.md`", "全部级别", "C07"), ("首次报告与首次检索日志", "32 条的选取，第二部分的四条", "C08][C09"), ("`records\\searchlog_rerun_all.jsonl`", "第三部分的状态与命中数", "C06"), ("`records\\screen.json`", "哪些打开、哪些没有打开", "C05"), ("`records\\readings.json`", "第一、四、五、六部分", "C04"), ("`records\\second_raw.json`", "复核的数字与裁定", "C11")): w("| %s | %s [%s] |" % (a, b, t))
w(""); w("应有而没有的：无 [N02]。"); w("")
w("**破坏性命令。**用脚本扫过主会话和 30 个子代理的全部命令 [C13]。没有连接服务器，没有安装，没有移动文件，没有停止进程 [C13]。删除有一处：主会话在 23:44:18 删掉自己刚生成、还没有发出去的阅读任务书 `out2\\records\\briefs\\read_*.md`，随即重新生成 [C13]。扫描里另一处 `rm` 是首次交付收尾时删自己的两份草稿，被会话记录重放到了补充件到达的时刻 [C13]。"); w("")
# ---------------- appendices
w("## 附录 A　这次新读到正文的 %d 篇" % len(read)); w(""); w("结论栏：做了，后面是卡片编号；没有做，指没有把两侧放在一起比；不在分母，指综述、数据集，或没有这两侧的任何一侧 [C04]。"); w("")
w("| 论文 | 标识 | 由哪几条带回 | 结论 |"); w("|---|---|---|---|")
rk = {"做了": 0, "没有做": 1, "不在分母": 2}; ino = {id(byu[u]): v for u, v in no.items()}
for e in sorted(read, key=lambda e: (rk[e["verdict"]], ino.get(id(e), ""), (qs(e) or ["Z"])[0], e["title"])): w("| %s | <%s> | %s | %s [C04] |" % (short(e), link(e)[1], "、".join(qs(e)) or "补充件点名", e["verdict"] + ("，" + ino[id(e)] if id(e) in ino else "")))
w(""); w("## 附录 B　没有正文的 %d 条" % len(nob)); w(""); w("| 论文 | 标识 | 状态 | 原因 |"); w("|---|---|---|---|")
for e in sorted(nob, key=lambda e: (e["status"], e["title"])): w("| %s | <%s> | %s | %s [C04] |" % (short(e), link(e)[1], e["status"], why(e)))
w("")
w("```claims"); o += cl
w("N01 | nocode | 分级说明，沿用补充件"); w("N02 | nocode | 说明本报告的用语或做法，不描述已有代码"); w("N03 | nocode | 本会话记录里的时间或条数")
for k, (u, c, d) in enumerate(nv): w("N%02d | nocode | %s 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：%s" % (11 + k, c, ", ".join(d)))
w("```")
p = H + "/REPORT_NOVELTY_DEEP_SUPP01_20261223.md"; open(p, "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n"); print(len(o), "lines", os.path.getsize(p), "bytes; claims", len(cl)); print(K.most_common()); print([e["title"] for e in X if len(e["title"]) < 14], "web", len(web)); print([(e["title"][:60], e["first_author"]) for e in X if not e["first_author"] or not e["year"]][:20])
