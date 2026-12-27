"""template.md, after the first trial build: conclusion 3 and the last lines of section 5 say what the tables show and carry the right tags; the limit of this table (S0 rows only) is named for the gate V sheet."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'template.md'; a = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
for x, y in (
    ('，差比同一台机器两遍之间略大 [C23][C24][C25]。四种配对、三颗里，最大的一处是 5.49e-5 m [C26]。', '，只是超过 1e-5 m 的窗多一些：每颗 161 到 200 窗，同一台两遍之间是 102 到 115 窗 [C20][C21][C22][C23][C24][C25]。四种配对、三颗里，最大的一处是 5.49e-5 m [C26]。'),
    ('3. **大差没有集中在碰上限的窗里。** 三份表里，碰上限的窗超过 1e-3 m 的都是 0 [C30][C37][C38]。\n', '3. **碰不碰上限，两类窗的最大差都只有几个 1e-5 m** [C60][C61][C62][C63][C64]。照 CL1179 写的读法，这不像是取的邻居不同 [C02]。\n'),
    ('判据由你写单子给负责人签 [C03]。\n', '判据由你写单子给负责人签 [C03]。**写单子时请注意：这份表只有 S0 行。** 闸 V 管全部动作，删除和替换的行重复一遍差多大，这里没有量 [N01]。\n'),
    ('两类的最大差却差不多 [C30]。为什么，我没有查 [N01]。', '两类的最大差却差不多 [C60][C61][C62][C63][C64]。比例为什么更高，我没有查 [N01]。'),
    ('能说的是：取的邻居要是不同，碰上限的窗会差到 1e-4 m 以上，这里没有出现 [C02][C30]。', '能说的是：取错邻居时，碰上限的窗会差 1e-4 m 以上，多数超过 1e-3 m [C02]；这里没有一窗到 1e-4 m [C60][C61][C62][C63][C64]，碰上限的窗超过 1e-3 m 的都是 0 [C30][C37][C38]。'),
):
    assert a.count(x) == 1, x; a = a.replace(x, y)
p.write_bytes(a.encode('utf-8')); print('done')
