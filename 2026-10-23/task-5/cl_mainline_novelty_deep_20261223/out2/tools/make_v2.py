# -*- coding: utf-8 -*-
"""build_report.py -> build_report_v2.py: the changes that ruling 01 allows, nothing else. The old generator stays."""
import os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); s = open(H + "/tools/build_report.py", encoding="utf-8").read(); p = H + "/tools/build_report_v2.py"
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
# 1 line numbers: old number as before, then converted by the rule (records/renumber.json); no search
r('''    claim(t, 'line | %s%s | %d | contains "%s"' % (T5, e["file"].replace("/", "\\\\"), ln[0], ln[1]));''', '''    q = REN[t]; assert (q["old"], q["value"]) == ln and q["ok"] and q["file"].endswith(e["file"].replace("/", "\\\\")), (t, ln, q)
    claim(t, 'line | %s%s | %d | contains "%s"' % (T5, e["file"].replace("/", "\\\\"), q["new"], ln[1]));''')
r('''cc = 20; nv = []''', '''cc = 20; nv = []; REN = {q["claim"]: q for q in J("records/renumber.json")["rows"]}''')
# 2 kind of the N notes
r('''w("N%02d | nonvalue | %s | %s 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过" % (11 + k, ", ".join(d), c))''', '''w("N%02d | nocode | %s 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：%s" % (11 + k, c, ", ".join(d)))''')
# 3 quoted check lines: cut at the first semicolon, so that the tag stands in the same sentence
r('''(l.replace("|", "/")[:200], 17 + i)''', '''((l.split("; ")[0] + ("……" if "; " in l else "")).replace("|", "/")[:200], 17 + i)''')
# 4 section 8
a = s.index('w("- **越界一次。**'); b = s.index("\n", a)
s = s[:a] + '''w("- **看过门的脚本。**补充件要求过门，但没有把门的工具写进范围。为弄清过门规则，主会话看了 `T5\\\\cl958_reviewer_tools_v6\\\\r3` 里的脚本，没有改动 [C12]。答复一说明这是范围的缺口，并补上了访问范围 [C45]。")
w("- **过门被拒两次，后来重过。**第一次缺一行新旧脚本的说明 [C49]。第二次有五条按行号绑定的声明对不上，另有 23 条 N 标记的种类名不对、一行缺标记 [C50]。我停下来问，答复一同意改好重过 [C45]。改了什么：")
w("  - 五条声明只改行号，由规则换算，没有用搜索：C26 从 743 到 739，C27 从 667 到 660，C31 从 2256 到 2251，C34 从 662 到 654，C38 从 1019 到 1016 [C46]。其余按行号绑定的声明用同一规则复查，行号不变 [C46]。被引的存档字节不变 [C46]。")
w("  - 23 条 N 标记的种类名改成 `nocode`；引用检查输出的两行在第一个分号处截断，让标记落在同一句 [C50]。")
w("  - 本节、第九部分和声明清单为此加了几行。卡片、级别、数字和结论没有改，逐行对照存在 `out2\\\\records\\\\changes_regate.txt` [N02]。")
w("- **卡片里的“行 N”是哪种数法。**按换行符计行，与门相同，也就是 `sed`、`grep` 显示的行号 [C47]。有六张卡片的存档含单独的回车符，把它也算作换行的程序会多数出几行 [C46][C47]：`w0115`（S-B06）、`w0490`（S-B07）、`w1757`（S-B09）、`w2424`（S-B11）、`w1250`（S-B14）、`w2397`（S-C01）。这六张里落在回车符之后的 16 段行号，我逐段看过两种数法下的首尾内容，都与按换行符计行的一致 [C47]。读到正文的 276 篇里，含单独回车符的共 46 篇，名单在 `out2\\\\records\\\\cr_archives.txt` [C48]。")
w("- **首次报告的行号。**首次报告没有按行号绑定的声明，用的也不是这次出错的脚本 [C08]。它自己处理行号的 `locate.py` 和 `fzfind.py` 只按换行符计行 [C51][C52]。读者写进卡片的行号，这次没有逐张复查 [N02]。")''' + s[b:]
# 5 section 9
r('''没有发现与它相反的文件或状态 [C01]。"); w("")''', '''没有发现与它相反的文件或状态 [C01]。答复一的 SHA-256 也与您给出的一致；它旁边有三份回执，对应这份字节的是第三份，结尾是 `RESULT: PASS`，前两份是草稿被拒的记录 [C45][C53]。"); w("")''')
r('''claim("C19", ''', '''RUL = "T5\\\\cl_mainline_novelty_gate_20261223\\\\"
claim("C45", "sha | " + RUL + "RULING01_NOVELTY_SUPP01_REGATE_20261224.md | 4c3832638208a8584e12fc70150eb81183b2831a325645e10d9c1f9992446e40")
csha("C46", "records/renumber.txt"); csha("C47", "records/card_line_basis.txt"); csha("C48", "records/cr_archives.txt"); csha("C49", "records/gate_report_1.txt"); csha("C50", "records/gate_report_2.txt")
for t, f in (("C51", "locate.py"), ("C52", "fzfind.py")): claim(t, "sha | T5\\\\cl_mainline_novelty_deep_20261223\\\\out\\\\tools\\\\%s | %s" % (f, sha(H + "/../out/tools/" + f)))
claim("C53", 'line | ' + RUL + 'CLAIMS_RULING01_NOVELTY_SUPP01_REGATE_20261224_3.txt | 16 | contains "RESULT: PASS"')
claim("C19", ''')
open(p, "w", encoding="utf-8", newline="\n").write(s); print("written", p)
