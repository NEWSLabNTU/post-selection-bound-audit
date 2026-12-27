from pathlib import Path
def edit(name, pairs):
    p = Path(name); s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:80]); s = s.replace(a, b)
    p.write_bytes(s.encode('utf-8'))
edit('heldout_prep/DRAFT_WALK_HELDOUT_r2.md', [('|每套账 3.4 加 3.3 分钟 [C33][C74]|', '|每种装批（三颗）3.4 加 3.3 分钟 [C33][C74]|'), ('全部补算每套账 6.8 分钟，两种装批 13.5 分钟 [C34]', 'N6 那一项以外的补算，每种装批（三颗）6.8 分钟，两种共 13.5 分钟 [C34]')])
edit('total_1225/make_fill.py', [("N6_ZERO='%s 个不出手的窗次全部相同' % z[0]", "N6_ZERO='%s 个“N6 不出手、又有合法替换”的窗次全部相同' % z[0]"), ("N6_WRONG='%s' % w[0]", "N6_WRONG='同样这 %s' % w[0]")])
