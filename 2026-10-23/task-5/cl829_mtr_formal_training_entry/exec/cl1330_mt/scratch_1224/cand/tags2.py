"""The marks tags.py had not reached when it stopped at its third line (the first two are in)."""
from pathlib import Path
h = Path(__file__).resolve().parent
src = (h / 'tags.py').read_text('utf-8')
space = {'__file__': str(h / 'tags.py')}
exec(src[src.index('E = ['):src.index('for f, a, b in E:')], space)
for f, a, b in space['E'][3:]:
    p = h / f
    s = p.read_text('utf-8')
    if s.count(a) != 1 and '主表可能没有写出来' in a:
        a, b = '主表可能没有写出来，马上报。只放行过', '主表可能没有写出来，马上报 {{L joint41.py | return 0 if p.returncode in (0, 2, 3) else 1}}。只放行过'
    assert s.count(a) == 1, (f, a, s.count(a))
    p.write_text(s.replace(a, b), 'utf-8', newline='\n')
print('marks', len(space['E'][3:]))
