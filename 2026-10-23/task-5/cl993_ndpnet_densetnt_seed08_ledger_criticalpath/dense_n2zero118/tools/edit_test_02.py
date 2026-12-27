"""test_n2_job.py -> test_n2_job_02.py: the filter that should leave out only the dry run's main rows looked at the whole line, so it also dropped the dry N2 call, whose --equal-to names that folder. Now it looks at the output folder. The job script is not touched."""
from pathlib import Path
H = Path(__file__).resolve().parent; a = (H / 'test_n2_job.py').read_text(encoding='utf-8')
old = "x.startswith('n0_ledger') and 'drymain_' not in x]"; new = "x.startswith('n0_ledger') and '/runs/drymain_' not in re.search(r'--output (\\S+)', x).group(1)]"
assert a.count(old) == 1; (H / 'test_n2_job_02.py').open('xb').write(a.replace(old, new).encode()); print('written')
