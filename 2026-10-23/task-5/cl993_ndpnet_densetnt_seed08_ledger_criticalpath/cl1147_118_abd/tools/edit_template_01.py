"""template.md of the CL1147 delivery: two wordings, before the first gate run."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'template.md'; s = p.read_bytes().decode('utf-8')
for a, b in (('A 开头的 2 个窗就是验这个；不过，A、B 都不再跑。', 'A 开头的 2 个窗就是验这个；这一步没过的话，A 和 B 一遍也不跑。'),
             ('是 torch_geometric 自己写的临时文件。我没有删。之后临时目录都改到写入目录里，后两次完整的试跑没有再发生。', '是 torch_geometric 自己写的临时文件。我没有删。那次还读了 `/home/thsxw/.cache/matplotlib` 里的字体清单，也在访问块之外。之后临时目录都改到写入目录里，再没有发生。')):
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode('utf-8')); print('ok')
