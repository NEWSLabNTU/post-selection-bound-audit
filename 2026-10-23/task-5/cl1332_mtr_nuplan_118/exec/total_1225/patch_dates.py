from pathlib import Path
def edit(name, pairs):
    p = Path(name); s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:80]); s = s.replace(a, b)
    assert '今天' not in s, name
    p.write_bytes(s.encode('utf-8'))
D = '12 月 25 日'
edit('heldout_prep/DRAFT_WALK_HELDOUT_r2.md', [('[C61]，今天在开发集上', '[C61]，这次在开发集上'), ('键比较器，今天写好', '键比较器，' + D + '写好'), ('118 今天的速度', '118 在 ' + D + '的速度') if False else ('按 118 今天的速度推算', '按 118 在 ' + D + '的读速推算'),
    ('06、07 今天都数过', '06、07 都数过'), ('第 2 版今天在开发集', '第 2 版这次在开发集'), ('08 今天补上了', '08 在 ' + D + '补上了'), ('统筹已批，正在做，只碰开发集', '统筹已批，已做，只碰开发集'),
    ('|按 118 今天的读速推算 [C47]|', '|按 118 在 ' + D + '的读速推算 [C47]|'), ('供体重选和严格数值界另加|', '供体重选、严格数值界和 N6 那一项另加|')])
edit('total_1225/DRAFT_REPORT.md', [('[C08]。今天把', '[C08]。这次把')])
edit('total_1225/DRAFT_WALK_r2.md', [('今天都在 241 上', '现在都在 241 上')])
print('ok')
