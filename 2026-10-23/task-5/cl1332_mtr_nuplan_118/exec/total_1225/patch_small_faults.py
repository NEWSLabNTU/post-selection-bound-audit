from pathlib import Path
def edit(name, pairs):
    p = Path(name); s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:80]); s = s.replace(a, b)
    p.write_bytes(s.encode('utf-8'))
edit('build_scoring_r2.py', [("c.out('C19', F6,", "c.out('C19', REC / 'small_s06_b.log',"), ("c.out('C22', F6,", "c.out('C22', REC / 'small_s06_b.log',"),
    ("    c.out('C44', F6, r'^PASS R01 a1')\n", "    c.out('C44', F6, r'^PASS R01 a1')\n    c.out('C54', F7, r'^PASS R01 a1')\n")])
edit('DRAFT_WALK_r2.md', [('全量演练过；注错演练过，正式结果保住 [C19]', '全量演练过 [C36][C37]；注错只在小规模、用 06 的包演练过，正式结果保住 [C19]'), ('|只记失败|同上|注错演练过 [C19]|', '|只记失败|同上|全量演练过 [C36][C37]；注错同上 [C19]|'),
    ('|不停，解释前处理|注错演练过 [C22]|', '|不停，解释前处理|注错只在小规模演练过 [C22]|'), ('**全量两颗都过** [C44]', '**全量两颗都过** [C44][C54]')])
