"""Corrections of the text after the first reviewer of version 40."""
from pathlib import Path
p = Path(__file__).with_name('body40.py')
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
sub("第 12b 项（F、C 两侧）、投影里的供体、邻车和原始编号几张表，以及 2,000 次均值的行次序。", "第 12b 项（F、C 两侧）、投影里的供体、邻车和原始编号几张表、命中的个数、“换了”和“没换”怎么分，以及 2,000 次均值的行次序。")
a, b = t.index("             '- 出手标志里，S 和 N6 逐窗"), t.index("assert '39' not in")
t = t[:a] + """             '- 出手标志里，只有 S 逐窗对得上：它有已存的选择。其余各臂，“说没出手、收益却不为零”会被查出。反过来把弃权记成出手，单看记录分不开，因为真的出手也可能收益恰好为零。这时验收照收，但会写明这一臂有几个这样的窗。自造数据里这个数是 0，读后不是 0 就要看一眼。\\n') + t[b:]
""" + t[b:]
p.write_text(t, 'utf-8', newline='\n')
