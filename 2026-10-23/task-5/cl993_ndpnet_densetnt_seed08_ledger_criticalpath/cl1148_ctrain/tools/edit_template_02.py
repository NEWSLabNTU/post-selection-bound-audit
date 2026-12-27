from pathlib import Path
H = Path(__file__).resolve().parents[1]
for n, a, b in (('make_delivery.py', "     'P01 | plan | CL1148.G-1:G-6', 'N01", "     'N01"), ('template.md', '替身测试重跑 [N01]。\n', '替身测试重跑 [N01]。\n4. 交付件第一次过门被拒一次，原因是一个标签的种类不对，数值都对上；去掉标签后重过，被拒的回执留着 [N01]。\n')):
    p = H / n; s = p.read_text(encoding='utf-8'); assert s.count(a) == 1, n; p.write_bytes(s.replace(a, b).encode())
print('edited 2')
