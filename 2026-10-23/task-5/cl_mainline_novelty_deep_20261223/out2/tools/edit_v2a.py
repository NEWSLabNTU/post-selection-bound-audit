# -*- coding: utf-8 -*-
import os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p = H + "/tools/build_report_v2.py"; s = open(p, encoding="utf-8").read(); a = "本节、第九部分和声明清单为此加了几行。"
assert s.count(a) == 1; s = s.replace(a, a + "命令扫描重做了一次，C13 的摘要随之更新 [C13]。"); open(p, "w", encoding="utf-8", newline="\n").write(s)
