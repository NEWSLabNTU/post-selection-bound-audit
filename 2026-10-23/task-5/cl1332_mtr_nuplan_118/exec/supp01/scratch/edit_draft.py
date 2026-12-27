from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'report/DRAFT_r1.md'
s = p.read_text(encoding='utf-8')
for a, b in (('换成双精度后，同样这些动作的最大差从', '换成双精度后，受检动作的最大差从'),
             ('其余从同一批里按固定间隔取 [C20]。', '其余从同一批里按固定间隔取 [C20]。差在 0.1 到 1 mm 之间的动作（07 有 11,193 个，06 有 7,953 个 [C22]）不在这次的范围里，只有选作陪测的那些查过。')):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
p.write_bytes(s.encode())
