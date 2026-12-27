from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'template.md'; a = p.read_bytes().decode().replace('\r\n', '\n')
for x, y in (('同样的入口、权重在 118 的卡上跑过 [C42]。', '上一版入口 r4 带同一权重在 118 的卡上跑过 5,858 窗的 S0 [C42]；r5 多存第 31 到 60 帧，其余字节和 r4 相同，这在 243 那份包里核过 [C44]。'), ('243 先做 08 的零幅 N1，07 留给 118 [N02]。你不同意就照原次序。', '243 先做 08 的零幅 N1，07 留给 118 [N02]。你同意，我就把换过次序的配置放进 06 零幅 N2 那份包里，一起请你按摘要批；不同意就照原次序 [N01]。')): assert a.count(x) == 1, x; a = a.replace(x, y)
p.write_bytes(a.encode())
