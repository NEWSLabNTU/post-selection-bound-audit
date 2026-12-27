"""The part of ed9.py that had not run: its first two edits stand, the sentence on the labels is in parts_1225.md."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'ed9.py'
t = p.read_text('utf-8')
a = t.index("edit(N / 'sec2_r2.md'"); b = t.index("edit(N / 'body_1225.md'")
t = (t[:a] + t[b:]).replace("edit(N / 'body_1225.md'", "edit(N / 'parts_1225.md'").replace("'../", "'../")
t = t.replace("N = Path(__file__).resolve().parent", "N = Path(r'%s')" % p.parent)
t = t.replace("edit(S / 'short47.py', [", "edit(N / 'parts_1225.md', [('正式入口认造数模式，给它真账本和自造的标签文件，就能从头走到合并验收。', '正式入口认造数模式，把真账本链到演练目录下、配上自造的标签文件，就能从头走到合并验收。')])\nedit(S / 'short47.py', [")
exec(compile(t, 'ed9b', 'exec'))
