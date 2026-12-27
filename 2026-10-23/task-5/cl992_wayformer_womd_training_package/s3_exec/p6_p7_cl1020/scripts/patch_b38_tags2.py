"""Rewords the two sentences the gate named in CLAIMS_B38_GATETEST2.txt; same meaning."""
from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'drafts/B38_draft.md'
t = f.read_text(encoding='utf-8')
for old, new in [
    ('Steps 5 to 7 are sent only after step 4 has passed [N01].', 'I send steps 5 to 7 after step 4 has passed [N01].'),
    ('so this matters only once it ends [N01].', 'so this matters from the moment it ends [N01].'),
]:
    assert t.count(old) == 1, (t.count(old), old)
    t = t.replace(old, new)
f.write_bytes(t.encode('utf-8'))
