"""Seventh edit of my own scoring drafts (not delivered): step wording, the two job digests the release of seed 08 must hold, final folder."""
from pathlib import Path
H = Path(__file__).resolve().parent


def edit(name, pairs):
    p = H / name
    s = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:60])
        s = s.replace(a, b)
    p.write_bytes(s.encode('utf-8'))


edit('DRAFT_WALK.md', [
    ('还有三行没演练过 [N05]：', '还有三步没演练过 [N05]：'),
    ('- 第 11 行（全量正式账）：靠第 5 行的全量演练补上 [N02]。', '- 第 11 步（全量正式账）：靠第 5 步的全量演练补上 [N02]。'),
    ('- 第 9 行（对账）：', '- 第 9 步（对账）：'),
    ('- 第 7 行（打开真实标签文件）：', '- 第 7 步（打开真实标签文件）：'),
])
edit('DRAFT_APPLY.md', [
    ('**本件不请求现在开标签。**', '**本件不请求现在开标签。**\n5. **08 的放行件请先备着。** 生产程序只认写明下面两份作业摘要的放行件。08 的无标签核对全过才用得上；有一条不过就不起，报负责人裁 [N02]。\n   - 正式账 `prod_formal_s08.json`：`2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f` [C65]\n   - 证书账 `prod_certificate_s08.json`：`511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c` [C66]'),
])
edit('build_scoring.py', [
    ("    c.sha('C62', ", "    c.sha('C65', X / 's08_seed/jobs/prod_formal_s08.json')\n    c.sha('C66', X / 's08_seed/jobs/prod_certificate_s08.json')\n    c.sha('C62', "),
    ("    c.write(HERE / (", "    c.write((Path(sys.argv[2]) if len(sys.argv) > 2 else HERE) / ("),
])
