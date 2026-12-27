"""watch_r5_body.md out of watch_r4_body.md: what the look now prints after the fourth review. Every old text exactly once."""
from pathlib import Path
C = Path(__file__).resolve().parents[1] / 'cand'
t = (C / 'watch_r4_body.md').read_text('utf-8')
for old, new in (
    ('后面写着 `but it was sealed` 的，是封存过，在先前那一段的文件夹里', '后面写着 `but it was sealed once` 的，是封存过，到这一颗的别的文件夹里找，备用盘也看'),
    ('整段重算以后与先前的不同（`came out otherwise`）', '整段重算以后与先前的不同（`came out otherwise`；同一份又坏了的，只写现在两段的文件不一样）'),
    ('都带着 `TELL THE OWNER, no reason to stop`。', '都带着 `TELL THE OWNER, no reason to stop`；只有一种例外：`F_decision` 封存过又没了，而这一颗还没有交接，写的是 `a closing would wait for his word`，补交接时要负责人说一句。'),
    ('写着 `counts` 时，那一句说的是回 `accept` 会放行哪一份 F：`sealed first` 是先封存的，`given again` 是重算的；都不带 C', '写着 `counts` 时，那一句说的是回 `accept` 会放行哪一份 F：`sealed first` 是先封存的，`given again` 是重算的；都不带 C。**到底是哪一段，看查看脚本印的 `accept hands over what lies in:`，报的时候把文件夹名一起报**：整段重算过两次时，`given again` 一句话分不出是哪一次 {{L watch/look41.py | accept hands over what lies in}}'),
):
    assert t.count(old) == 1, (t.count(old), old)
    t = t.replace(old, new)
(C / 'watch_r5_body.md').write_text(t, 'utf-8', newline='\n')
print('changed 4')
