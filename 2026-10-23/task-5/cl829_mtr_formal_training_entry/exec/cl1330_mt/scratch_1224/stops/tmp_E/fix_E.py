from pathlib import Path
p = Path(__file__).with_name('make_E.py')
t = p.read_text('utf-8')
pairs = [("要在 fit29 那几区逐条看', REAL, ties=True", "要在 fit29 那几区逐条看', '真账本预跑和造数整遍里，这一段都从头走到尾，没有出过错，所以这一行的重抛还没有真的发生过', ties=True"),
         ("'这一颗的主结果 / 只这一项分析 / 这一颗的交接', '没封存', '依赖（F_product 没写成时靠 finish 补写）'", "'这一颗的主结果 / 只这一项分析 / 这一颗的交接', '已封存', '依赖（F_product 没写成时靠 finish 补写）'"),
         ("note='按构造不会停：seed41 只在 unfinished 不为空时叫", "note='若缺的正是 F_product，那时它没封存。按构造不会停：seed41 只在 unfinished 不为空时叫")]
for a, b in pairs:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, encoding='utf-8')
