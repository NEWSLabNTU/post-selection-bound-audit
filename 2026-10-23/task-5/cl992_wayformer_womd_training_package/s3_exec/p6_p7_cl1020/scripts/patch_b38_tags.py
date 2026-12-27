"""Tags for the five sentences the gate named in CLAIMS_B38_GATETEST1.txt; no other change."""
from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'drafts/B38_draft.md'
t = f.read_text(encoding='utf-8')
for old, new in [
    ('only while the waiter is not reading it (section 2).', 'only while the waiter is not reading it [C29] (section 2).'),
    ('the file is renamed only while a segment runs or the waiter sleeps.', 'the file is renamed only while a segment runs or the waiter sleeps [C05].'),
    ('step 2 may start only if that says RESULT: PASS.', 'step 2 may start only if that says RESULT: PASS [C49].'),
    ('are sent only after step 4 has passed.', 'are sent only after step 4 has passed [N01].'),
    ('so this matters only once it ends.', 'so this matters only once it ends [N01].'),
]:
    assert t.count(old) == 1, (t.count(old), old)
    t = t.replace(old, new)
f.write_bytes(t.encode('utf-8'))
