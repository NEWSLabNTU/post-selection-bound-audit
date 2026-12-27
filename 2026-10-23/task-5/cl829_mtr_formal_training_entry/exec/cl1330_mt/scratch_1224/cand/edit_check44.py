"""Makes candidate/check44.py out of check43.py: the name of the new fill tool, and a head that says truly what is only assumed."""
from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/candidate')
s = (R / 'check43.py').read_text('utf-8')
i, j = s.index('"""Reads only.'), s.index('import copy')
s = s[:i] + '''"""Reads only. The real release41.check() is run on the candidate with its last four fields filled by fill_ruling44.py from a made-up ruling, on a
stand-in of the server. Read here byte for byte: the 80 programs, the page, the signature, the lock, the made-up ruling. Only assumed: the digests of the 52
files listed; that files and folders are there, are no links and have the right owner and rights; host, user, interpreter, versions; that the code folder on
241 holds the 80 files and nothing else; that the run folder was never used. 'Now' is one hour after the start of the period, not the clock. Then the same
with the candidate as it is and with single changes, which must be refused."""
''' + s[j:]
assert s.count('fill_ruling43.py') == 2, s.count('fill_ruling43.py')
s = s.replace('fill_ruling43.py', 'fill_ruling44.py')
with open(R / 'check44.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(s)
