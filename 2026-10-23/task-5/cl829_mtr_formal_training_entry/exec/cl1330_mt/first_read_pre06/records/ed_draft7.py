"""After the gate's refusal of 11:03 (records/GATE_DELIVERY_PRE06_1.txt): draft r5 -> r6, builder 61 -> 62. The gate opens no file whose name holds 'truth', and it is right to; so C10 now names the line of the record that
holds the digest of that program, taken before the first trial. Three lines get the tag they lacked. No number and no sentence is changed but for the line that names the refused copy."""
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


edit('draft_pre06_r5.md', 'draft_pre06_r6.md', [
    ('`F_pick` 记第 12a 项每次抽数里收益最大的是哪个替换。', '`F_pick` 记第 12a 项每次抽数里收益最大的是哪个替换 [N04]。'),
    ('和程序自己记下的第 12a 项核对。', '和程序自己记下的第 12a 项核对 [C32]。'),
    ('下面的带都是造数，不是标签读数。', '下面的带都是造数，不是标签读数。同一个文件夹里不带 r2 的那一份没有过闸，也没有发出过，以这一份为准。'),
])
edit('make_delivery61.py', 'make_delivery62.py', [
    ('"""Supersedes make_delivery60.py', '"""Supersedes make_delivery61.py (kept): the tags the gate asked for, and C10 by the record of the digest.\nSupersedes make_delivery60.py'),
    ('Usage: make_delivery61.py', 'Usage: make_delivery62.py'),
    ("'验收（这两样缺了或坏了，才另出一行）'", "'验收（这两样缺了或坏了，才另出一行）[C32]'"),
    ("C10=('sha', X / 'rehearsal/truths53.py')", "C10=L(X / 'records/PLAN_DIGEST_r2_231601.txt', 'truths53.py')"),
    ("N02=('nocode', '估计')", "N02=('nocode', '估计'), N04=('nocode', '用词说明')"),
])
