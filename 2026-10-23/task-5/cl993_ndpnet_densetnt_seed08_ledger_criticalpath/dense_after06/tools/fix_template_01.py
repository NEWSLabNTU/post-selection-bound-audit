"""template_06.md: addendum 03 joins the table (T' and S' take the winners of the other two seeds from their own original ledgers)."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'template_06.md'; a = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
for x, y in (('| N2 的保留比和 S | 原账本的最优替换在扰动后账本里的收益 [C28]；跨种子迁移比 [C29] | 全部动作，三颗都要 |\n', '| N2 的保留比和 S | 原账本的最优替换在扰动后账本里的收益 [C28]；跨种子迁移比 [C29] | 全部动作，三颗都要 |\n| N2 的 T′、S′（补充说明 03） | 另外两颗在各自原账本里的赢家 [C36] | 全部替换，三颗都要 |\n'),
             ('保留比和 S 的“原账本”也要换成同一份。', '保留比、S、T′、S′ 的“原账本”也要换成同一份，而且三颗要一起换。')):
    assert a.count(x) == 1, x; a = a.replace(x, y)
p.write_bytes(a.encode('utf-8')); print('done')
