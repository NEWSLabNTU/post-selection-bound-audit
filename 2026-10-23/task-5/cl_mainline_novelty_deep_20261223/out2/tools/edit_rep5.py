import os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p = H + "/tools/build_report.py"; s = open(p, encoding="utf-8").read()
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
r("读到正文的都由子代理读方法、实验和结果表，记下看过的表和行号", "读到正文的由子代理读方法、实验和结果表，记下看过的表和行号；RetroMotion 由主会话读")
r('"IEEE（10.23919 开头的）"', '"IEEE（10.23919 开头）"'); r('+ " 连续三次拒绝，没有再逐篇请求"', '+ "，连续三次拒绝，没有再逐篇请求"')
open(p, "w", encoding="utf-8", newline="\n").write(s)
