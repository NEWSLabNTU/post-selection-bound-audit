import base64
import sys
from pathlib import Path
p = Path(sys.argv[1])
t = p.read_text('utf-8')
for mark, f in (('@F1@', 'donor_try45.py'), ('@F2@', 'with_without45.py')):
    assert t.count(mark) == 1
    b = base64.b64encode((p.parents[1] / 'rehearsal' / f).read_bytes()).decode()
    t = t.replace(mark, '\n'.join(b[i:i + 100] for i in range(0, len(b), 100)))
p.write_text(t, 'utf-8', newline='\n')
