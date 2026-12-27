import os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p = H + "/tools/build_report.py"; s = open(p, encoding="utf-8").read()
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
r('''w("有一处仍不清楚：%d 条没有拿到正文，其中 17 篇的题目或摘要涉及两侧之一，列在第六部分 [C04]。" % len(nob)); w("")''',
'''w("仍不清楚的 [C04]："); w("")
w("- 题目与（a）最接近的，还是首次报告里的那篇邻居选择（Peisen Yang，doi:10.5281/zenodo.23266553）[C04][C08]。这次 Q20 又带回了它；页面仍写着文件封存到 2027 年 10 月 9 日，读不到正文，不定级 [C04]。")
w("- 另有 %d 篇题目或摘要涉及两侧之一、也读不到正文的，列在第六部分 [C04]。没有正文的一共 %d 条 [C04]。" % (len(UNREAD) - 1, len(nob))); w("")''')
r('''byu = {u: e for e in X''', '''UNREAD = "W2048 W0464 W0323 W0552 W0648 W0667 W0652 W0701 W0784 W0313 W0468 W0259 W0647 W0503 W1940 W0315 W0793 W1993".split()
byu = {u: e for e in X''')
r('''for u in "W0464 W0323 W0552 W0648 W0667 W0652 W0701 W0784 W0313 W0468 W0259 W0647 W0503 W1940 W0315 W0793 W1993".split():''', '''for u in UNREAD:''')
r('''w("没有正文的论文，都按题名在 arXiv 找过公开副本；其中 19 篇题目最接近的，另做了网页检索 [C03]。")''', '''w("检索带回的 %d 条里，%d 条按题名在 arXiv 找过公开副本，其余 %d 条的题名太短或不是论文题名，没有找；题目最接近的 19 篇另做了网页检索 [C03]。" % (sum(K.values()), len(ASK), sum(K.values()) - len(ASK)))''')
r('''K = collections.Counter(why(e) for e in nob if e["uids"] != ["named"])''', '''K = collections.Counter(why(e) for e in nob if e["uids"] != ["named"]); asked = set(J("records/arxiv_by_title.json")["asked"]); ASK = [e for e in nob if set(e["uids"]) & asked]''')
r('''return PUB.get(m.group(1), m.group(1)) + "连续三次拒绝后没有再逐篇请求"''', '''return PUB.get(m.group(1), m.group(1)) + " 连续三次拒绝，没有再逐篇请求"''')
r('"IEEE（10.23919）"', '"IEEE（10.23919 开头的）"')
r('''if "连续三次" in k''', '''if "连续三次" in k''')
r('先用词表分出领域内外，词表之外又由子代理按题名复看一遍；领域内的由六个子代理逐篇看题名和摘要', '先用词表分出领域内外；词表之外的，由一个子代理按题名复看；领域内的，由五个子代理逐篇看题名和摘要')
r('（S-C04 只有一个）', '（S-C04 只有首读；S-B04 的首读由主会话做）')
r('只沾一侧的每七篇抽一篇共 30 篇', '只沾一侧或不进分母的每七篇抽一篇共 30 篇')
r('只沾一侧的 30 篇里，没有一篇因此改判', '抽出来的这 30 篇里，有 1 篇复核意见不同，主会话维持首读')
r('其余只沾一侧、判“没有做”的论文', '其余只沾一侧、判“没有做”或不进分母的论文')
open(p, "w", encoding="utf-8", newline="\n").write(s)
