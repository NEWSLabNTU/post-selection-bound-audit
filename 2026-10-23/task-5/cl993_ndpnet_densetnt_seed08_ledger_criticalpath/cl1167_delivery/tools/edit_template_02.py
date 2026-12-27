from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'template.md'; t = p.read_text(encoding='utf-8')
for a, b in (('替身测试第一轮有两项不过，一项是我测试文件夹的名字撞了匹配式，一项是结束标记在电脑上与文件夹同名；改后整套重测 [C22]。', '替身测试前几轮有三项不过，都先看了不符再改：一项是我测试文件夹的名字撞了匹配式，一项是结束标记在电脑上与文件夹同名，一项是测试等早了。最后一轮整套重跑，全过 [C22]。'),):
    assert t.count(a) == 1; t = t.replace(a, b)
p.write_bytes(t.encode())
