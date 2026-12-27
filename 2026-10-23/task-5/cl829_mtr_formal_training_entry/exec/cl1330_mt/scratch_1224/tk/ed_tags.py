from pathlib import Path
D = Path(__file__).resolve().parents[1] / 'cand/r6'


def edit(name, *pairs):
    t = (D / name).read_text('utf-8')
    for old, new in pairs:
        assert t.count(old) == 1, (name, t.count(old), old[:70])
        t = t.replace(old, new)
    (D / name).write_text(t, 'utf-8', newline='\n')


edit('body.md', ('双精度，逐窗按菜单顺序接着放|', '双精度，逐窗按菜单顺序接着放 {{S SHAPES42.txt}}|'), ('从 0 数，没有赢过基线记 −1|', '从 0 数，没有赢过基线记 −1 {{S SHAPES42.txt}}|'),
     ('所以都照标签保护，不出 241。\n', '所以都照标签保护，不出 241 {{S kept43.py}}。\n'), ('保护级别与标签相同，不出 241。”\n', '保护级别与标签相同，不出 241。” {{N 建议的措辞}}\n'))
edit('sec_changes.md', ('程序才会再试一次。\n', '程序才会再试一次 {{S staged_r11.py}}。\n'))
edit('sec_tests.md', ('我没有加。\n', '我没有加 {{S check_records42.py}}。\n'), ('全部增量逐个另算过的，是造数。\n', '全部增量逐个另算过的，是造数 {{S check_records42.py}}。\n'), ('13:24 那一版也这样。\n', '13:24 那一版也这样 {{S seed41.py}}。\n'),
     ('那时不碰标签。', '那时不碰标签 {{S first_read_two_kept/records/PROGRAMS_OLD_NEW_20261225_r3.txt}}。'))
edit('sec_candidate.md', ('没有交付过，不要用。', '没有交付过，不要用 {{N 文件名}}。'))
