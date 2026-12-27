"""Mends six places of my own build_F.py before the last writing."""
from pathlib import Path
p = Path(__file__).with_name('build_F.py')
t = p.read_text('utf-8')
for a, b in [
    ('投影（米）最多是 30 帧残差长度之和，即 0.03 乘 30 倍的平均长（毫米），正好 0.9 倍', '所以投影（米）最多是三十帧残差长度之和的 30 倍，而这个和（米）是平均长（毫米）的 0.03 倍，合起来正好 0.9 倍'),
    ('126 千种里没有一种被拒', '十二万五千多种里没有一种被拒'),
    ("造数整遍里每 32 窗有一窗没有标注，照样过。", "造数里有一窗没有标注（makeup41.py:11），照样过。"),
    ('缺 F_statistics 或 C 的两份时，合并步也会再拒，见 X 的各条', '缺 F_statistics、投影、12b、终点或 C 的两份时，合并的验收还会再拒（F-59 到 F-63），那里没有 accept。连 F_product 都没有时 records_open 只给 finish/end'),
    ('见 F 里第 149/269 行那一条', '见 F-57'),
    ('造数整遍（25 窗、60 窗）逐位相同；5858 窗上还没有结果。', '造数整遍（25 窗）合并验收过了，也就是逐位相同；5858 窗上还没有结果。'),
]:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
