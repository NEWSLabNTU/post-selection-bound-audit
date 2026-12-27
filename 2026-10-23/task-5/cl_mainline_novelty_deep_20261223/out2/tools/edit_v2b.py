# -*- coding: utf-8 -*-
import os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p = H + "/tools/build_report_v2.py"; s = open(p, encoding="utf-8").read()
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
r("过门被拒两次，后来重过。", "过门被拒三次。")
r("我停下来问，答复一同意改好重过 [C45]。改了什么：", "我停下来问，答复一同意改好重过 [C45]。第三次缺一行说明：绑定的 `renumber.txt` 旁边有一份故意弄错的副本的输出，被当成了新版 [C54]。改了什么：")
r('csha("C50", "records/gate_report_2.txt")', 'csha("C50", "records/gate_report_2.txt"); csha("C54", "records/gate_report_3.txt")')
r('''两份都要绑定 [C15][C16]"); w("")''', '''两份都要绑定 [C15][C16]"); w("")
w("SUPERSEDED-OK renumber.txt 旁边的 renumber_wrong_copy.txt 是故意多减一个回车符的副本的输出，用来证明检查会不通过，不是新版 [C46]"); w("")''')
open(p, "w", encoding="utf-8", newline="\n").write(s)
