"""template.md: the 118 statement points at its own rows (C16); the first checked shard of zero N1 on 243 joins section 7 (C44, C45)."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'template.md'; a = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
for x, y in (
    ('和 118 上的情形一样 [C13]。', '和 118 上的情形一样 [C16]。'),
    ('## 7. 还没有的\n\n', '## 7. 正在做的和还没有的\n\n- 243 的 06 零幅 N1 第一片已做完并核过：62,434 行，超过 1e-4 m 的是 0，首选全同，60 帧里最大差 4.57e-5 m [C44][C45]。\n'),
):
    assert a.count(x) == 1, x; a = a.replace(x, y)
p.write_bytes(a.encode('utf-8')); print('done')
