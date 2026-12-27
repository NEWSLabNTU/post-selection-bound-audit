"""Q/body41.md = body10.md with the paragraph on the fifth round. Usage: round5.py <text file>"""
import sys
from pathlib import Path
S = Path(__file__).parent
t = (S / 'body10.md').read_text('utf-8')
assert t.count('{{ROUND5}}\n') == 1
t = t.replace('{{ROUND5}}\n', Path(sys.argv[1]).read_text('utf-8'))
(Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent') / 'body41.md').write_text(t, 'utf-8', newline='\n')
print(len(t))
