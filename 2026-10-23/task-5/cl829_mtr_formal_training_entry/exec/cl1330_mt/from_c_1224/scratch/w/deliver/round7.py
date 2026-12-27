"""Q/body41.md = body11.md with the paragraph on the last look. Usage: round7.py <text file>"""
import sys
from pathlib import Path
S = Path(__file__).parent
t = (S / 'body11.md').read_text('utf-8')
assert t.count('{{LAST}}\n') == 1
t = t.replace('{{LAST}}\n', Path(sys.argv[1]).read_text('utf-8'))
(Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent') / 'body41.md').write_text(t, 'utf-8', newline='\n')
print(len(t))
