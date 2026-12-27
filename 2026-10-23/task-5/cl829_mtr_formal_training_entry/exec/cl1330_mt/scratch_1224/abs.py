import re, sys
from pathlib import Path
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
for p in (W/'run41/v2/varied_ppp/parts.json', W/'run41/v2/varied_prp/parts.json', W/'run41/gen60/generated.json', W/'tq/parts_wrapped.json'):
    t = p.read_text('utf-8') if p.exists() else ''
    x = re.findall(r'"((?:[A-Za-z]:|/)[^"]{5,200})"', t)
    print(p.name, p.parent.name, len(t), 'absolute paths', len(x), sorted({q[:95] for q in x})[:4], t[:200] if len(t) < 400 else '')
for f in ('varied_ppp','varied_prp','varied_rrr'):
    n = 0
    for p in (W/'run41/v2'/f).rglob('*'):
        if p.is_file() and p.suffix in ('.json', '.jsonl', '.txt', '.md') and p.name != 'parts.json':
            if b'424216203035' in p.read_bytes(): n += 1; e = p
    print(f, 'other text files naming my C: folder', n, e if n else '')
