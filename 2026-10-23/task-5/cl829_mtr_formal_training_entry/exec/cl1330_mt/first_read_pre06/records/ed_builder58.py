"""58 = 57 (kept) with one row more, C42; and the two places still written by hand go into the draft."""
from pathlib import Path
X = Path(__file__).resolve().parents[1]
b = (X / 'make_delivery57.py').read_text('utf-8')
for a, z in [('"""Supersedes make_delivery56.py (kept):', '"""Supersedes make_delivery57.py (kept): the row C42.\nSupersedes make_delivery56.py (kept):'), ('Usage: make_delivery57.py', 'Usage: make_delivery58.py'),
             ("C40=L(CORR,", "C42=L(W / 'DELIVERY_JOINT_AND_TWO_RETAINED_MTR_WOMD_20261225.md', '真账本，13:24 那一版程序，三颗一起跑，不限速'), C40=L(CORR,")]:
    assert b.count(a) == 1, a
    b = b.replace(a, z)
with open(X / 'make_delivery58.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(b)
p = X / 'draft_pre06_r2.md'
d = p.read_text('utf-8')
for a, z in [
    ('{{SLOW}}', '- 免标签那一遍比 12-25 白天慢：那次同样三颗约 4 小时 [C42]。今晚同一块盘上别的任务也一直在读。\n- 两份读的是同一批文件，第二份大多从内存里取到，所以盘的负担和正式只走三颗差不多（推断）[N02]。'),
    ('{{LEADTIME}}', '- **时间**：从批示到 06 起跑，约 4.5 到 7 小时 [N02]。其中填放行件和摆放约半小时，没有量过；其余是免标签那一遍，看盘忙不忙，量到过 4 小时 [C42] 和今晚的 6.4 小时 [C32]。'),
]:
    assert d.count(a) == 1, a
    d = d.replace(a, z)
p.write_text(d, 'utf-8', newline='\n')
print('ok')
