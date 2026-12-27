"""One line of the memory index: the state of the run before 06."""
from pathlib import Path

p = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/MEMORY.md')
t = p.read_text('utf-8')
a = 'CURRENT 12-26 01:25, read the LAST block'
b = 'run before 06 (two made-up truths, folder first_read_pre06) STARTED 00:07 on 241 (cl1346_pre06_b01, self-running); next the model response table'
assert t.count(a) == t.count(b) == 1
t = t.replace(a, 'CURRENT 12-26 11:05, read the LAST block').replace(b, 'run before 06 ENDED 10:48 on 241, all as asked (never run it again), total delivery being gated in first_read_pre06; next the first-read ruling, then the model response table')
p.write_text(t, 'utf-8', newline='\n')
print('done')
