import base64
import sys
from pathlib import Path
p = Path(sys.argv[1])
t = p.read_text('utf-8')
assert t.count('@F1@') == 1
b = base64.b64encode((p.parents[1] / 'rehearsal/with_without46.py').read_bytes()).decode()
p.write_text(t.replace('@F1@', '\n'.join(b[i:i + 100] for i in range(0, len(b), 100))), 'utf-8', newline='\n')
