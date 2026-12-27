"""The programs and tests of first_read_final, copied to first_read_s_donor, which is the version with the S_donor column. Originals are only read. Every copy is compared with its original."""
import shutil
from pathlib import Path
M = Path(__file__).resolve().parents[2]
R, V = M / 'first_read_final', M / 'first_read_s_donor'
files = [p for d in ('code', 'rehearsal', 'watch', 'records/A_store_release', 'records/ledger41') for p in (R / d).rglob('*') if p.is_file() and '__pycache__' not in p.parts]
files += [p for d in ('records', 'site241', 'dress', '.') for p in (R / d).glob('*.py')] + [R / 'dress/FACTS_1.json', *R.glob('WATCH_*.md')]
for p in files:
    q = V / p.relative_to(R)
    q.parent.mkdir(parents=True, exist_ok=True)
    assert not q.exists(), q
    shutil.copyfile(p, q)
    assert q.read_bytes() == p.read_bytes()
print('copied', len(files), 'files, each the same as its original; code', len([p for p in files if p.relative_to(R).parts[0] == 'code']))
