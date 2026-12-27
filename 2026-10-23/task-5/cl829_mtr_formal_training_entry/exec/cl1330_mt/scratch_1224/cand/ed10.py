from pathlib import Path
N = Path(__file__).resolve().parent
def edit(name, pairs):
    p = N / name; t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:60])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
edit('sec2_r2.md', [('这等于同一套规则在真文件上走通过。', '它把标注读完了的话，就等于同一套规则在真文件上走通过。'), ('，由数据引起的，再起还是拒；', '。由数据引起的，再起还是拒；')])
edit('parts_1225.md', [('把真账本链到演练目录下、配上自造的标签文件，', '演练目录写成根目录，给它真账本和自造的标签文件，')])
# the final parts: the conclusion of parts_final.md in place of the open one
import re
a = dict(re.findall(r'^@@(\w+)\n(.*?)(?=^@@[A-Z0-9]+\n|\Z)', (N / 'parts_final.md').read_text('utf-8'), re.S | re.M))
print('ok', list(a))
