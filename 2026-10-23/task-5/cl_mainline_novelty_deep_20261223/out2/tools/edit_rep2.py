import os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p = H + "/tools/build_report.py"; s = open(p, encoding="utf-8").read()
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
r('放在一起比较，并且问到不改输入行不行 [C04]。"', '放在一起比较 [C04]。"')
r('没有拿到正文 %d 条（含点名的三条）[C04]。" % (len(read), len(nob)))', '没有拿到正文 %d 条（含点名的三条）[C04]。要打开的 %d 条里，有 3 条是同一篇的另一个链接或评审页，并进了那一篇 [C04]。" % (len(read), len(nob), cnt["打开正文"]))')
r('short = lambda e: "%s（%s，%s）" % (e["title"].replace("ﬁ", "fi").replace("|", "/"), e["first_author"], e["year"])', 'short = lambda e: "%s（%s，%s）" % (re.sub(r"\\s+", " ", e["title"].replace("ﬁ", "fi").replace("|", "/")).strip(), e["first_author"] or "作者未列出", str(e["year"] or "年份未列出")[:10])')
open(p, "w", encoding="utf-8", newline="\n").write(s)
