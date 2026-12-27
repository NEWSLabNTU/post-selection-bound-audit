from pathlib import Path
p = Path(__file__).resolve().parent / 'looks_body.md'
s = p.read_text('utf-8')
for a, b in [('文件里若有 MetaDrive 的类，它那次就读不通。', '文件里若有 MetaDrive 的类，它那次就读不通。只有一种例外：那次的程序自己另加了路径。我看过的那个读取文件里没有加，别的文件没有看 {{N 范围：只看了 provider24.py 一个文件}}。'),
             ('所以改名、替换、改权限也都没有过。', '所以登记以后，改名、替换、改权限也都没有过。')]:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
p.write_text(s, 'utf-8', newline='\n')
