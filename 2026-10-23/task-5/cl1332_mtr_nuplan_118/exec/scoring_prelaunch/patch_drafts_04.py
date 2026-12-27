"""Fourth edit of my own scoring drafts (not delivered): the second cause test, the read-out order, and the claims that belong to the new cells."""
from pathlib import Path
H = Path(__file__).resolve().parent


def edit(name, pairs):
    p = H / name
    s = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:60])
        s = s.replace(a, b)
    p.write_bytes(s.encode('utf-8'))


edit('DRAFT_APPLY.md', [
    ('|打乱次序超线的查因（双精度）|{CAUSE06}|{CAUSE07}|\n', '|打乱次序超线的查因一：换双精度|{CAUSE06}|{CAUSE07}|\n|打乱次序超线的查因二：最近邻并列|{NEAR06}|{NEAR07}|\n'),
])
edit('DRAFT_WALK.md', [
    ('|32 窗演练过，38 种错误绑定都被拒 [C29]|', '|32 窗演练过，38 种错误绑定都被拒 [C29]。**真实的 B10 回执现在不是“通过”，走到这里就会被拒** [C32]|'),
])
edit('build_scoring.py', [
    ("    left = [w for w in ('{B10', '{RANK', '{CAUSE', '{TIES', '{IDX') if w in text]\n", "    left = re.findall(r'\\{[A-Z][A-Z0-9_]*\\}', text)\n"),
    ("import json\nimport sys\n", "import json\nimport re\nimport sys\n"),
    ("    c.out('C12', HERE / 'test_units_s07.txt', RES['UNIT_REGEX'])\n", "    c.out('C12', HERE / 'test_units_s07_bound.txt', RES['UNIT_REGEX'])\n"),
    ("    c.out('C05', HERE / 'test_units_s07.txt', RES['UNIT_REGEX'])\n", "    c.out('C05', HERE / 'test_units_s07_bound.txt', RES['UNIT_REGEX'])\n"),
    ("    c.out('C29', REH, r'^PASS R03 refused before the label file: ', RES['REFUSALS'])\n    return c\n\n\ndef evidence", "    c.out('C29', REH, r'^PASS R03 refused before the label file: ', RES['REFUSALS'])\n    for cid, kind, path, *rest in RES['CLAIMS_WALK']:\n        getattr(c, {'output': 'out', 'line': 'line', 'sha': 'sha'}[kind])(cid, T5 / path, *rest)\n    return c\n\n\ndef evidence"),
    ("        text = text.replace('{%s}' % k, v)\n", "        text = text.replace('{%s}' % k, v) if isinstance(v, str) else text\n"),
])
