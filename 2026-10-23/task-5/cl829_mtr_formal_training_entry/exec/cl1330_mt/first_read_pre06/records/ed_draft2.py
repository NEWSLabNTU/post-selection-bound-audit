"""Second edit of the draft (never digested) and of the builder: 55 stays, 56 is made from it. One place each, or it stops."""
from pathlib import Path
X = Path(__file__).resolve().parents[1]


def edit(text, pairs):
    for a, b in pairs:
        assert text.count(a) == 1, (text.count(a), a)
        text = text.replace(a, b)
    return text


b = edit((X / 'make_delivery55.py').read_text('utf-8'), [
    ('"""Puts the numbers', '"""Supersedes make_delivery55.py (kept): it builds only from a reading whose last line is NOT AS ASKED 0, fills the error of S0, and knows APART.txt, the two distances of the six receipts.\nPuts the numbers'),
    ('{{VERDICT}}, {{LEADTIME}}', '{{LEADTIME}}'),
    ("Usage: make_delivery55.py <draft.md> <folder with READ.txt", "Usage: make_delivery56.py <draft.md> <folder with APART.txt READ.txt"),
    ("\n\ndef out3(v):", "\nif not re.search(r'^NOT AS ASKED 0 \\[\\]$', read, re.M):\n    sys.exit('something is not as asked: no delivery of this form')\n\n\ndef out3(v):"),
    ("t = IN.read_text('utf-8').rstrip", "S0ERR = ['不植入的一份约 %s 毫米，植入的一份约 %s 毫米' % tuple(one(parts[k], r'error of S0 ([\\d.]+) mm') for k in ('blank', 'planted'))]\nWORST = [str(max(v['gain_at_choice'] for v in numbers.values()))]\nWORST = ['%.1e' % float(WORST[0])]\nt = IN.read_text('utf-8').rstrip"),
    ("('TIMES', TIMES)):\n    assert t.count('{{%s}}' % k) == 1, k", "('TIMES', TIMES), ('S0ERR', S0ERR), ('WORST', WORST)):\n    assert t.count('{{%s}}' % k) == 1, k"),
    ("C36=L(W / 'code/parent41.py', 'prelabel'),", "C36=L(W / 'code/parent41.py', 'prelabel'), C37=('sha', S / 'APART.txt'), C38=L(CORR, '新放行件下三份免标签回执里'),"),
])
b = b.replace("WORST = [str(max(v['gain_at_choice'] for v in numbers.values()))]\nWORST = ['%.1e' % float(WORST[0])]\n", "WORST = ['%.1e' % max(v['gain_at_choice'] for v in numbers.values())]\n")
with open(X / 'make_delivery56.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(b)
d = (X / 'draft_pre06.md').read_text('utf-8')
with open(X / 'records/draft_pre06_before_ed2.md', 'x', encoding='utf-8', newline='\n') as f:
    f.write(d)
d = edit(d, [
    ('{{VERDICT}}', '''- **植入的认得出，不植入的认不出。** 植入的一份，W4、W2 的带都在零以上；不植入的一份，两条带都含零 [C30][C31]。
- **两份里 `F_gain`、`F_pick` 都写成了，都是第一次就成。** `F_gain` 在 S 选中处与逐窗 W1 最多差 {{WORST}} 毫米，限是 1e-7 [C32]。
- **从头到尾没有停过，也没有补写过。** 用的是钉住的那 81 个程序和真账本的 5,858 窗，每份走完免标签三颗和 06 一颗 [C32]。
- 说明第二节列的三种要停下的情形，一种都没有出现。能不能起 06，由主线总表（二）判，再等首读批示。'''),
    ('S0 离真值平均约 {{S0ERR}} 毫米', 'S0 离真值平均，{{S0ERR}} [C32]'),
    ('- **这一步不能省**', '- 只放 A 时 W2 在零以下，是说这种信号换对象去追，不如一次前向修正。\n- **这一步不能省**'),
])
(X / 'draft_pre06.md').write_text(d, 'utf-8', newline='\n')
print('done')
