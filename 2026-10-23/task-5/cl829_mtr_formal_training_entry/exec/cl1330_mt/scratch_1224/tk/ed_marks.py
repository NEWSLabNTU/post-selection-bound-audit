from pathlib import Path
d = Path('scratch_1224/cand')


def ed(name, pairs):
    p = d / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:70])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')


ed('sec_conclusion.md', [
    ("有它们没它们，其余记录逐字节相同。", "有它们没它们，其余记录逐字节相同 {{E first_read_two_kept/records/final36_tk3/with_without50.txt | checks=46 failed=0}}。"),
    ("81 个文件。", "81 个文件 {{S first_read_two_kept/PROGRAMS_MTR_WOMD_20261225_r2.json}}。")])
ed('body_two_kept.md', [
    ("没过检查的那一颗，两份只有记录头。", "没过检查的那一颗，两份只有记录头 {{S kept43.py}}。"),
    ("看 `F_gain` 的个数那一列。", "看 `F_gain` 的个数那一列 {{S SHAPES42.txt}}。"),
    ("所以都照标签保护，不出 241。", "所以都照标签保护，不出 241 {{S kept43.py}}。"),
    ("要裁一句**（第四节）。", "要裁一句**（第四节）{{L seed41.py | def weighs(arms):}}。")])
ed('sec_tests.md', [("主结果封存，标签没有再开，收尾不停、不等人|", "主结果封存，标签没有再开，收尾不停、不等人 {{E first_read_two_kept/records/final36_tk3/run41_beside_dies.txt | checks=24 failed=0}}|"),
    ("查看脚本原来会把", "这一版的查看脚本起初会把")])
ed('sec_start.md', [("|约半小时|估计，没有量过|", "|约半小时|估计，没有量过 {{N 估计}}|")])
ed('sec_changes.md', [("说的是主结果封存以前那 20 行，那 20 行一行没动。", "说的是停止清单里主结果封存以前那 20 条停止条件，那 20 条一条没动。")])
p = d / 'fill_two_kept.py'; t = p.read_text('utf-8')
a = "'|`%s`|%s|%s|%s|' % (a, b[:16] + ('…' if len(b) == 64 else ''), c, WHAT[a])"
assert t.count(a) == 1
p.write_text(t.replace(a, "'|`%s`|%s|%s {{S first_read_two_kept/code/%s}}|%s|' % (a, b[:16] + ('…' if len(b) == 64 else ''), c, a, WHAT[a])"), 'utf-8', newline='\n')
