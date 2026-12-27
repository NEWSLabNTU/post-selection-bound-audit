"""copy_verified.py: a receipt's own .part left by a break is written again instead of refused. Data .part files are handled as before."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'code_cl1156/copy_verified.py'; s = p.read_text(encoding='utf-8'); a = "    with open(part, 'x') as f:\n        f.write(json.dumps(doc, indent=1))"
assert s.count(a) == 1; p.write_bytes(s.replace(a, a.replace("'x'", "'w'")).encode()); print('edited 1')
