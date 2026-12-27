"""In my copy: the line about the histories carries whole numbers only, as run41.py:230 asks of every administrative file."""
from pathlib import Path

P = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/final_read/labels')
for name in ('patch01.py', 'new/code/seed41.py'):
    p = P / name
    s = p.read_bytes().decode('utf-8')
    old, new = "state='labels scanned', **self.source.fit)", "state='labels scanned', **dict(self.source.fit, largest=int(np.ceil(1e9 * self.source.fit['largest'])), unit='nm'))"
    assert s.count(old) == 1, name
    p.write_bytes(s.replace(old, new).encode('utf-8'))
