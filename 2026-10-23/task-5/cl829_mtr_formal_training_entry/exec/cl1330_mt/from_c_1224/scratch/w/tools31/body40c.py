"""Further changes of body40.py: the size check, and what the tests found."""
from pathlib import Path
p = Path(__file__).with_name('body40.py')
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
sub("assert '39' not in", """a, b = t.index('- `finish()` 没有按 5,858 窗的规模跑过'), t.index('- 每颗的验收里，有几样只靠文件头认种子')
t = t[:a] + '- 5,858 窗的那次检查，拟合部分用编的数代替，菜单也比真实的小；菜单与真实一样大的只试了 300 窗。真实读取的总时长和内存没有测。\\n' + t[b:]
sub('（沿用）耗时和内存：', '|真实规模下不误拒，补算也走得通|三颗各 5,858 窗：投影先报错，再用第二遍 F 补算出来；每颗的验收和合并后的验收都收 [C90][C91]。另有一颗 300 窗，菜单与真实的一样大，也收 [C92]|\\n\\n（沿用）耗时和内存：')
sub('这是本机的数，241 上没有测。', '这是本机的数，241 上没有测。{{BIG}}')
assert '39' not in""")
p.write_text(t, 'utf-8', newline='\n')
c = p.with_name('claims40.py')
t = c.read_text('utf-8')
sub("'C89\\tline\\tF:records/r10/acted06_N6.txt\\tchecks=']", "'C89\\tline\\tF:records/r10/acted06_N6.txt\\tchecks=',\n        'C90\\tline\\tF:records/r10/big06.txt\\tchecks=', 'C91\\tline\\tF:records/r10/big_extra.txt\\tCOMPLETE', 'C92\\tline\\tF:records/r10/big_menus.txt\\tchecks=']")
c.write_text(t, 'utf-8', newline='\n')
