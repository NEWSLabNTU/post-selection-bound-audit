from pathlib import Path
S = Path(__file__).parent
p = S / 'body2.md'
t = p.read_text('utf-8')
for a, b in (
 ("- **硬盘读取没有量。** 整套规模的自造账本是在内存里现做的，没有从硬盘读。一颗要读的约 {{READ}} GB，这一段的时间要另加。\n",
  "- **硬盘读取的时间没有量。** 整套规模的自造账本是在内存里现做的，没有从硬盘读。按程序打开的次数和正式账本的大小算，一颗的免标签那一遍要读约 285 GB，正式读取约 170 GB，三颗合计约 1,365 GB [C55]。这一段时间要另加，241 那块盘多快我没有量过。\n"),
 ("要不要现在就派，请您定。", "搬不搬、什么时候搬，请您定；搬完以前首读起不来。"),
):
    assert t.count(a) == 1, a[:40]
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
c = S / 'claims.py'
t = c.read_text('utf-8')
a = "rows['C39'] ="
assert t.count(a) == 1
t = t.replace(a, "rows['C55'] = ('line', 'Q:records/passes41.txt', \"seed_20261008 times each window is opened {'C': 1.0, 'F': 2.0, 'O': 1.0, 'O_CERT': 1.0} | real ledgers GB 170\")\n" + a)
c.write_text(t, 'utf-8', newline='\n')
