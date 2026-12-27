"""draft_pre06_r3.md -> draft_pre06_r4.md: what of the time my own brake can explain. make_delivery59.py -> make_delivery60.py: the rows C55, C56. Olds kept."""
from pathlib import Path

X = Path(__file__).resolve().parents[1]


def edit(old, new, pairs):
    t = (X / old).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a[:80])
        t = t.replace(a, b)
    with open(X / new, 'x', encoding='utf-8', newline='\n') as f:
        f.write(t)
    print(new, len(t.split('\n')), 'lines')


edit('draft_pre06_r3.md', 'draft_pre06_r4.md', [
    ('今晚每份读 182 GB，平均每秒 12.6 MB，低于我设的每进程 40 MB 的上限。看过两次盘：7:12 忙 93% [C49]，9:41 忙 22% [C50]。慢在哪里，没有逐段查。',
     '今晚每份读 182 GB，平均每秒 12.6 MB。\n- **大部分不是限速造成的。** 我给每个进程设了每秒 40 MB 的上限，单按它算至少要 76 分钟，这一颗用了 241 分钟 [C55]。正式读取不设限速 [C56]。看过两次盘：7:12 忙 93% [C49]，9:41 忙 22% [C50]。慢在哪里，没有逐段查。'),
])
edit('make_delivery59.py', 'make_delivery60.py', [
    ('"""Supersedes make_delivery58.py', '"""Supersedes make_delivery59.py (kept): the rows C55, C56, for what the brake can explain.\nSupersedes make_delivery58.py'),
    ('Usage: make_delivery59.py', 'Usage: make_delivery60.py'),
    ("    C53=('sha', S /", "    C55=('sha', X / 'records/PACE60_1.txt'), C56=L(W / 'WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md', '环境里没有 `FIRST_READ_PACE` 这个名字'),\n    C53=('sha', S /"),
])
