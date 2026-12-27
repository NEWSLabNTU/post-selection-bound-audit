from pathlib import Path
d = Path(__file__).resolve().parents[1] / 'report/DRAFT_r1.md'
t = d.read_text(encoding='utf-8')
a = '这是从代码看出来的 [C90]；替身上量过，一个动作留下的数从 2,097,152 个减到 16,384 个 [C91]。'
assert t.count(a) == 1
t = t.replace(a, '这是从代码看出来的 [C90]，没有在 118 上直接量过。用一个 128×64×256 的假张量试过：原写法留着整批，复制一行再存就只留一行 [C91]。')
a = '08 的查因程序已改成只留那一行，结果逐动作全等 [C91]'
assert t.count(a) == 1
t = t.replace(a, '08 的查因程序已改成只留那一行，在替身模型上和原程序逐动作全等 [C91]')
d.write_bytes(t.encode())
