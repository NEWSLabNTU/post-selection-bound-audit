"""fix5.py with its three misplaced rows looked for in the second half of the body. Same texts."""
import re
from pathlib import Path
s = Path('fix5.py').read_text('utf-8')
a, b = s.index("  (\"程序不管这一步"), s.index(" ],\n 'walk_body_2.md': [")
moved = s[a:b]
print('rows moved: observed', moved.count('\n'), 'expected 3')
s = s[:a] + s[b:]
s = s.replace(" 'walk_body_2.md': [\n", " 'walk_body_2.md': [\n" + moved, 1)
exec(compile(s, 'fix5', 'exec'))
