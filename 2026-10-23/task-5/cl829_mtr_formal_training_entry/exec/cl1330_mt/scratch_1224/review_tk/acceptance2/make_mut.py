"""Copies of code and rehearsal with one condition of the two records taken out, for kept_try50.py. Nothing is run here."""
import shutil
import sys
from pathlib import Path

N = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept')
OUT = Path(sys.argv[1])
OUT.mkdir()
F = 'check_records42.py'
CASES = dict(
    asis=(F, '', ''),
    shape=(F, "    if x.shape != (len(f), 20) or not np.isin(d, (0, 20)).all():", "    if not np.isin(d, (0, 20)).all():"),
    gain_replaceable=(F, "h['counts'] != dict(replaceable=int((size > 0).sum()), replacements=int(size.sum())):", "h['counts']['replacements'] != int(size.sum()):"),
    empty_pool=(F, "    if h['counts'] != dict(replaceable=int((size > 0).sum()), empty_pool=len(f) - drawn) or", "    if h['counts']['replaceable'] != int((size > 0).sum()) or"),
    windows=(F, "h['item_12a'] != dict(windows=drawn, same_mean=drawn):", "h['item_12a']['same_mean'] != drawn:"),
    whole=(F, "    if (x != np.floor(x)).any() or (x < -1).any()", "    if (x < -1).any()"),
)
for name, (file, a, b) in CASES.items():
    here = OUT / name
    shutil.copytree(N / 'code', here / 'code', ignore=shutil.ignore_patterns('__pycache__'))
    (here / 'rehearsal').mkdir()
    for p in (N / 'rehearsal').iterdir():
        if p.is_file():
            shutil.copy(p, here / 'rehearsal' / p.name)
    if (N / 'rehearsal/native').is_dir():
        shutil.copytree(N / 'rehearsal/native', here / 'rehearsal/native')
    if a:
        p = here / 'code' / file
        t = p.read_bytes().decode('utf-8')
        assert t.count(a) == 1, (name, t.count(a))
        p.write_bytes(t.replace(a, b).encode('utf-8'))
print('made', list(CASES))
