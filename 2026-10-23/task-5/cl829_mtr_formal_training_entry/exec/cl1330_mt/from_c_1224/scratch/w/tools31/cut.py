from pathlib import Path
p = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/tools31/fix38d.py')
t = p.read_text('utf-8')
a, b, c = t.index("sub('made38.py'"), t.index("for name in ('run_joint38.py'"), t.index("sub('drive38.py'")
(p.parent / 'fix38e.py').write_text(t[:a] + t[c:], 'utf-8')
