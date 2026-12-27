from pathlib import Path
N = Path(__file__).resolve().parent
S = N.parents[1] / 'first_read_s_donor/records/stops47'
def edit(p, pairs):
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (p.name, t.count(a), a[:60])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
edit(N / 'parts_1225.md', [('除标注那一类以外，都在真账本上看过、走过，或者读代码可知不会先在那里停。', '这 23 行里，除标注那一类以外，都在真账本上看过、走过，或者读代码可知不会先在那里停。')])
edit(N / 'sec2_r2.md', [('只有末位差，实际不会触发。', '只有末位差，实际不会触发；真账本配造数真值合并过 9 次，也没停 {{S first_read_s_donor/records/stops47/y05_1.txt}}。'),
                        ('读通', '读通') if False else ('这几类里**惟一没法先看内容的**', '这几类里**惟一没法先看内容的**，见下面第 1 条建议')])
edit(N / 'body_1225.md', [])
t = (N / 'sec2_r2.md').read_text('utf-8') + (N / 'body_1225.md').read_text('utf-8')
for name in ('sec2_r2.md', 'body_1225.md'):
    p = N / name; u = p.read_text('utf-8'); a = '又派四路没有参与的子代理对着代码重看一遍，再改了附表 20 来处和本节几句说重了的话'
    if a in u:
        p.write_text(u.replace(a, '又先后派六个没有参与的子代理对着代码重看，再改了附表 30 来处和本节几句说重了的话'), 'utf-8', newline='\n'); print('said in', name)
edit(S / 'short47.py', [("('D-19 D-20 D-21', '出手窗份额的标志、个数、加减关系要吻合', '自设', '壬', '没封存；不依赖', L, '构。造')", "('D-19 D-20 D-21', '出手窗份额的标志、个数、加减关系要吻合', '自设', '壬', '没封存；不依赖', L, '构。真、造')")])
print('ok')
