from pathlib import Path
def edit(name, pairs):
    p = Path(name); s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:80]); s = s.replace(a, b)
    p.write_bytes(s.encode('utf-8'))
edit('total_1225/DRAFT_REPORT.md', [('今天跑的整程', '这次跑的整程')])
edit('total_1225/make_fill.py', [('放行件写于 21:40；正式账 21:50:56 起跑 [C67]，01:20:54 跑完', '放行件写于 12 月 25 日 21:40；正式账当晚 21:50:56 起跑 [C67]，26 日 01:20:54 跑完')])
