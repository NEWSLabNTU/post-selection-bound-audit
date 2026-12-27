"""Bring the undelivered CL1076 draft up to date after dispatch CL1081 and the positive control. Each old text must occur once."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'template.md'; s = p.read_bytes().decode()
for old, new in (
    ('## 2. 读数基准的条文出处（你问的那一问）\n', '## 2. 读数基准的条文出处\n\n派发 CL1081 说这一问作废，你已自己读了 [K01]。我这边读到的结论相同，留在这里备查。\n'),
    ('正幅抽取那一侧有没有新的跳变，这次没有测。', '动作行那一侧的跳变有多少，见 CL1081 的回报 [K02]。'),
    ('甲还是乙，我不选。', '派发 CL1081 已定：118 上正幅 N1、N1b 的正式产出先不放行 [K01]。'),
    ('- CL1077 已按派发开始，118 上先跑 95 窗正对照，过了就开分片 [N02]。', '- CL1077：95 窗正对照 12:20:26 通过，53,723 行与 12-11 的行全部逐位相同 [K03]；两张卡随即各开第一片 [K04]。'),
    ('CL1077 正在逐片核这一点。', 'CL1077 逐片核这一点，在跑。'),
):
    assert s.count(old) == 1, (s.count(old), old); s = s.replace(old, new)
p.write_bytes(s.encode()); print('edited', len(s))
