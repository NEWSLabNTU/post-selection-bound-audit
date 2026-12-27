"""Edit 9: leftovers of the fixed values in the tests."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]
for name, pairs in {
 'rehearsal/direct41.py': [("    assert rule == 'latest_consecutive_pair'\n    if False:\n        k = [j for j in range(21) if seen[j]]\n        pair = k[-2:] if len(k) > 1 else None\n    else:\n"
   "        k = [j for j in range(1, 21) if seen[j] and seen[j - 1]]\n        pair = [k[-1] - 1, k[-1]] if k else None\n",
   "    assert rule == 'latest_consecutive_pair'\n    k = [j for j in range(1, 21) if seen[j] and seen[j - 1]]\n    pair = [k[-1] - 1, k[-1]] if k else None\n")],
 'records/split21.py': [("cv_rule='last_two_valid', annotation_absent='empty_set'", "cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'")],
 'records/stand_in17.py': [("NS(doc=dict(science=dict(annotation_absent='empty_set')))", "NS(doc=dict(science=dict(annotation_absent='no_label_rows')))"),
                           ("cv_rule='latest_consecutive_pair', annotation_absent='empty_set'", "cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'")]}.items():
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:80])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
print('done')
