"""Edit 14: the release test for the second version: a real release names the converted scenes at the places and digests of the Wayformer first read, and
nothing else; the two fixed values cannot be anything else. The ledger test is as it was, but for the fixed rule in no check."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]
p = R / 'records/A_store_release/test_release.py'
t = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
a, b = t.index("check('real mode, everything else right'"), t.index("r.POSIX = False\ncheck('real mode on Windows'")
t = t[:a] + '''check('real mode, everything as it will be', ask(real), 'accepted')
check('and only that kind is attached', list(r.ATTACHED), ['womd-converted'])
for name, change, expected in (
        ('another kind', dict(kind='womd'), 'label_source_not_attached'), ('no root', dict(converted_root=None), 'null'), ('another root', dict(converted_root=str(T / 'elsewhere')), 'labels'),
        *(('another place of ' + k, {k: dict(first[k], path=str(T / 'elsewhere' / k))}, 'labels') for k in r.FIRST_READ), *(('another digest of ' + k, {k: dict(first[k], sha256=other)}, 'labels') for k in r.FIRST_READ),
        *(('no digest of ' + k, {k: dict(path=first[k]['path'])}, 'pair_keys') for k in r.FIRST_READ), ('one more', dict(seeds={}), 'labels')):
    check('real, labels: ' + name, ask(dict(real, labels=dict(first, **change))), expected)
''' + t[b:]
for x, y in (
        ("counts=r.COUNTS, labels=dict(kind='womd'),", "counts=r.COUNTS, labels=first,"),
        ("exe = dict(base['interpreter'])\n", "exe = dict(base['interpreter'])\nr.PLACES = {k: str(T / 'places' / k) for k in r.PLACES}                      # '/home/...' is no absolute path on the PC\n"
         "first = dict(kind='womd-converted', converted_root=r.PLACES['converted_root'], **{k: dict(path=r.PLACES[k], sha256=v) for k, v in r.FIRST_READ.items()})\n"),
        ("only the label source is missing\n", "with the label source of the first read\n"),
        ("else {('one key more', ('labels',))}", "else set()"),
        ("('science/cv_rule', 'latest_consecutive_pair', 'accepted'), ('science/annotation_absent', 'none', 'science')", "('science/cv_rule', 'last_two_valid', 'science'), ('science/annotation_absent', 'none', 'science')"),
        ("('science/annotation_absent', 'no_label_rows', 'accepted')", "('science/annotation_absent', 'empty_set', 'science')")):
    assert t.count(x) == 1, (t.count(x), x)
    t = t.replace(x, y)
p.write_text(t, 'utf-8', newline='\n')
print('done')
