"""Fix the three drafts after re-reading them, and bring the seed-08 lines up to date."""
def edit(p, pairs):
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, s.count(a), a)
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)


edit('DRAFT_WALK.md', [
    ('26 种错误绑定都被拒 [C09]', '38 种错误绑定都被拒 [C29]'),
    ('首次', '首次') if False else ('这个', '这个') if False else ('结果见申请第四节。', '结果是 0，见申请第四节。'),
])
edit('DRAFT_APPLY.md', [
    ('- 08 的检查点还没到。118 上最新的一份是第 39 轮 [N05]。',
     '- 08 的检查点 15:54 到了，842 个张量和训练侧摘要全部相同 [C27]。无标签核对 16:07 已起跑 [C28]。两份正式账还等 08 的放行件 [N02]。'),
    ('|“正向并列须为零”（CL176）|本次打分没有这一条 [N05]；后面算可加性时有。NDPNet 今天就停在这一条 [C18]|{TIES_ROW}|',
     '|“正向并列须为零”（CL176）|本次打分没有这一条 [N05]；后面算可加性时有。NDPNet 今天就停在这一条 [C18]|{TIES_ROW}|'),
])
s = open('build_scoring.py', encoding='utf-8').read()
for a, b in (
    ("    for cid, kind, path, *rest in RES['CLAIMS_APPLY']:",
     "    c.out('C27', R / 's08_ckpt_local_01.txt', r'^TENSORS .\"state\": 842, \"checked\": 842, \"wrong\": 0, \"missing\": 0')\n"
     "    c.out('C28', R / 's08_checks_start_01.txt', r'^2026-12-25T16:07:24\\+08:00 start gpu0_formal_off_s08 try 1$')\n"
     "    for cid, kind, path, *rest in RES['CLAIMS_APPLY']:"),
    ("    c.line('C28', T5 / 'cl1329_keyan11/REPORT_T1_FAULT_CL176_20261225.md', '规则**：某窗的交换增益矩阵里')\n    return c\n\n\ndef evidence",
     "    c.line('C28', T5 / 'cl1329_keyan11/REPORT_T1_FAULT_CL176_20261225.md', '规则**：某窗的交换增益矩阵里')\n    c.out('C29', REH, r'^PASS R03 refused before the label file: ', RES['REFUSALS'])\n    return c\n\n\ndef evidence"),
):
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open('build_scoring.py', 'w', encoding='utf-8', newline='\n').write(s)
print('patched')
