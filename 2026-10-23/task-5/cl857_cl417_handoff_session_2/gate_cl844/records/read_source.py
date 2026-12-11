"""Print numbered, explicitly named local sources; append a reading inventory."""
from pathlib import Path
import sys, hashlib, json
ROOT = Path(r'D:\Codex\2026-10-23\task-5')
out = Path(__file__).parent
for arg in sys.argv[1:]:
    parts = arg.split('::')
    p = ROOT / parts[0]
    raw = p.read_bytes()
    lines = raw.decode('utf-8-sig').splitlines()
    start, end = (1, len(lines)) if len(parts) == 1 else map(int, parts[1].split('-'))
    print(f'FILE {p.relative_to(ROOT)} SHA {hashlib.sha256(raw).hexdigest()} LINES {len(lines)} READ {start}-{end}')
    for i in range(start - 1, min(end, len(lines))):
        print(f'{i+1}: {lines[i]}')
    with (out / 'reading_inventory.jsonl').open('a', encoding='utf-8') as f:
        f.write(json.dumps(dict(path=str(p.relative_to(ROOT)), sha=hashlib.sha256(raw).hexdigest(), total=len(lines), start=start, end=min(end,len(lines))), ensure_ascii=False)+'\n')
