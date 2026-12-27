"""make_rehearsal_03.py from make_rehearsal_02.py: with twelve shards the lists s07 and s08 are both the two start windows, so exchanging their names spoiled nothing (rehearsal 02). Now s20 and s21, which keep their own lists, with an assertion that the digests differ. Nothing else.
Also the two sentences of template.md about the entry on the card and the order on 243."""
from pathlib import Path
H = Path(__file__).resolve().parent; a = (H / 'make_rehearsal_02.py').read_text(encoding='utf-8')
for x, y in (("x = '  lists/s07.txt'; assert S['arm'].count(x) == 1;", "x = '  lists/s20.txt'; assert S['arm'].count(x) == 1 and h(new['lists/s20.txt']) != h(new['lists/s21.txt']);"), ("replace(x, '  lists/s08.txt')", "replace(x, '  lists/s21.txt')"), ('Usage: make_rehearsal_02.py', 'Usage: make_rehearsal_03.py')):
    assert a.count(x) == 1, x; a = a.replace(x, y)
(H / 'make_rehearsal_03.py').open('xb').write(a.encode())
p = H.parent / 'template.md'; a = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
for x, y in (('同样的入口、权重在 118 的卡上跑过 [C42]。', '上一版入口 r4 带同一权重在 118 的卡上跑过 5,858 窗的 S0 [C42]；r5 多存第 31 到 60 帧，其余字节和 r4 相同，这在 243 那份包里核过 [C44]。'),
             ('243 先做 08 的零幅 N1，07 留给 118 [N02]。你不同意就照原次序。', '243 先做 08 的零幅 N1，07 留给 118 [N02]。你同意，我就把换过次序的配置放进 06 零幅 N2 那份包里，一起请你按摘要批；不同意就照原次序 [N01]。')):
    assert a.count(x) == 1, x; a = a.replace(x, y)
p.write_bytes(a.encode('utf-8')); print('done')
