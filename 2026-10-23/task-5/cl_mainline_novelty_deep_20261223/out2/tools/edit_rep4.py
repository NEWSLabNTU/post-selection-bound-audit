import os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p = H + "/tools/build_report.py"; s = open(p, encoding="utf-8").read()
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
r("另有 %d 篇题目或摘要涉及两侧之一、也读不到正文的，列在第六部分 [C04]。", "主会话按题名和摘要又挑出 %d 篇比较接近、也读不到正文的，一起列在第六部分 [C04]。")
r("## 六　题目或摘要涉及两侧之一、但读不到正文的", "## 六　题目比较接近、但读不到正文的")
r("对它们没有任何判断 [C04]。", "对它们没有任何判断 [C04]。这是主会话按题名和摘要挑的，附录 B 里还有别的题名带“修正”“选择”一类字样 [C04]。")
open(p, "w", encoding="utf-8", newline="\n").write(s)
