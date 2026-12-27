from pathlib import Path
S = Path(__file__).parent
t = (S / 'body11.md').read_text('utf-8')
for a, b in ((" [C46][C47][C48][C66][C70]。盘真的没了那一种没有走|", " [C46][C47][C48][C66][C70][C91]|"),
             ("再给一次|走过", "再给一次；盘上那份就没有了|走过"),
             ("第二次重算死在半路 [C65]", "第二次重算死在半路（这一种的文件是照样子摆出来的，没有真跑） [C65]")):
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
(S / 'body11.md').write_text(t, 'utf-8', newline='\n')
c = (S / 'claims.py').read_text('utf-8')
if 'C91' not in c:
    c = c.replace("rows['C63'] =", "rows['C91'] = fin('state25_lost', 'failed=0')\nrows['C63'] =", 1)
    (S / 'claims.py').write_text(c, 'utf-8', newline='\n')
