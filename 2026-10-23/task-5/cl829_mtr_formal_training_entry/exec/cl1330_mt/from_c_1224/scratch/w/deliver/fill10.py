"""body10.md from body9.md: wording after two repairs instead of one, and the basis of a time."""
from pathlib import Path
S = Path(__file__).parent
t = (S / 'body9.md').read_text('utf-8')
for a, b, n in (
 ("试跑用的程序比交付版早一步，差别只在", "试跑用的是改动之前的一版，和交付版的差别只在", 1),
 ("见第二节。程序比交付版早一步", "见第二节。用的是改动之前的一版", 1),
 ("我会用 60 窗自造数据再走一遍，约 10 分钟。", "我会用 60 窗自造数据再走一遍，连同新加的情形，估计 20 分钟以内；上次十二种情形用了约 11 分钟。", 1),
 ("|走过 [C17][C18][C34][C38]|\n", "|走过 [C17][C18][C34][C38]|\n", 1),
):
    assert t.count(a) == n, (t.count(a), a)
    t = t.replace(a, b)
(S / 'body10.md').write_text(t, 'utf-8', newline='\n')
r = S / 'round5.py'
r.write_text(r.read_text('utf-8').replace('body9.md', 'body10.md'), 'utf-8', newline='\n')
