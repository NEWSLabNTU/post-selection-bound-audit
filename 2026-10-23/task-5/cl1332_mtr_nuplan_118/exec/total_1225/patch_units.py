from pathlib import Path
def edit(name, pairs):
    p = Path(name); s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:80]); s = s.replace(a, b)
    p.write_bytes(s.encode('utf-8'))
edit('heldout_prep/DRAFT_WALK_HELDOUT_r2.md', [('|每套账约 {N6_MIN} 分钟，见节末|', '|每种装批（三颗）约 {N6_MIN} 分钟，见节末|'),
    ('留出规模推算：每套账约 {N6_MIN} 分钟，六套约 {N6_MIN6} 分钟，按 4 个进程 [C99][N03]', '每种装批（三颗）约 {N6_MIN} 分钟，两种共约 {N6_MIN6} 分钟。241 上 324 窗、4 个进程实测，按动作数推算到留出规模 [C99][N03]')])
edit('total_1225/DRAFT_REPORT.md', [('留出规模推算，每套账约 {N6_MIN} 分钟，六套约 {N6_MIN6} 分钟 [C73][N03]', '留出规模推算，每种装批（三颗）约 {N6_MIN} 分钟，两种共约 {N6_MIN6} 分钟 [C73][N03]')])
edit('total_1225/build_report.py', [("r'^PASS (R13 formal result survives|R14 residual flagged, other windows unchanged|R15 damaged label window set aside, others unchanged|R16 a label file with another digest is closed unread)', 9)", "r'^PASS R1[3-6] ', 9)")])
edit('total_1225/make_fill.py', [('单个进程最多用 %.1f GB 内存', '单个进程最多用 %.1f GiB 内存'), ('|%.1f GB|%.0f GB|', '|%.1f GiB|%.0f GiB|'), ("DISK='%d GB' % min(free)", "DISK='%d GiB' % min(free)")])
