"""Edit 10: the readers' tests of the label source and of the label-free pass, for the names and fixed values of the second version."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]
for name, pairs in {
 'rehearsal/labels_try42.py': [("Usage: test_labels41.py <new folder>", "Usage: labels_try42.py <new folder>. PC only: the native files stand there."), ("sys.path.insert(0, str(HERE / 'code'))", "sys.path.insert(0, str(HERE.parent / 'code'))"),
                               ("inputs, {}, counts, 'last_two_valid')", "inputs, {}, counts, 'latest_consecutive_pair')")],
 'rehearsal/free41.py': [("annotation_absent='empty_set'", "annotation_absent='no_label_rows'")]}.items():
    p = R / name
    t = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:80])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
print('done')
